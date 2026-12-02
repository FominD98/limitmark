# -*- coding: utf-8 -*-
"""Static site generator for the LimitMark landing (GitHub Pages).

Run from the repo root:  python _build/build.py
Pages live in _build/pages.py; this file holds the layout, schema, sitemap and llms.txt.
Jekyll (GitHub Pages default) skips folders that start with "_", so this code is not published.
"""
import datetime as _dt
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import pages as P  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE = "https://fomind98.github.io/limitmark/"   # change here when a custom domain is attached
STORE_ID = "9NVV81X04799"
STORE_URL = "https://apps.microsoft.com/detail/" + STORE_ID
TODAY = "2026-12-02"

# Launch offer: Store sale "Free launch" = $0 until 2027-02-01 00:00 UTC.
# Rebuilding after that date drops the offer automatically; the inline OFFER_JS also hides it
# in already-published pages once the date has passed. LM_FREE_LAUNCH=0/1 overrides.
OFFER_ENDS_UTC = _dt.datetime(2027, 2, 1, tzinfo=_dt.timezone.utc)
_env = os.environ.get("LM_FREE_LAUNCH")
FREE_LAUNCH = (_env == "1") if _env in ("0", "1") else _dt.datetime.now(_dt.timezone.utc) < OFFER_ENDS_UTC
OFFER_END_HUMAN = "January 31, 2027"
OFFER_END_ISO = "2027-01-31"
BASE_PRICE = "9.99"

GOOGLE_VERIFY = os.environ.get("LM_GOOGLE_VERIFY", "")  # Search Console HTML-tag token (verified via google*.html file instead)
BING_VERIFY = "428E9BA4C292BA28B8260D442EE3E192"  # Bing Webmaster Tools msvalidate.01


def store(cid):
    return f"{STORE_URL}?cid=lm_site_{cid}"


REGULAR_PRICE_LINE = f"${BASE_PRICE} one-time on the Microsoft Store, with a 7-day free trial."

# Hides the launch offer in published pages after the sale ends, even if nobody rebuilds the site.
OFFER_JS = ("<script>if(Date.now()>=Date.UTC(2027,1,1)){document.querySelectorAll('.offer').forEach(function(e){e.remove()});"
            "document.querySelectorAll('.price-line').forEach(function(e){e.textContent=e.getAttribute('data-after')})}</script>")


def price_line():
    if FREE_LAUNCH:
        return (f"Launch offer: free on the Microsoft Store until {OFFER_END_HUMAN} "
                f"(regular price ${BASE_PRICE}).")
    return REGULAR_PRICE_LINE


def price_html():
    return f'<span class="price-line" data-after="{html.escape(REGULAR_PRICE_LINE)}">{html.escape(price_line())}</span>'


def cta_block(cid, heading="Keep your limits in view"):
    badge = ("<span class=\"pill pill-hot offer\">Free until Jan 31</span>" if FREE_LAUNCH else "")
    return f"""
<aside class="cta">
  <div class="cta-text">
    <p class="cta-h">{heading} {badge}</p>
    <p>LimitMark shows Claude Code, Codex, Cursor, Copilot and OpenRouter limits, reset times and spend
    in one Windows 11 window and tray icon. {price_html()}</p>
  </div>
  <a class="btn btn-store" href="{store(cid)}" rel="noopener">{STORE_SVG}<span>Get it from Microsoft Store</span></a>
</aside>"""


STORE_SVG = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20">'
             '<path fill="#f25022" d="M3 3h8.5v8.5H3z"/><path fill="#7fba00" d="M12.5 3H21v8.5h-8.5z"/>'
             '<path fill="#00a4ef" d="M3 12.5h8.5V21H3z"/><path fill="#ffb900" d="M12.5 12.5H21V21h-8.5z"/></svg>')

