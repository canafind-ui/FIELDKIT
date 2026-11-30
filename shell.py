#!/usr/bin/env python3
"""FIELDKIT SHARED SHELL — Python page generator for new FieldKit builds.

Mirrors the proven build_pages.py pattern from pdf-tools / trade-calculators:
each product's build script imports this module, calls shell() per page, and
writes static HTML next to itself. deploy_template.py then embeds the pages
into a Cloudflare Worker (one Worker per product — the standing decision).

What lives here (extracted 2026-11-29 from the live tools):
  - CSS              -> fieldkit.css (same folder)
  - header / banner  -> header(), banner()
  - plans blocks     -> plans_html(variant='premium'|'monthly', ...)
  - cross-links      -> tools_block(slug), footer_links(slug)  [tools-registry.json]
  - footer           -> footer()
  - privacy strip    -> privacy_html()
  - unlock JS        -> unlock_js()  [unlock.js + storage.js, inlined]
  - pdf-lib          -> pdf_lib_inline()  (see DIVERGENCE note below)

DIVERGENCE (documented, both proven in production):
  - pdf-tools embeds pdf-lib.min.js INLINE in every tool page (~500 KB/page).
  - invoice-chaser serves it once at /pdf-lib.min.js (cacheable route).
  New builds: prefer the route pattern (smaller pages, cached) unless the
  tool must work from a single saved HTML file. deploy_template.py supports
  both via its `assets` map.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pricing  # noqa: E402  (single source of truth for prices + Gumroad slugs)
try:
    import themes  # noqa: E402  (per-app skins, 2026-11-29 — optional)
except Exception:  # never let a theme problem break a build
    themes = None

CSS = (HERE / "fieldkit.css").read_text(encoding="utf-8")
REGISTRY = json.loads((HERE / "tools-registry.json").read_text(encoding="utf-8"))["tools"]
GSC_TAG = '<meta name="google-site-verification" content="yP3Vmjk7MIp_0w8rxMf_Wb4iRGnWubDhOSQ1YlkmtMw" />'
# RETIRED 2026-11-29: the $79/yr all-access Premium (cxqmxr) is unpublished.
# Prices + Gumroad slugs now live in pricing.py — do not hard-code them here.
ETRANSFER_EMAIL = pricing.ETRANSFER_EMAIL


def head(title, desc, canonical, theme=None):
    theme_html = ""
    if theme and themes is not None:
        theme_html = themes.head_extra(theme)
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="UTF-8">
{GSC_TAG}
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<style>{CSS}</style>
{theme_html}</head>
<body>
"""


def header(brand_line, nav_html="", badge_text="PREMIUM", icon=""):
    """brand_line e.g. 'CANAFIND <span>PDF TOOLS</span>' (link wraps to /).
    icon: optional inline SVG (themes.icon_svg) shown before the brand text."""
    return f"""<header><div class="headwrap">
  <div class="brand"><a href="/">{icon}{brand_line}</a><span id="premiumBadge" class="badge hidden">{badge_text}</span></div>
  {nav_html}
</div></header>
"""


def banner(text, cta="See Premium"):
    return f"""<div class="banner hidden" id="freeBanner"><div class="bannerwrap">
  <span>{text}</span>
  <span class="bannerbtns"><a href="#plans">{cta}</a><button id="bannerDismiss" title="Hide for today">✕</button></span>
</div></div>
"""


def privacy_html(text=None):
    text = text or ("<b>Private by design:</b> your files are processed entirely in your browser, "
                    "on your device. Nothing is uploaded to a server — there is no server copy to "
                    "leak, sell, or lose. Close the tab and the file is gone.")
    return f'  <div class="privacy"><div>{text}</div></div>\n'


def tools_block(current_slug, heading="More free tools"):
    """Cross-site 'More free tools' chip block, minus the current product."""
    links = "\n".join(
        f'    <a href="{t["url"]}">{t["name"]}</a>'
        for t in REGISTRY if t["slug"] != current_slug)
    return f'  <h2 class="secttl">{heading}</h2>\n  <div class="tools">\n{links}\n  </div>\n'


def footer_links(current_slug):
    return " · ".join(
        f'<a href="{t["url"]}">{t["name"]}</a>'
        for t in REGISTRY if t["slug"] != current_slug)


def footer(product_name, base_url, current_slug, note="Your data stays on your device."):
    return (f'<footer>CanaFind {product_name} · <a href="/">{base_url}</a> · {note}<br>\n'
            f'More free tools: {footer_links(current_slug)}</footer>\n')


def _unlock_inputs(button_label):
    return f"""      <div style="margin-top:14px;">
        <input id="unlockEmail" type="email" placeholder="Your email">
        <input id="unlockCode" type="text" placeholder="Unlock code (TINL-XXXX-XXXX)">
        <button class="btn" style="width:100%;margin-top:4px;" onclick="unlockPremium()">{button_label}</button>
      </div>
      <div id="checkoutNote" style="font-size:12.5px;color:var(--muted);margin-top:9px;text-align:center;"></div>"""


def plans_block(tool_slug, free_items, paid_items, note=""):
    """The one paid-plans block (2026-11-29 pricing rewire): leads with the
    per-tool monthly, then the group bundle, then Everything. Yearly = 12x
    monthly. Prices + Gumroad slugs come from pricing.py — see there."""
    return pricing.plans_block(tool_slug, free_items, paid_items, note=note)


