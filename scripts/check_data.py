#!/usr/bin/env python3
"""Check the data files before they're committed and published (4 December 2026).

The nightly job downloads forecasts with third-party packages. Those run without permission to change the
repository; this checker then runs in a separate, trusted step that installs nothing, and refuses anything
that isn't plain, well-formed data:

- site/data.js must be exactly two comment lines and two assignments of JSON (window.TF_META, window.SPIKE),
  because the page runs this file as a script;
- every archive file and every row must have the known keys and types: numbers in sane ranges, known places,
  ISO dates, a version like "v1.1", and a station report of plain printable text;
- the CSV must have the known header, and no cell may start with =, +, - or @ unless it is a plain number,
  so it can't run a formula when opened in a spreadsheet.

Standard library only. Exit code 1 (with the reasons) if anything fails.
Usage: python3 scripts/check_data.py [ROOT]   (ROOT defaults to the repository folder)
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
CITIES = {"Seattle", "Phoenix", "Denver", "Chicago", "New York", "Miami"}
STATIONS = {"KSEA", "KPHX", "KDEN", "KORD", "KNYC", "KMIA"}
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+00:00$")
VERSION = re.compile(r"^v\d{1,2}(\.\d{1,2}){0,2}$")
PRINTABLE = re.compile(r"^[ -~]{0,400}$")  # plain ASCII text, no control characters or markup beyond what METAR uses
ROW_KEYS = {"city", "valid", "lead_days", "run", "aigfs", "gfs", "observed", "aigfs_version", "aigfs_rain", "gfs_rain", "rain_obs"}
CSV_HEADER = ["city", "station", "evening_utc", "lead_days", "forecast_made_utc", "aigfs_version", "aigfs_temp_c", "gfs_temp_c",
              "measured_temp_c", "measured_at_utc", "aigfs_rain_6h_mm", "gfs_rain_6h_mm", "measured_rain_6h_mm", "measured_rain_trace"]
problems = []


def bad(where, why):
    problems.append(f"{where}: {why}")


def num(v, lo, hi):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and lo <= v <= hi


def check_row(r, where, allow_report):
    if not isinstance(r, dict):
        return bad(where, "row is not an object")
    extra = set(r) - ROW_KEYS
    if extra:
        bad(where, f"unknown keys {sorted(extra)}")
    if r.get("city") not in CITIES:
        bad(where, "unknown city")
    for k in ("valid", "run"):
        if not (isinstance(r.get(k), str) and ISO.match(r[k])):
            bad(where, f"{k} is not an ISO time")
    if r.get("lead_days") not in (3, 5, 7):
        bad(where, "lead_days not 3, 5 or 7")
    for k in ("aigfs", "gfs"):
        if r.get(k) is not None and not num(r[k], -90, 60):
            bad(where, f"{k} out of range")
    for k in ("aigfs_rain", "gfs_rain"):
        if r.get(k) is not None and not num(r[k], 0, 500):
            bad(where, f"{k} out of range")
    v = r.get("aigfs_version")
    if v is not None and not (isinstance(v, str) and VERSION.match(v)):
        bad(where, "aigfs_version not like v1.1")
    o = r.get("observed")
    if o is not None:
        if not (isinstance(o, dict) and set(o) <= {"c", "at"} and num(o.get("c"), -90, 60) and isinstance(o.get("at"), str) and ISO.match(o["at"])):
            bad(where, "observed malformed")
    ro = r.get("rain_obs")
    if ro is not None:
        allowed = {"mm", "trace", "report"} if allow_report else {"mm", "trace"}
        if not isinstance(ro, dict) or set(ro) - allowed:
            bad(where, "rain_obs has unknown keys")
        else:
            if ro.get("mm") is not None and not num(ro["mm"], 0, 500):
                bad(where, "rain_obs.mm out of range")
            if ro.get("trace") is not None and not isinstance(ro["trace"], bool):
                bad(where, "rain_obs.trace not true/false")
            rep = ro.get("report")
            if rep is not None and not (isinstance(rep, str) and PRINTABLE.match(rep) and "<" not in rep and ">" not in rep):
                bad(where, "rain_obs.report not plain text")


def check_data_js():
    p = ROOT / "site/data.js"
    lines = p.read_text(encoding="utf-8").splitlines()
    code = [ln for ln in lines if ln.strip()]
    comments = [ln for ln in code if ln.startswith("// ")]
    rest = [ln for ln in code if not ln.startswith("// ")]
    if len(comments) > 3 or any(re.search(r"[<>]", ln) for ln in comments):
        bad("site/data.js", "unexpected comment lines")
    if len(rest) != 2 or not rest[0].startswith("window.TF_META = ") or not rest[1].startswith("window.SPIKE = "):
        return bad("site/data.js", "must be exactly two assignments: window.TF_META and window.SPIKE")
    for ln, name in ((rest[0], "TF_META"), (rest[1], "SPIKE")):
        body = ln.split(" = ", 1)[1]
        if not body.endswith(";"):
            bad("site/data.js", f"{name} line must end with ';'")
            continue
        try:
            val = json.loads(body[:-1])
        except ValueError:
            bad("site/data.js", f"{name} is not plain JSON")
            continue
        if name == "TF_META":
            if not isinstance(val, dict) or set(val) - {"built", "evenings", "first", "last", "cases", "versions"}:
                bad("site/data.js", "TF_META has unknown keys")
            elif any(not (isinstance(x, str) and VERSION.match(x)) for x in val.get("versions", [])):
                bad("site/data.js", "TF_META.versions malformed")
        else:
            if not isinstance(val, list) or not val:
                bad("site/data.js", "SPIKE is not a non-empty list")
            else:
                for i, r in enumerate(val):
                    check_row(r, f"site/data.js row {i}", allow_report=False)


def check_archive():
    files = sorted((ROOT / "data/archive").rglob("*.json"))
    for f in files:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            bad(str(f.relative_to(ROOT)), "not JSON")
            continue
        # "filled" lists the times later nights filled in gaps (older files carry it); nothing else is allowed
        if not isinstance(d, dict) or set(d) - {"filled"} != {"saved", "source", "rows"} or not isinstance(d["rows"], list) \
                or not (isinstance(d.get("saved"), str) and ISO.match(d["saved"])) \
                or not all(isinstance(t, str) and ISO.match(t) for t in d.get("filled", [])):
            bad(str(f.relative_to(ROOT)), "unexpected top level")
            continue
        if not (isinstance(d["source"], str) and PRINTABLE.match(d["source"]) and "<" not in d["source"]):
            bad(str(f.relative_to(ROOT)), "source not plain text")
        for i, r in enumerate(d["rows"]):
            check_row(r, f"{f.relative_to(ROOT)} row {i}", allow_report=True)
    return len(files)


def check_csv():
    p = ROOT / "site/data/cases.csv"
    with p.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows or rows[0] != CSV_HEADER:
        return bad("cases.csv", "unexpected header")
    for i, row in enumerate(rows[1:], 2):
        if len(row) != len(CSV_HEADER):
            bad("cases.csv", f"line {i}: wrong number of cells")
            continue
        for cell in row:
            if cell[:1] in ("=", "+", "-", "@", "\t", "\r"):
                try:
                    float(cell)
                except ValueError:
                    bad("cases.csv", f"line {i}: a cell could run as a spreadsheet formula")
            if "<" in cell or ">" in cell:
                bad("cases.csv", f"line {i}: markup in a cell")
        if row[0] not in CITIES or row[1] not in STATIONS:
            bad("cases.csv", f"line {i}: unknown place or station")


def check_cases_json():
    p = ROOT / "site/data/cases.json"
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return bad("cases.json", "not JSON")
    if not isinstance(d, dict) or not isinstance(d.get("cases"), list):
        return bad("cases.json", "no cases list")
    for i, c in enumerate(d["cases"]):
        if not isinstance(c, dict) or list(c) != CSV_HEADER:
            bad("cases.json", f"case {i}: unexpected keys")
            break


n = check_archive()
check_data_js()
check_csv()
check_cases_json()
if problems:
    print("Data check FAILED:")
    for pr in problems[:50]:
        print("  -", pr)
    sys.exit(1)
print(f"Data check passed: {n} archive files, data.js, cases.csv and cases.json.")
