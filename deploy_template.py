#!/usr/bin/env python3
"""FIELDKIT SHARED — generalized Cloudflare Worker deploy (public template).

Generalizes the two proven per-folder deploy.py patterns:
  - single-page products: one INDEX + asset routes
  - multi-page products: PAGES dict by route

Usage from a product folder (copy + fill the CONFIG block, or import deploy()):
    python3 deploy_template.py            # uses CONFIG below
    from deploy_template import deploy    # or call deploy(...) directly

Deploy needs YOUR OWN Cloudflare setup:
  - Set the CF_ACCOUNT_ID environment variable to your Cloudflare account ID.
  - Provide a `cloudflare` helper module on sys.path exposing
    call(method, path, body=None, raw=None, content_type=None) -> dict
    that talks to the Cloudflare API with your own API token
    (e.g. a thin wrapper around requests/urllib). This template does not
    ship credentials or a connector; nothing here can deploy until you
    wire up your own account.

Uploads via multipart metadata + worker.js, enables the workers.dev
subdomain, and prints the live URL. Verify the URL with curl (browser UA)
after every deploy — never claim live unverified.
"""
import json
import os
import sys
import uuid
from pathlib import Path

# Your Cloudflare API helper goes here (see module docstring).
# e.g. sys.path.insert(0, "path/to/your/cloudflare/helper")
import cloudflare

ACCOUNT = os.environ.get("CF_ACCOUNT_ID", "")

# ---------------- CONFIG (per product) ----------------
WORKER_NAME = "example-product"
BASE = "https://example-product.example.workers.dev"
HERE = Path(__file__).resolve().parent
PAGES = {"/": "index.html"}          # route -> html file next to this script
ASSETS = {}                          # route -> (file, content-type), e.g.
                                     # "/pdf-lib.min.js": ("pdf-lib.min.js", "application/javascript;charset=UTF-8")
# ------------------------------------------------------


def status(label, result):
    ok = result.get("success")
    print(f"{label}: {'OK' if ok else 'FAILED'}")
    if not ok:
        print(json.dumps(result)[:800])
        sys.exit(1)
    return result


def esc(text):
    return text.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")


def build_worker_js(here, base, pages, assets):
    page_js = []
    for route, fname in pages.items():
        html = (here / fname).read_text(encoding="utf-8")
        page_js.append(f"  {json.dumps(route)}: `{esc(html)}`,")
    asset_js = []
    for route, (fname, _ct) in assets.items():
        body = (here / fname).read_text(encoding="utf-8")
        asset_js.append(f"  {json.dumps(route)}: `{esc(body)}`,")
    asset_ct = {r: ct for r, (_f, ct) in assets.items()}
    sitemap_urls = "".join(f"<url><loc>{base}{route}</loc></url>" for route in pages)
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
               + sitemap_urls + "</urlset>\n")
    robots = f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n"
    return (
        "const PAGES = {\n" + "\n".join(page_js) + "\n};\n"
        "const ASSETS = {\n" + "\n".join(asset_js) + "\n};\n"
        f"const ASSET_CT = {json.dumps(asset_ct)};\n"
        f"const SITEMAP = `{esc(sitemap)}`;\n"
        f"const ROBOTS = `{esc(robots)}`;\n"
        "export default {\n"
        "  async fetch(request) {\n"
        "    const url = new URL(request.url);\n"
        "    const path = url.pathname.replace(/\\/+$/, '') || '/';\n"
        "    if (path === '/robots.txt') return new Response(ROBOTS, {headers:{'content-type':'text/plain'}});\n"
        "    if (path === '/sitemap.xml') return new Response(SITEMAP, {headers:{'content-type':'application/xml'}});\n"
        "    if (ASSETS[path]) return new Response(ASSETS[path], {headers:{'content-type':ASSET_CT[path] || 'application/octet-stream','cache-control':'public, max-age=86400'}});\n"
        "    const page = PAGES[path] || PAGES['/'];\n"
        "    if (!page) return new Response('Not found', {status:404});\n"
        "    return new Response(page, {headers:{'content-type':'text/html;charset=UTF-8','cache-control':'public, max-age=300'}});\n"
        "  }\n"
        "};\n"
    )


def deploy(worker_name, base, here, pages, assets=None):
    if not ACCOUNT:
        sys.exit("CF_ACCOUNT_ID is not set — deploy needs your own Cloudflare account.")
    assets = assets or {}
    worker_js = build_worker_js(here, base, pages, assets)
    (here / "worker.js").write_text(worker_js, encoding="utf-8")
    print(f"worker.js bytes: {len(worker_js.encode('utf-8'))}")

    metadata = {"main_module": "worker.js", "compatibility_date": "2026-11-14"}
    boundary = "----deploy" + uuid.uuid4().hex
    src = worker_js.encode("utf-8")
    body = b""
    body += f"--{boundary}\r\n".encode()
    body += b'Content-Disposition: form-data; name="metadata"\r\nContent-Type: application/json\r\n\r\n'
    body += json.dumps(metadata).encode() + b"\r\n"
    body += f"--{boundary}\r\n".encode()
    body += b'Content-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n'
    body += src + b"\r\n"
    body += f"--{boundary}--\r\n".encode()

    result = cloudflare.call(
        "PUT",
        f"/accounts/{ACCOUNT}/workers/scripts/{worker_name}",
        raw=body,
        content_type=f"multipart/form-data; boundary={boundary}",
    )
    status("upload worker", result)

    result = cloudflare.call(
        "POST",
        f"/accounts/{ACCOUNT}/workers/scripts/{worker_name}/subdomain",
        {"enabled": True},
    )
    status("enable subdomain", result)
    print(f"LIVE: {base}/")


if __name__ == "__main__":
    deploy(WORKER_NAME, BASE, HERE, PAGES, ASSETS)