CSS = r"""
:root{--bg:#0b0a14;--bg2:#110f1e;--card:#17142a;--card2:#1d1934;--line:#2c2748;--text:#eeedf7;--muted:#aaa6c6;
--accent:#3ddcaa;--accent2:#7c5cff;--hot:#ff5c8a;--warn:#f5a524;--radius:16px;color-scheme:dark}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.65 "Segoe UI Variable Text","Segoe UI",system-ui,-apple-system,Roboto,Helvetica,Arial,sans-serif}
a{color:#b8a8ff;text-underline-offset:3px}a:hover{color:#fff}
img{max-width:100%;height:auto}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px}
.prose{max-width:760px;margin:0 auto;padding:0 20px}
header.top{position:sticky;top:0;z-index:10;background:rgba(11,10,20,.82);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:22px;height:62px}
.brand{display:flex;align-items:center;gap:10px;color:var(--text);text-decoration:none;font-weight:700;letter-spacing:.2px}
.brand img{width:30px;height:30px;border-radius:8px}
.nav .links{display:flex;gap:20px;margin-left:auto;font-size:15px}
.nav .links a{color:var(--muted);text-decoration:none}.nav .links a:hover{color:var(--text)}
.nav .btn{padding:8px 14px;font-size:14px}
@media (max-width:760px){.nav .links{display:none}.nav .btn{margin-left:auto}}
.promo{background:linear-gradient(90deg,#5b21d6,#c026d3 60%,#ff5c8a);color:#fff;text-align:center;font-size:14.5px;padding:8px 16px}
.promo a{color:#fff;font-weight:600}
.btn{display:inline-flex;align-items:center;gap:10px;border-radius:12px;padding:13px 20px;font-weight:600;text-decoration:none;border:1px solid transparent;transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-1px)}
.btn-store{background:#fff;color:#111;box-shadow:0 8px 30px rgba(124,92,255,.35)}.btn-store:hover{color:#000}
.btn-ghost{border-color:var(--line);color:var(--text);background:var(--card)}
.hero{position:relative;overflow:hidden;padding:72px 0 56px}
.hero:before{content:"";position:absolute;inset:-30% -10% auto -10%;height:120%;background:radial-gradient(60% 50% at 70% 30%,rgba(124,92,255,.35),transparent 70%),radial-gradient(40% 40% at 20% 10%,rgba(192,38,211,.22),transparent 70%);pointer-events:none}
.hero .grid{position:relative;display:grid;grid-template-columns:1.05fr 1fr;gap:48px;align-items:center}
@media (max-width:900px){.hero .grid{grid-template-columns:1fr}.hero{padding-top:40px}}
.eyebrow{display:inline-flex;gap:8px;align-items:center;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent)}
h1{font-size:clamp(34px,5vw,56px);line-height:1.08;margin:14px 0 18px;letter-spacing:-.02em}
h1 .grad{background:linear-gradient(90deg,#fff,#c9b8ff 40%,#3ddcaa);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:19px;color:var(--muted);max-width:560px}
.hero .actions{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 14px}
.fine{font-size:14px;color:var(--muted)}
.shot{border-radius:14px;border:1px solid var(--line);box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.03);background:#12161b}
.pill{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.04em;padding:3px 9px;border-radius:99px;background:var(--card2);color:var(--muted);vertical-align:middle}
.pill-hot{background:var(--hot);color:#fff}
section{padding:64px 0}section.alt{background:var(--bg2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
h2{font-size:clamp(26px,3.2vw,36px);line-height:1.2;margin:0 0 14px;letter-spacing:-.01em}
h3{font-size:20px;margin:0 0 6px}
.sub{color:var(--muted);max-width:720px;margin:0 0 30px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 0}
.chip{background:var(--card);border:1px solid var(--line);border-radius:99px;padding:7px 14px;font-size:14.5px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
@media (max-width:900px){.cards{grid-template-columns:1fr 1fr}}@media (max-width:600px){.cards{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px}
.card p{margin:0;color:var(--muted);font-size:15.5px}
.card .ico{font-size:22px;margin-bottom:8px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
@media (max-width:900px){.split{grid-template-columns:1fr}}
.check{list-style:none;padding:0;margin:0}.check li{padding-left:28px;position:relative;margin:0 0 10px}
.check li:before{content:"";position:absolute;left:0;top:.45em;width:16px;height:16px;border-radius:5px;background:var(--accent);mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M6.2 11.6 2.6 8l1.1-1.1 2.5 2.5 6.1-6.1 1.1 1.1z'/%3E%3C/svg%3E") center/contain no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M6.2 11.6 2.6 8l1.1-1.1 2.5 2.5 6.1-6.1 1.1 1.1z'/%3E%3C/svg%3E") center/contain no-repeat}
.guides{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.guide{display:block;text-decoration:none;color:var(--text);background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:20px}
.guide:hover{border-color:var(--accent2);color:var(--text)}.guide p{color:var(--muted);margin:6px 0 0;font-size:15px}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:0 0 10px}
summary{cursor:pointer;font-weight:600}details p{color:var(--muted);margin:10px 0 0}
.cta{display:flex;gap:20px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:linear-gradient(135deg,rgba(91,33,214,.28),rgba(192,38,211,.18));border:1px solid #4a3a8a;border-radius:var(--radius);padding:22px 24px;margin:34px 0}
.cta p{margin:0;color:var(--muted);font-size:15.5px}.cta .cta-h{color:var(--text);font-weight:700;font-size:18px;margin-bottom:4px}
.cta-text{flex:1 1 340px}
article h2{font-size:28px;margin:44px 0 12px}article h3{margin:28px 0 8px}
article p,article li{color:#d9d7ea}article ul,article ol{padding-left:22px}
article code{background:var(--card2);border:1px solid var(--line);padding:1px 6px;border-radius:6px;font-size:.92em}
.crumbs{font-size:14px;color:var(--muted);margin:28px 0 0}.crumbs a{color:var(--muted)}
.meta{font-size:14px;color:var(--muted)}
.note{border-left:3px solid var(--warn);background:rgba(245,165,36,.07);padding:12px 16px;border-radius:0 10px 10px 0;margin:22px 0}
.tbl{width:100%;border-collapse:collapse;font-size:15px;margin:18px 0}
.tbl th,.tbl td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;vertical-align:top}
.tbl th{color:var(--muted);font-weight:600}
.tbl-wrap{overflow-x:auto}
footer{border-top:1px solid var(--line);padding:40px 0 60px;color:var(--muted);font-size:14.5px}
footer .cols{display:grid;grid-template-columns:2fr 1fr 1fr;gap:30px}
@media (max-width:760px){footer .cols{grid-template-columns:1fr}}
footer a{color:var(--muted)}footer ul{list-style:none;padding:0;margin:0}footer li{margin:0 0 6px}
"""

