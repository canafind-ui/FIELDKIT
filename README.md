# fieldkit — the CanaFind shared shell

**Build privacy-first browser tools that run on the user's device — the shell
behind 62 live CanaFind tools.**

fieldkit is the shared shell every CanaFind tool is built on: page chrome,
theming, onboarding, a code-unlock module, local storage helpers, and a
Cloudflare Worker deploy template. The philosophy is simple: tools that run
entirely in the browser, keep the user's data on their device, need no
account to start, and charge honest monthly prices when they charge at all.

**See it live:** the tools built on this shell are at
[tools.canafind.workers.dev](https://tools.canafind.workers.dev/) — invoices,
estimates, PDF tools, trade calculators, timers, games, and more.
More about CanaFind: [github.com/canafind-ui/Canafind](https://github.com/canafind-ui/Canafind).

## What's in here

| File | What it is |
|---|---|
| `fieldkit.css` | Base CSS (paper/navy/amber) + optional modules (file-drop, results/tables, invoice list, line-items editor). Inlined by `shell.py`. |
| `shell.py` | Python page generator: head/header/banner/plans/tools-block/footer/privacy/unlock injection. |
| `themes.py` | Per-app theme palettes — each tool wears its own face over the shared shell. |
| `pricing.py` | Single source of truth for prices and checkout slug constants. Monthly-first; yearly = exactly 12× monthly. |
| `unlock.js` | Code-unlock module: `TINL-XXXX-XXXX` codes from SHA-256(lowercase(email)+salt), scoped per tool/group with a 35-day activation window. Salts are public-by-design (documented in the file). |
| `storage.js` | localStorage load/save + date/money/escape/download helpers. One storage key per product. |
| `onboard.js` | Onboarding-before-checkout layer: first-screen welcome, success moments, limit-hit prompts. |
| `clickthrough.js` + `ct_content.py` | Click-through intro/qualification layer and its content. |
| `dealbanner.js` | "Click back" deal banner. |
| `tools-registry.json` | Canonical cross-link registry for the tool network; shell generates cross-links from it. |
| `deploy_template.py` | Generalized Cloudflare Worker deploy (single- or multi-page). **Deploy needs your own Cloudflare setup** — set `CF_ACCOUNT_ID` and supply your own API helper (see the file's docstring). |
| `test-*.js` | Node tests for unlock, onboarding, click-through, and the deal banner. Run: `node test-unlock.js` (etc.). |

## How a new tool uses it

1. Write a `build_pages.py` that imports `shell.py`, calls `shell(...)` per
   page, and writes the HTML files.
2. Product JS: define state with `fkLoadState(LS_KEY, defaults)`, wire
   `fkUnlock`, and keep pure logic in a separate testable block so Node
   tests cover the shipped code.
3. Copy `deploy_template.py` into the product folder, set the CONFIG block,
   deploy to your own Cloudflare account, and verify the live URL before
   claiming anything is live.

## Licence

Code is **MIT** (see [LICENSE](LICENSE)) — use it, fork it, build on it.
The **CanaFind name and brand are not** part of the licence: please don't
present your fork as CanaFind or imply endorsement.
