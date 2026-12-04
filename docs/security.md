# Security (4 December 2026)

David asked that the project's open data never become a security issue. The data itself is meant to be
public: NOAA forecasts, station readings and station codes, released under CC0. Nothing about people is
collected, stored or published. The risks are elsewhere, and this is how each is handled.

## What was checked

- **Secrets and personal details:** none in the repository or anywhere in its history (scanned for tokens,
  keys and private-key blocks). Every commit uses a GitHub no-reply address. `.gitignore` refuses common
  secret files (`.env`, `*.pem`, `*.key`, `secrets*`).
- **The published data:** only weather values, station codes, ISO times and a model version. The raw station
  report kept in the archive is a public aviation weather report (METAR), plain text.
- **Visitors:** no accounts, cookies, tracking or third-party requests. Theme and unit choices stay in the
  visitor's own browser.

## How the automation is protected

- **The nightly archive runs in two jobs.** `fetch` runs the third-party weather packages with a read-only
  token and no saved credentials, so even a tampered package can't change the repository or the site.
  `save` installs nothing, copies only the data files from `fetch`, checks them, and only then commits.
- **Data is checked before every commit and every publish** (`scripts/check_data.py`, standard library only):
  `site/data.js` may only be two JSON assignments; every row needs known keys, types and sane ranges; station
  reports must be plain text; CSV cells can't start a spreadsheet formula. Tested on real data (passes) and on
  three tampered copies (all refused).
- **Pinned versions.** Python packages are pinned to exact versions (`scripts/requirements-archive.txt`), and
  every GitHub Action is pinned to a full commit SHA, so a new release or a moved tag can't change what runs.
  Update them on purpose: change the version, run the archive by hand, check the result.
- **The default workflow token is read-only**; only the `save` job and the publish job get write access, and
  neither runs third-party packages. Publishing retries once after a minute when GitHub's file service fails.

## How the page is protected

- **Content Security Policy** on every page: only the site's own files may run or load; no connections,
  forms, plugins or base-URL changes. Inline styles are allowed, because the map positions its pins with
  them. Checked on the live site: no violations.
- **No referrer** is sent when a visitor follows a link out.
- **Escaping:** text from the data is escaped before it goes into the page; search queries are escaped before
  matches are marked; the `?case=` link is only compared with known cases, never inserted into the page.

## GitHub settings

Switched on at David's request on 4 December 2026: **secret scanning**, **push protection** (GitHub refuses a
push that contains a secret) and **Dependabot alerts** (a notice if a dependency has a known vulnerability).
Dependabot security updates (automatic pull requests) are left off, to avoid notification noise; the pinned
versions are updated on purpose instead.

## Reporting a problem

Open an issue (https://github.com/davidpetry-cloud/two-forecasts-one-sky/issues/new/choose), without personal
details. For anything sensitive, use GitHub's private vulnerability reporting, if it's turned on.