NAV = """
<header class="top"><div class="wrap nav">
  <a class="brand" href="./"><img src="img/logo.png" alt="" width="30" height="30">LimitMark</a>
  <nav class="links" aria-label="Main">
    <a href="./#features">Features</a><a href="./#guides">Guides</a><a href="./#faq">FAQ</a>
  </nav>
  <a class="btn btn-store" href="{store_nav}" rel="noopener">{svg}<span>Get it</span></a>
</div></header>"""

FOOTER = """
<footer><div class="wrap cols">
  <div>
    <a class="brand" href="./"><img src="img/logo.png" alt="" width="30" height="30">LimitMark</a>
    <p>Usage limits, reset times and spend for AI coding tools, on Windows 11.
    LimitMark is an independent app by HorusL and is not affiliated with or endorsed by Anthropic, OpenAI,
    Anysphere (Cursor), GitHub or OpenRouter. Product names are trademarks of their owners.</p>
  </div>
  <div><p><strong>Guides</strong></p><ul>{guide_links}</ul></div>
  <div><p><strong>App</strong></p><ul>
    <li><a href="{store_footer}" rel="noopener">Microsoft Store</a></li>
    <li><a href="./#faq">FAQ</a></li>
    <li><a href="privacy.html">Privacy policy</a></li>
    <li><a href="https://github.com/FominD98/limitmark">GitHub</a></li>
  </ul></div>
</div></footer>"""


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def app_schema():
    offer = {"@type": "Offer", "priceCurrency": "USD", "url": STORE_URL,
             "availability": "https://schema.org/InStock"}
    if FREE_LAUNCH:
        offer.update(price="0", priceValidUntil=OFFER_END_ISO)
    else:
        offer.update(price=BASE_PRICE)
    return {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": "LimitMark", "alternateName": "LimitMark: Claude Code & Codex Usage Limit Tracker",
        "applicationCategory": "DeveloperApplication", "operatingSystem": "Windows 11",
        "url": BASE, "downloadUrl": STORE_URL, "installUrl": STORE_URL,
        "image": BASE + "img/og.png", "screenshot": [BASE + "img/hero.webp", BASE + "img/mini.webp"],
        "description": P.SITE_DESCRIPTION,
        "featureList": P.FEATURE_LIST,
        "publisher": {"@type": "Organization", "name": "HorusL"},
        "offers": offer,
    }


def faq_schema(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a.replace("{{PRICE_LINE}}", price_line()))}}
        for q, a in faq]}


def strip_tags(s):
    import re
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def faq_html(faq):
    return "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in faq)


