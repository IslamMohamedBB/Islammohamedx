#!/usr/bin/env python3
"""Build e3lan.ctrlsolutions-eg.com into ./dist"""
import hashlib
import json
import os
import re
import shutil
import urllib.parse
from datetime import date

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
from PIL import Image

import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SRC = os.path.join(ROOT, "src_assets")
TODAY = os.environ.get("BUILD_DATE", date.today().isoformat())
YEAR = TODAY[:4]


def wa(msg=None):
    return "https://wa.me/islammohamedx?text=" + urllib.parse.quote(msg or C.DEFAULT_MSG, safe="")


def hashed(src_rel, dst_dir, stem, ext):
    data = open(os.path.join(ROOT, src_rel), "rb").read()
    h = hashlib.sha256(data).hexdigest()[:10]
    name = f"{stem}.{h}.{ext}"
    os.makedirs(os.path.join(DIST, dst_dir), exist_ok=True)
    open(os.path.join(DIST, dst_dir, name), "wb").write(data)
    return f"{dst_dir.split('assets/', 1)[-1]}/{name}" if "assets/" in dst_dir else name


def copy_images():
    out = os.path.join(DIST, "assets", "img")
    for sub in ("brands", "work", "apps", "proof", "guides"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
        for f in os.listdir(os.path.join(SRC, sub)):
            shutil.copy2(os.path.join(SRC, sub, f), os.path.join(out, sub, f))
    im = Image.open(os.path.join(SRC, "img", "islam-mohamed-studio.webp")).convert("RGB")
    im = im.crop((310, 20, 710, 420)).resize((360, 360), Image.LANCZOS)
    im.save(os.path.join(out, "islam-mohamed.webp"), "WEBP", quality=82, method=6)
    os.makedirs(os.path.join(DIST, "assets", "fonts"), exist_ok=True)
    for f in ("alexandria-arabic.woff2", "alexandria-latin.woff2"):
        shutil.copy2(os.path.join(ROOT, "fonts", f), os.path.join(DIST, "assets", "fonts", f))
    for f in ("favicon.ico", "favicon.svg", "apple-touch-icon.png"):
        shutil.copy2(os.path.join(SRC, f), os.path.join(DIST, f))


ORG = {
    "@type": "Organization", "@id": "https://ctrlsolutions-eg.com/#org", "name": "CTRL Solutions",
    "url": "https://ctrlsolutions-eg.com/",
    "logo": {"@type": "ImageObject", "url": "https://ctrlsolutions-eg.com/assets/img/ctrl-logo-512.png", "width": 512, "height": 512},
    "sameAs": ["https://www.instagram.com/ctrlsolutions.eg/", "https://www.facebook.com/ctrlsolutions.eg",
               "https://play.google.com/store/apps/developer?id=CTRL+Solutions"],
}


def offers():
    items = []
    for t in C.TIERS:
        items.append({
            "@type": "Offer", "name": t["name"], "price": str(t["total"]), "priceCurrency": "EGP",
            "description": f"{t['total']:,} جنيه في الأسبوع: {t['ad']:,} جنيه للإعلان و{t['fee']:,} جنيه أتعاب (20% من الصرف)، وتصميم بسيط للإعلان.",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(t["total"]), "priceCurrency": "EGP",
                                   "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "WEE"}},
            "availability": "https://schema.org/InStock",
        })
    return {"@type": "OfferCatalog", "name": "باقات الإعلانات الممولة", "itemListElement": items}


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s).strip()


SIZE = re.compile(r"\d(?:[\d,.]*\d)? × \d(?:[\d,.]*\d)?")


def ltr_sizes(html):
    """Keep «1080 × 1350» in width × height order on screen: Arabic text flips it otherwise."""
    out, option = [], False
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            option = part.startswith("<option") or (option and not part.startswith("</option"))
        elif option:
            part = SIZE.sub(lambda m: f"\u2066{m.group()}\u2069", part)
        else:
            part = SIZE.sub(lambda m: f'<bdi dir="ltr">{m.group()}</bdi>', part)
        out.append(part)
    return "".join(out)


STATE = os.path.join(ROOT, "lastmod.json")
MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def lastmod(state, slug, content):
    """Date of the last real content change of a page (kept in lastmod.json, committed with the source)."""
    h = hashlib.sha256(json.dumps(content, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]
    cur = state.get(slug)
    if not cur or cur["hash"] != h:
        state[slug] = {"hash": h, "date": TODAY, "first": (cur or {}).get("first", TODAY)}
    return state[slug]


def share_image(slug):
    """Share image of a page (tools/og.py makes them); the site one when the page has none."""
    f = f"og-{slug}.jpg"
    return f if os.path.exists(os.path.join(ROOT, "build_og", f)) else "og-e3lan.jpg"


def date_ar(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def faq_ld(url, faqs):
    return {"@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q["q"],
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(q["a"])}} for q in faqs]}


def jsonld_home(url):
    g = [ORG,
         {"@type": "WebSite", "@id": C.BASE + "/#website", "url": C.BASE + "/", "name": "إعلانات ممولة من CTRL Solutions",
          "inLanguage": "ar-EG", "publisher": {"@id": ORG["@id"]}},
         {"@type": "Service", "@id": C.BASE + "/#service", "name": "إدارة الإعلانات الممولة",
          "serviceType": "إعلانات ممولة على فيسبوك وإنستجرام وتيك توك وجوجل",
          "provider": {"@id": ORG["@id"]}, "areaServed": {"@type": "Country", "name": "مصر"},
          "availableChannel": {"@type": "ServiceChannel", "serviceUrl": "https://wa.me/islammohamedx"},
          "hasOfferCatalog": offers()},
         {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": C.HOME["title"], "inLanguage": "ar-EG",
          "isPartOf": {"@id": C.BASE + "/#website"}, "about": {"@id": C.BASE + "/#service"}},
         faq_ld(url, C.HOME["faqs"])]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


