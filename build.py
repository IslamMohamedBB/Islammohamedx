#!/usr/bin/env python3
"""Build the CTRL Solutions service sites. Usage: python3 build.py web|apps|publish|all  -> dist/<site>/"""
import hashlib
import importlib
import json
import os
import re
import shutil
import sys
import urllib.parse
from datetime import date

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "sites"))
import common as C  # noqa: E402

SRC = os.path.join(ROOT, "src_assets")
TODAY = os.environ.get("BUILD_DATE", date.today().isoformat())
YEAR = TODAY[:4]
SITES = ("web", "apps", "publish")
MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def wa(msg):
    return f"https://wa.me/{C.WA_USER}?text=" + urllib.parse.quote(msg, safe="")


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def date_ar(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def lastmod(state, slug, content):
    """Date of the last real content change of a page (kept in state/<site>.json, committed with the source)."""
    h = hashlib.sha256(json.dumps(content, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:16]
    cur = state.get(slug)
    if not cur or cur["hash"] != h:
        state[slug] = {"hash": h, "date": TODAY, "first": (cur or {}).get("first", TODAY)}
    return state[slug]


def faq_ld(url, faqs):
    return {"@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q["q"],
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(q["a"])}} for q in faqs]}


def offer(S):
    return {"@type": "Offer", "price": str(S.PRICE), "priceCurrency": "EGP", "description": S.OFFER_DESC,
            "priceSpecification": {"@type": "PriceSpecification", "minPrice": S.PRICE, "priceCurrency": "EGP"},
            "availability": "https://schema.org/InStock", "url": S.BASE + "/"}


def service(S, name=None, url=None, with_offer=True):
    d = {"@type": "Service", "name": name or S.SERVICE["name"], "serviceType": S.SERVICE["type"],
         "provider": {"@id": C.ORG["@id"]}, "areaServed": {"@type": "Country", "name": "مصر"},
         "availableChannel": {"@type": "ServiceChannel", "serviceUrl": f"https://wa.me/{C.WA_USER}"}}
    if url:
        d["url"] = url
    if with_offer:
        d["offers"] = offer(S)
    return d


def jsonld_home(S, url):
    svc = service(S, url=url)
    svc["@id"] = S.BASE + "/#service"
    g = [C.ORG,
         {"@type": "WebSite", "@id": S.BASE + "/#website", "url": S.BASE + "/", "name": S.SITE_NAME,
          "inLanguage": "ar-EG", "publisher": {"@id": C.ORG["@id"]}},
         svc,
         {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": S.HOME["title"], "inLanguage": "ar-EG",
          "isPartOf": {"@id": S.BASE + "/#website"}, "about": {"@id": S.BASE + "/#service"}},
         faq_ld(url, S.HOME["faqs"])]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


def jsonld_page(S, p, url, lm, og):
    g = [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "inLanguage": "ar-EG",
          "isPartOf": {"@id": S.BASE + "/#website"}, "publisher": {"@id": C.ORG["@id"]}},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": S.ROOT_CRUMB, "item": S.BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]},
         service(S, name=p["service"], url=url, with_offer=bool(p.get("offer")))]
    if p.get("article"):
        g.append({"@type": "Article", "@id": url + "#article", "headline": p["h1"], "description": p["desc"],
                  "inLanguage": "ar-EG", "mainEntityOfPage": {"@id": url + "#webpage"},
                  "image": S.BASE + "/assets/img/" + og,
                  "author": {"@id": C.ORG["@id"]}, "publisher": {"@id": C.ORG["@id"]},
                  "datePublished": lm["first"] + "T09:00:00+02:00", "dateModified": lm["date"] + "T09:00:00+02:00"})
    if p.get("faqs"):
        g.append(faq_ld(url, p["faqs"]))
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


def hashed(dist, src_rel, sub, stem, ext):
    data = open(os.path.join(ROOT, src_rel), "rb").read()
    name = f"{stem}.{hashlib.sha256(data).hexdigest()[:10]}.{ext}"
    os.makedirs(os.path.join(dist, "assets", sub), exist_ok=True)
    open(os.path.join(dist, "assets", sub, name), "wb").write(data)
    return f"{sub}/{name}"


