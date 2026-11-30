# FIELDKIT — the CanaFind shared shell

**FIELDKIT is the shared shell behind CanaFind's privacy-first browser
tools** — the page chrome, theming, onboarding, code-unlock, local storage
helpers, and Cloudflare Worker deploy template that every CanaFind tool is
built on.

The philosophy is simple: tools that run entirely in the browser, keep the
user's data on their own device, need no account to start, and charge honest
monthly prices when they charge at all. No trackers, no ads, no server-side
copy of your data — if a tool needs the network at all, it says so on the
page.

## Live demos

The tools built on this shell are live now. Start at the hub:

- **Tools hub (all tools):** https://tools.canafind.workers.dev/
- **Invoice Chaser** — invoices with line items, tax presets, PDF export and
  payment-chasing: https://invoice-chaser.canafind.workers.dev/
- **PDF Tools** — merge, split, scan, sign and create PDFs on-device:
  https://pdf-tools.canafind.workers.dev/
- **Trade Calculators** — fraction, rafter, stair and clinometer tools for
  the job site: https://trade-calculators.canafind.workers.dev/
- **Trip Planner** — day-by-day trips built around real Canadian events:
  https://trip-planner.canafind.workers.dev/
- **Focus Timer** — a plain, private Pomodoro timer:
  https://tinl-focus-timer.canafind.workers.dev/
- **Games** — Sudoku, Solitaire and friends, no ads:
  https://canafind-games.canafind.workers.dev/

More about CanaFind: https://github.com/canafind-ui/Canafind

## Screenshots

Screenshots: see the live tools above — every demo link is the real tool,
running the code in this repo.

## What's in this repo

| File | What it is |
|---|---|
| `fieldkit.css` | Base CSS (paper/navy/amber) + optional modules (file-drop, results/tables, invoice list, line-items editor). Inlined by `shell.py`. |
| `shell.py` | Python page generator: head/header/banner/plans/tools-block/footer/privacy/unlock injection. |
| `themes.py` | Per-app theme palettes — each tool wears its own face over the shared shell. |
| `pricing.py` | Single source of truth for prices and checkout slug constants. Monthly-first; yearly = exactly 12× monthly. (Prices live only here — this README quotes none.) |
| `unlock.js` | Code-unlock module: `TINL-XXXX-XXXX` codes from SHA-256(lowercase(email)+salt), scoped per tool/group with a 35-day activation window. Salts are public-by-design (documented in the file). |
| `storage.js` | localStorage load/save + date/money/escape/download helpers. One storage key per product. |
| `onboard.js` | Onboarding-before-checkout layer: first-screen welcome, success moments, limit-hit prompts. |
| `clickthrough.js` + `ct_content.py` | Click-through intro/qualification layer and its content. |
| `dealbanner.js` | "Click back" deal banner. |
| `tools-registry.json` | Canonical cross-link registry for the tool network; the shell generates cross-links from it. |
| `deploy_template.py` | Generalized Cloudflare Worker deploy (single- or multi-page). **Deploy needs your own Cloudflare setup** — set `CF_ACCOUNT_ID` and supply your own API helper (see the file's docstring). |
| `test-*.js` | Node tests for unlock, onboarding, click-through, and the deal banner. |

## How a new tool uses it

1. Write a `build_pages.py` that imports `shell.py`, calls `shell(...)` per
   page, and writes the HTML files.
2. Product JS: define state with `fkLoadState(LS_KEY, defaults)`, wire
   `fkUnlock`, and keep pure logic in a separate testable block so Node
   tests cover the shipped code.
3. Copy `deploy_template.py` into the product folder, set the CONFIG block,
   deploy to your own Cloudflare account, and verify the live URL before
   claiming anything is live.

## Running the tests

The tests are plain Node — no dependencies, no build step:

```sh
node test-unlock.js        # code-unlock scoping (legacy/everything/group/tool)
node test-onboard.js       # onboarding layer
node test-clickthrough.js  # click-through qualification
node test-dealbanner.js    # deal banner
```

Each prints a pass/fail summary and exits non-zero on failure.

## Licence

Code is **MIT** (see [LICENSE](LICENSE)) — use it, fork it, build on it.
The **CanaFind name and brand are not** part of the licence: please don't
present your fork as CanaFind or imply endorsement.