def jsonld_page(p, url, lm):
    g = [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "inLanguage": "ar-EG",
          "isPartOf": {"@id": C.BASE + "/#website"}, "publisher": {"@id": ORG["@id"]}},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "إعلانات ممولة", "item": C.BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]},
         {"@type": "Service", "name": p["service"], "provider": ORG,
          "areaServed": {"@type": "Country", "name": "مصر"}, "url": url}]
    if p.get("show_packages") or p["slug"] == "prices":
        g[-1]["hasOfferCatalog"] = offers()
    if p.get("article"):
        g.append({"@type": "Article", "@id": url + "#article", "headline": p["h1"], "description": p["desc"],
                  "inLanguage": "ar-EG", "mainEntityOfPage": {"@id": url + "#webpage"},
                  "image": C.BASE + "/assets/img/" + share_image(p["slug"]),
                  "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]},
                  "datePublished": lm["first"] + "T09:00:00+02:00", "dateModified": lm["date"] + "T09:00:00+02:00"})
    if p.get("faqs"):
        g.append(faq_ld(url, p["faqs"]))
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    copy_images()
    css = hashed("static/css/site.css", "assets/css", "site", "css")
    js = hashed("static/js/site.js", "assets/js", "site", "js")
    og = "og-e3lan.jpg"
    for f in sorted(os.listdir(os.path.join(ROOT, "build_og"))):
        if f.endswith(".jpg"):
            shutil.copy2(os.path.join(ROOT, "build_og", f), os.path.join(DIST, "assets", "img", f))

    env = Environment(loader=FileSystemLoader(os.path.join(ROOT, "templates")), autoescape=False,
                      trim_blocks=True, lstrip_blocks=True)
    logo = Markup(open(os.path.join(ROOT, "logo.svg"), encoding="utf-8").read()
                  .replace('<svg ', '<svg aria-hidden="true" focusable="false" ', 1))
    g = dict(base=C.BASE, year=YEAR, css=css, js=js, og=og, logo=logo, wa=wa, default_msg=C.DEFAULT_MSG,
             wa_icon=Markup(C.ICON["wa"]), check_icon=Markup(C.ICON["check"]), tiers=C.TIERS, includes=C.INCLUDES)

    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    urls = []
    # home (part of its copy lives in the template)
    page = dict(C.HOME)
    page["url"] = C.BASE + "/"
    home_tpl = open(os.path.join(ROOT, "templates", "home.html"), encoding="utf-8").read()
    lm = lastmod(state, "", [C.HOME, C.GOALS, C.PLATS, C.STEPS, C.ASK, C.TIERS, home_tpl])
    page["jsonld"] = jsonld_home(page["url"])
    faqs = [{"q": q["q"], "a": Markup(q["a"])} for q in C.HOME["faqs"]]
    html = env.get_template("home.html").render(page=page, goals=C.GOALS, plats=C.PLATS, steps=C.STEPS,
                                                 proofs=[C.PROOFS[k] for k in C.PROOF_ORDER], brands=C.BRANDS,
                                                 ask=C.ASK, guides=[C.REL[k] for k in C.HOME_GUIDES],
                                                 work=C.WORK, apps=C.APPS, faqs=faqs, **g)
    open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(html)
    urls.append((page["url"], "1.0", lm["date"]))

    for p in C.PAGES:
        page = dict(p)
        page["url"] = f"{C.BASE}/{p['slug']}/"
        page["og"] = share_image(p["slug"])
        lm = lastmod(state, p["slug"], p)
        page["jsonld"] = jsonld_page(p, page["url"], lm)
        page["updated"] = date_ar(lm["date"])
        page["faqs"] = [{"q": q["q"], "a": Markup(ltr_sizes(q["a"]))} for q in p.get("faqs", [])]
        page["related"] = [C.REL[k] for k in p["related"]]
        page["body"] = Markup(ltr_sizes(p["body"]))
        page["lead"] = Markup(ltr_sizes(p["lead"]))
        page.setdefault("after", "")
        html = env.get_template("page.html").render(page=page, trust=C.TRUST, **g)
        d = os.path.join(DIST, p["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
        urls.append((page["url"], "0.8", lm["date"]))

    # 404
    page = {"title": "الصفحة مش موجودة | CTRL Solutions", "desc": "الصفحة اللي بتدوّر عليها مش موجودة.",
            "url": C.BASE + "/404.html", "wa_msg": C.DEFAULT_MSG, "contact": "/#contact",
            "jsonld": json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": "404"}, ensure_ascii=False)}
    html = env.get_template("404.html").render(page=page, **g)
    html = html.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    html = html.replace(f'<link rel="canonical" href="{C.BASE}/404.html">\n', "")
    open(os.path.join(DIST, "404.html"), "w", encoding="utf-8").write(html)

    # sitemap + robots + htaccess
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr, d in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {C.BASE}/sitemap.xml\n")
    shutil.copy2(os.path.join(ROOT, "static", "htaccess"), os.path.join(DIST, ".htaccess"))
    # IndexNow (Bing and others): public key file, see tools/indexnow.py
    key = open(os.path.join(ROOT, "static", "indexnow.key"), encoding="utf-8").read().strip()
    open(os.path.join(DIST, key + ".txt"), "w", encoding="utf-8").write(key)
    live = {""} | {p["slug"] for p in C.PAGES}
    json.dump({k: v for k, v in state.items() if k in live}, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    print("built", len(urls), "pages;", css, js)


if __name__ == "__main__":
    main()