def render(page):
    slug, title, desc = page["slug"], page["title"], page["description"]
    url = BASE + ("" if slug == "index" else slug + ".html")
    schemas = []
    if slug == "index":
        schemas.append(app_schema())
        schemas.append({"@context": "https://schema.org", "@type": "WebSite", "name": "LimitMark", "url": BASE})
    elif page.get("kind") == "plain":
        pass
    else:
        schemas.append({
            "@context": "https://schema.org", "@type": "Article", "headline": page["h1"],
            "description": desc, "datePublished": page.get("published", TODAY), "dateModified": TODAY,
            "author": {"@type": "Organization", "name": "LimitMark", "url": BASE},
            "publisher": {"@type": "Organization", "name": "HorusL"},
            "image": BASE + "img/og.png", "mainEntityOfPage": url})
        schemas.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "LimitMark", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": url}]})
    if page.get("faq"):
        schemas.append(faq_schema(page["faq"]))

    body = page["body"]
    body = body.replace("{{FAQ}}", faq_html(page.get("faq", [])))
    for cid in set(__import__("re").findall(r"\{\{CTA:([a-z_]+)\}\}", body)):
        body = body.replace("{{CTA:%s}}" % cid, cta_block(cid))
    for cid in set(__import__("re").findall(r"\{\{STORE:([a-z_]+)\}\}", body)):
        body = body.replace("{{STORE:%s}}" % cid, store(cid))
    body = body.replace("{{STORE_SVG}}", STORE_SVG).replace("{{PRICE_LINE}}", price_html())
    body = body.replace("{{GUIDES}}", guides_grid(exclude=slug))

    promo = ""
    if FREE_LAUNCH:
        promo = (f'<div class="promo offer">Launch offer: LimitMark is <strong>free</strong> on the Microsoft Store until '
                 f'{OFFER_END_HUMAN}. <a href="{store("promo_" + slug)}" rel="noopener">Get it now &rarr;</a></div>')

    gv = f'<meta name="google-site-verification" content="{GOOGLE_VERIFY}">\n' if GOOGLE_VERIFY else ""
    if slug == "index":
        gv += f'<meta name="msvalidate.01" content="{BING_VERIFY}">\n'
    if slug == "404":  # served for any missing path, so pin relative links to the site root
        gv += f'<base href="{BASE}">\n'
    head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
{gv}<meta name="theme-color" content="#0b0a14">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="{'website' if slug == 'index' else 'article'}">
<meta property="og:site_name" content="LimitMark">
<meta property="og:title" content="{html.escape(page.get('og_title', title))}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="msApplication-ID" content="{STORE_ID}">
<style>{CSS}</style>
{''.join(jsonld(s) for s in schemas)}
</head>
<body>
{promo}{NAV.format(store_nav=store('nav_' + slug), svg=STORE_SVG)}
<main>
{body}
</main>
{FOOTER.format(guide_links=guide_links(), store_footer=store('footer_' + slug))}
{OFFER_JS if FREE_LAUNCH else ''}
</body>
</html>
"""
    return head


def guide_links():
    return "".join(f'<li><a href="{g["slug"]}.html">{html.escape(g["crumb"])}</a></li>' for g in P.GUIDES)


def guides_grid(exclude=None):
    items = [g for g in P.GUIDES if g["slug"] != exclude]
    return '<div class="guides">' + "".join(
        f'<a class="guide" href="{g["slug"]}.html"><h3>{html.escape(g["h1"])}</h3><p>{html.escape(g["teaser"])}</p></a>'
        for g in items) + "</div>"


def privacy_page():
    with open(os.path.join(ROOT, "_build", "privacy_body.html"), encoding="utf-8") as f:
        inner = f.read()
    return {"slug": "privacy", "kind": "plain", "crumb": "Privacy policy",
            "title": "LimitMark — Privacy Policy",
            "description": "LimitMark keeps settings, history and analytics on your PC and sends nothing to the developer.",
            "body": '<section><div class="prose"><article>' + inner + "</article></div></section>"}


def sync_readme():
    """Keep the README launch-offer line in step with FREE_LAUNCH (between offer markers)."""
    import re
    path = os.path.join(ROOT, "README.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    line = (f"> **Launch offer:** free on the Microsoft Store until {OFFER_END_HUMAN} (regular price ${BASE_PRICE})."
            if FREE_LAUNCH else "> " + REGULAR_PRICE_LINE)
    new = re.sub(r"<!-- offer:start -->.*?<!-- offer:end -->",
                 lambda m: "<!-- offer:start -->\n" + line + "\n<!-- offer:end -->", text, flags=re.S)
    if new != text:
        write("README.md", new)


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    all_pages = [P.INDEX] + P.GUIDES
    for page in all_pages:
        name = "index.html" if page["slug"] == "index" else page["slug"] + ".html"
        write(name, render(page))
    write("privacy.html", render(privacy_page()))
    write("404.html", render(P.NOT_FOUND).replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">', '<meta name="robots" content="noindex">'))

    urls = [(BASE, "1.0")] + [(BASE + g["slug"] + ".html", "0.8") for g in P.GUIDES] + [(BASE + "privacy.html", "0.3")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("llms.txt", P.llms_txt(BASE, STORE_URL, price_line()))
    sync_readme()
    with open(os.path.join(ROOT, "_build", "urls.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(u for u, _ in urls) + "\n")
    print("built", len(all_pages) + 1, "pages; FREE_LAUNCH =", FREE_LAUNCH)


if __name__ == "__main__":
    main()