def copy_assets(dist, key):
    out = os.path.join(dist, "assets", "img")
    for sub in ("brands", "work", "apps"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
        for f in os.listdir(os.path.join(SRC, sub)):
            shutil.copy2(os.path.join(SRC, sub, f), os.path.join(out, sub, f))
    im = Image.open(os.path.join(SRC, "img", "islam-mohamed-studio.webp")).convert("RGB")
    im.crop((310, 20, 710, 420)).resize((360, 360), Image.LANCZOS).save(
        os.path.join(out, "islam-mohamed.webp"), "WEBP", quality=82, method=6)
    os.makedirs(os.path.join(dist, "assets", "fonts"), exist_ok=True)
    for f in ("alexandria-arabic.woff2", "alexandria-latin.woff2"):
        shutil.copy2(os.path.join(ROOT, "fonts", f), os.path.join(dist, "assets", "fonts", f))
    for f in ("favicon.ico", "favicon.svg", "apple-touch-icon.png"):
        shutil.copy2(os.path.join(SRC, f), os.path.join(dist, f))
    for f in sorted(os.listdir(os.path.join(ROOT, "build_og"))):
        if f.startswith(f"og-{key}") and f.endswith(".jpg"):
            shutil.copy2(os.path.join(ROOT, "build_og", f), os.path.join(out, f))
    vdir = os.path.join(ROOT, "verify", key)  # Search Console / other verification files
    if os.path.isdir(vdir):
        for f in os.listdir(vdir):
            shutil.copy2(os.path.join(vdir, f), os.path.join(dist, f))


def share_image(key, slug):
    f = f"og-{key}-{slug}.jpg" if slug else f"og-{key}.jpg"
    return f if os.path.exists(os.path.join(ROOT, "build_og", f)) else f"og-{key}.jpg"


def build(key):
    S = importlib.import_module(key)
    dist = os.path.join(ROOT, "dist", key)
    if os.path.isdir(dist):
        shutil.rmtree(dist)
    os.makedirs(dist)
    copy_assets(dist, key)
    css = hashed(dist, "static/css/site.css", "css", "site", "css")
    js = hashed(dist, "static/js/site.js", "js", "site", "js")

    env = Environment(loader=FileSystemLoader(os.path.join(ROOT, "templates")), autoescape=False,
                      trim_blocks=True, lstrip_blocks=True)
    # keep a number with the word after it on one line («12 مختبر», «15,000 جنيه»)
    env.filters["nb"] = lambda s: re.sub(r"(\d[\d,]*) (?=\S)", "\\1\u00a0", str(s))
    logo = Markup(open(os.path.join(ROOT, "logo.svg"), encoding="utf-8").read()
                  .replace('<svg ', '<svg aria-hidden="true" focusable="false" ', 1))
    family = [f for f in C.FAMILY if f["key"] != key]
    g = dict(site=S, C=C, base=S.BASE, year=YEAR, css=css, js=js, logo=logo, wa=wa, family=family,
             wa_icon=Markup(C.ICON["wa"]), check_icon=Markup(C.ICON["check"]), icon=C.ICON, Markup=Markup)

    state_f = os.path.join(ROOT, "state", f"{key}.json")
    state = json.load(open(state_f, encoding="utf-8")) if os.path.exists(state_f) else {}
    urls = []

    # home
    page = dict(S.HOME)
    page["url"] = S.BASE + "/"
    page["og"] = share_image(key, "")
    tpl_src = open(os.path.join(ROOT, "templates", f"home_{key}.html"), encoding="utf-8").read()
    lm = lastmod(state, "", [S.HOME, S.INCLUDES, S.STEPS, S.ASK, tpl_src])
    page["jsonld"] = jsonld_home(S, page["url"])
    page["faqs"] = [{"q": q["q"], "a": Markup(q["a"])} for q in S.HOME["faqs"]]
    page["related"] = [S.REL[k] for k in S.HOME["related"]]
    page["crumb"] = "الصفحة الرئيسية"
    html = env.get_template(f"home_{key}.html").render(page=page, **g)
    open(os.path.join(dist, "index.html"), "w", encoding="utf-8").write(html)
    urls.append((page["url"], "1.0", lm["date"]))

    for p in S.PAGES:
        page = dict(p)
        page["url"] = f"{S.BASE}/{p['slug']}/"
        page["og"] = share_image(key, p["slug"])
        lm = lastmod(state, p["slug"], p)
        page["jsonld"] = jsonld_page(S, p, page["url"], lm, page["og"])
        page["updated"] = date_ar(lm["date"])
        page["faqs"] = [{"q": q["q"], "a": Markup(q["a"])} for q in p.get("faqs", [])]
        page["related"] = [S.REL[k] for k in p["related"]]
        page["body"] = Markup(p["body"])
        html = env.get_template("page.html").render(page=page, **g)
        d = os.path.join(dist, p["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
        urls.append((page["url"], "0.8", lm["date"]))

    # 404 (not indexed)
    page = {"title": "الصفحة مش موجودة | CTRL Solutions", "desc": "الصفحة اللي بتدوّر عليها مش موجودة.",
            "url": S.BASE + "/404.html", "wa_msg": S.DEFAULT_MSG, "contact": "/#contact", "og": f"og-{key}.jpg",
            "jsonld": json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": "404"}, ensure_ascii=False)}
    html = env.get_template("404.html").render(page=page, **g)
    html = html.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    html = html.replace(f'<link rel="canonical" href="{S.BASE}/404.html">\n', "")
    open(os.path.join(dist, "404.html"), "w", encoding="utf-8").write(html)

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr, d in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(dist, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(dist, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {S.BASE}/sitemap.xml\n")
    ht = open(os.path.join(ROOT, "static", "htaccess.tpl"), encoding="utf-8").read()
    open(os.path.join(dist, ".htaccess"), "w", encoding="utf-8").write(
        ht.replace("{HOST}", S.HOST).replace("{HOST_RE}", re.escape(S.HOST)).replace("{FOLDER}", key))
    k = open(os.path.join(ROOT, "static", "indexnow.key"), encoding="utf-8").read().strip()
    open(os.path.join(dist, k + ".txt"), "w", encoding="utf-8").write(k)
    live = {""} | {p["slug"] for p in S.PAGES}
    json.dump({a: b for a, b in state.items() if a in live}, open(state_f, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, sort_keys=True)
    print(f"built {key}: {len(urls)} pages; {css} {js}")


if __name__ == "__main__":
    which = sys.argv[1:] or ["all"]
    for k in (SITES if which == ["all"] else which):
        build(k)