def onboard_config_js(*args, **kwargs):
    """Passthrough to pricing.onboard_config_js (prices live there)."""
    return pricing.onboard_config_js(*args, **kwargs)


def deal_config_js(*args, **kwargs):
    """Passthrough to pricing.deal_config_js (prices live there)."""
    return pricing.deal_config_js(*args, **kwargs)


def ct_config_js(*args, **kwargs):
    """Passthrough to pricing.ct_config_js (click-through copy lives in
    ct_content.py; prices live in pricing.py)."""
    return pricing.ct_config_js(*args, **kwargs)


def plans_html(variant, free_items, paid_items, gumroad_url=None, qr_img_html="", tool=None):
    """DEPRECATED (2026-11-29): the old 'premium' ($79/yr all-access) and
    'monthly' variants are retired. Kept only so a missed call site fails
    loudly with instructions instead of silently shipping old prices."""
    raise RuntimeError(
        "plans_html() is retired (2026-11-29 pricing rewire). "
        "Use plans_block(tool_slug, free_items, paid_items) — prices live in pricing.py."
    )


def unlock_js():
    """Inline <script> with storage helpers + code-unlock module + onboarding
    + click-through intro + deal banner. Products then define their state,
    call fkUnlock({...}), and expose unlockPremium() = unlock.activate for
    the plans button."""
    storage = (HERE / "storage.js").read_text(encoding="utf-8")
    unlock = (HERE / "unlock.js").read_text(encoding="utf-8")
    onboard = (HERE / "onboard.js").read_text(encoding="utf-8")
    clickthrough = (HERE / "clickthrough.js").read_text(encoding="utf-8")
    dealbanner = (HERE / "dealbanner.js").read_text(encoding="utf-8")
    return f"<script>\n{storage}\n{unlock}\n{onboard}\n{clickthrough}\n{dealbanner}\n</script>\n"


def clickthrough_js():
    """Just the click-through intro module (hand-written pages that inline
    their own storage/unlock JS — invoice-chaser prototype, 2026-11-29)."""
    return (HERE / "clickthrough.js").read_text(encoding="utf-8")


def clickthrough_css():
    """<style> block with the click-through styles, for hand-written pages
    that don't use fieldkit.css (pdf-tools / trade-calculators / games
    template pattern). Keep in sync with the click-through section there."""
    css = CSS
    start = css.index("/* ---- click-through intro")
    end = css.index("/* ---- tool card")
    return f"<style>\n{css[start:end]}</style>\n"


def onboard_js():
    """Just the onboarding module (hand-written pages that inline their own
    storage/unlock JS — invoice-chaser, trade-calculators)."""
    return (HERE / "onboard.js").read_text(encoding="utf-8")


def dealbanner_js():
    """Just the deal-banner module (hand-written pages that inline their
    own storage/unlock JS — invoice-chaser proof, 2026-11-29)."""
    return (HERE / "dealbanner.js").read_text(encoding="utf-8")


def onboard_css():
    """<style> block with the onboarding styles, for hand-written pages that
    don't use fieldkit.css. Keep in sync with the onboarding section there."""
    css = CSS
    start = css.index("/* ---- onboarding before checkout")
    end = css.index("/* ---- tool card")
    return f"<style>\n{css[start:end]}</style>\n"


def pdf_lib_inline(pdf_lib_path):
    """Inline pdf-lib (pdf-tools pattern). Route pattern: see deploy_template.py."""
    lib = Path(pdf_lib_path).read_text(encoding="utf-8")
    return f"<script>\n/* pdf-lib 1.17.1 (MIT) — embedded, no CDN */\n{lib}\n</script>\n"


def shell(*, slug, title, desc, canonical, brand_line, nav_html, h1, lede,
          body_html, article_html="", plans="", badge_text="PREMIUM",
          banner_html="", privacy="", script="", footer_html="", theme=None):
    """Assemble a full page. Product build scripts call this per page and
    write the result to <slug>.html (or index.html when slug == '').
    theme: optional per-app skin slug (themes.py) — palette + icon + favicon.
    Defaults to None = the original paper/navy/amber identity.
    Click-through intro (2026-11-29 rollout): when the page slug has CT
    content (ct_content.py), the fkClickThrough init is appended after the
    page script automatically — guarded, so pages without tool state are
    unaffected."""
    icon = themes.icon_svg(theme) if (theme and themes is not None) else ""
    ct_js = pricing.ct_config_js(slug) if slug else ""
    ct_script = f"<script>\n{ct_js}\n</script>\n" if ct_js else ""
    return (
        head(title, desc, canonical, theme=theme)
        + header(brand_line, nav_html, badge_text, icon=icon)
        + banner_html
        + "<main>\n"
        + f"  <h1>{h1}</h1>\n  <p class=\"lede\">{lede}</p>\n"
        + '  <div id="fkWelcome"></div>\n'
        + privacy
        + body_html
        + '\n  <div id="fkCelebrate"></div>\n'
        + (f"\n  <article>\n{article_html}\n  </article>\n" if article_html else "")
        + plans
        + tools_block(slug)
        + "</main>\n"
        + footer_html
        + script
        + ct_script
        + "</body>\n</html>\n"
    )
