# What's new

## 0.14 (4 December 2026), still a prototype

- **Clearer verdict icons**: the winning model's own shape with a check mark inside (circle for the AI model, square for the physics model); for "too close to call", both shapes with an equals sign between them. On the map, the place list, the key and the place panel.
- **Security** (see `docs/security.md`): the nightly job now runs third-party packages without write access and checks the data before anything is committed or published; packages and actions are pinned; every page has a Content Security Policy and sends no referrer.

## 0.13 (4 December 2026), still a prototype

- **What changed this week**: under the accuracy sentence, a line comparing today's findings with the record seven evenings earlier (overall, each forecast length, each place, rain). It names what moved, or says nothing did, and how many evenings were added. Today: rain moved from "the AI model doing better" to "too close to call".

## 0.12 (4 December 2026), still a prototype

- **"Why doesn't the AI model use physics?"**: a short explainer in About and methods, linked from step 02 and found by search. It uses physics only indirectly: it learned from past weather, including four years of NOAA's analyses, which blend observations with the physics model. It's sourced to NWS Service Change Notice 26-68.

## 0.11 (4 December 2026), still a prototype

- **Accuracy at a glance**: the bigger picture opens with which model has been more accurate, in plain words, with each model's average miss and how often it came within 3 °F of the measurement. It updates nightly and sits below the guess, so step 02 stays a real guess.
- **Charts say which way is better**: each caption opens with "Lower is more accurate", and the dot plot's "All" row shows its two values.

## 0.10 (4 December 2026), still a prototype

- **A shorter evening picker**: the latest two weeks, newest first, with "Earlier evenings" one tap away. It starts on the latest evening. (At 31 evenings, the old picker was a wall of buttons on phones.)
- **"Close to the line"**: when a result sits within a hair of the twice-the-standard-error threshold, the page says it may change as evenings are added (today: the 5-day result and rain).
- **Links to a case**: `?case=new-york-2026-11-04-5d` opens that case, ready for a guess; "Copy a link to this case" under each result. The lesson plan links its suggested case.
- **The reveal**: each miss grows out from the measured line, then the forecast's mark appears; with reduce motion on, it fades in.
- **Prepared**: the evening-by-evening chart gets a "Last 30 evenings / All evenings" switch once the record passes 60 evenings.
- **Publishing retries once** after a minute when GitHub's file service hiccups (24–26 November and 4 December failures).

## 0.9 (19 November 2026), still a prototype

- **Spanish** (`/es/`): the whole activity and the lesson plan, in neutral US Spanish with "tú". Translated and checked by Claude, an AI model, and labeled that way on the page; not yet reviewed by a fluent person. One script serves both languages, so they can't drift apart.
- **Language links**: "Español" and "English" in each page's header, and alternate-language links for search engines. No automatic switching.
- **Long words wrap**: small headings, lists, outcome tags and the record strip no longer push the page sideways at 200% text (Spanish words run longer).

## 0.8 (19 November 2026), still a prototype

- **A lesson plan for educators** (`educators.html`): 30 to 45 minutes in five timed steps, what to listen for, discussion questions, and notes on access and care. It prints on two and a half pages. Linked from "Before you start", About and methods, and the footer.
- **Printing fixed**: on a device set to dark mode, printed text came out near-white, and long sections could hide the text after them. Both are fixed, and a printout now includes the map.
- **Windows high contrast** checked in a simulation (light and dark): everything stays readable and told apart by shape. A check on Windows itself is still to come.
- **Measured rain** filled in for the evenings of 10 and 18 November, after the Aviation Weather Center answered again.

## 0.7 (19 November 2026), still a prototype

- **What you'll be able to do**: three outcomes at the top, so you know what the activity is for.
- **Before you go**: a pause at the end with one question to think about (nothing to type, nothing saved), ideas if you're stuck, and a look back at the three outcomes.
- **A lighter map**: 37 KB instead of 198 KB, with no visible change at the page's sizes. It loads when you scroll near it, and if it can't load, the place list and table carry the same information.

## 0.6 (19 November 2026), still a prototype

- **Titled a prototype** everywhere: the page title, a "Prototype" label above the name, link previews, the citation, the README and the GitHub description. It stays until the design is set.
- **A clear start**: one "Start with a case" button in the opening, and what's in the record so far (evenings saved, cases checked, weather stations, latest evening). No winner in the opening, so the guess in step 02 stays a real guess.
- **Charts**: average miss by how far ahead (a dot plot, the gap drawn between the two models) and evening by evening (two lines, with a readout that follows the pointer or the arrow keys). Each has a spoken summary and a table with the same numbers.
- **Chart colors** checked for color blindness and contrast in both themes; circles and squares tell the models apart as well as color.

## 0.5 (19 November 2026)

- **Rain on the page**: under each case ("And rain?"), as a table in the bigger picture (caught, missed, false alarms, rightly dry), and as a choice in the scenario.
- **Rain is called carefully**: no model is called better at rain until the record holds at least 10 rainy place-evenings, because one rainy evening counts up to three times. For now it says "too early to call".
- **Rain follows the units switch**: inches with °F, millimeters with °C.
- **Icons for finding your way**: line icons beside every entry in "On this page" and beside each section's number, and a Rain entry in the page list.

## 0.4 (19 November 2026)

- **Public**, after a protocol check. Live at https://davidpetry-cloud.github.io/two-forecasts-one-sky/
- **About and methods**: the data, how cases are compared, how a winner is called, rain, limits, updates, accessibility, privacy, sources, and how to cite.
- **"Too close to call"**: a model is only called better when its advantage is bigger than the day-to-day ups and downs; every count shows its share.
- **Open data**: download every case as CSV or JSON (CC0).
- **Rain is being saved** each night (both models and the stations), ready for the page.
- **Feedback**: report a problem or suggest an idea on GitHub.
- US spelling; "Back to top" at the end of every section; link previews and a tab icon.
- The nightly archive heals itself after outages, and the footer says how fresh the data is.

## 0.3 (13 November 2026)

- The page reads the nightly archive, and its findings are worded from the data.
- A US map drawn to scale, by place; search this page.

## 0.2 (5 to 6 November 2026)

- Make a scenario: who, what, where, when, why and how.
- The look, after the MIT Media Lab's website; US units (°F first); audits fixed.

## 0.1 (5 November 2026)

- First prototype: pick a case, guess first, see what happened, from 54 saved cases.
