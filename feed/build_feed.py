"""Builds works.json (English + Arabic) for the CTRL Solutions iOS app from the live website.

Usage:  python3 feed/build_feed.py [--src DIR] [--out FILE] [--seed DIR]
  --src   read index.html / ar/index.html from a local mirror instead of https://ctrlsolutions-eg.com
  --out   where to write works.json (default feed/works.json)
  --seed  also download every image the feed uses into DIR/<same path> (bundled in the app for offline use)

Everything comes from the site itself: names, descriptions, numbers, images and links.
Nothing is invented here; if the site changes, rerun this and redeploy works.json.
"""
import argparse, datetime as dt, io, json, os, re, sys, urllib.parse, urllib.request

from bs4 import BeautifulSoup

BASE = "https://ctrlsolutions-eg.com"
UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def page(src, lang):
    path = "index.html" if lang == "en" else "ar/index.html"
    if src:
        html = open(os.path.join(src, path), encoding="utf-8").read()
    else:
        html = fetch(BASE + ("/" if lang == "en" else "/ar/")).decode("utf-8")
    return BeautifulSoup(html, "html.parser")


def tx(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()


def own_text(el):
    """Text of an element without its child links (e.g. product h4 = name + <a>domain</a>)."""
    if el is None:
        return ""
    parts = [s for s in el.find_all(string=True, recursive=False)]
    for child in el.children:
        if getattr(child, "name", None) in ("bdi", "span", "b", "strong"):
            parts.append(child.get_text(" ", strip=True))
    return re.sub(r"\s+", " ", " ".join(p.strip() for p in parts if p.strip())).strip()


def L(en, ar):
    return {"en": en, "ar": ar or en}


def stem(path):
    return os.path.splitext(os.path.basename(path or ""))[0].replace(".w", "")


def img_src(el):
    i = el.find("img") if el is not None else None
    return i.get("src") if i is not None else None


def pairs(en_items, ar_items, what):
    if len(en_items) != len(ar_items):
        sys.exit(f"{what}: {len(en_items)} English items but {len(ar_items)} Arabic items — the pages differ, stopping")
    return list(zip(en_items, ar_items))


def build(src):
    en, ar = page(src, "en"), page(src, "ar")
    feed = {"version": 1, "generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "base": BASE}

    # WhatsApp number from the site's own links
    wa = next((a["href"] for a in en.find_all("a", href=True) if "wa.me/" in a["href"]), "https://wa.me/islammohamedx")
    feed["whatsapp"] = urllib.parse.urlparse(wa).path.strip("/")

    # hero
    he, ha = en.find(id="hero-title"), ar.find(id="hero-title")
    sub_e = he.find_parent("section").find("p")
    sub_a = ha.find_parent("section").find("p")
    feed["hero"] = {"title": L(tx(he), tx(ha)), "sub": L(tx(sub_e), tx(sub_a))}

    # section titles for the four work tabs + the studio strip
    sections = []
    for (we, wa_) in pairs(en.find(id="work").find_all(class_="work-head"), ar.find(id="work").find_all(class_="work-head"), "work heads"):
        sections.append({"title": L(tx(we.find(class_="work-title")), tx(wa_.find(class_="work-title"))),
                         "sub": L(tx(we.find(class_="work-sub")), tx(wa_.find(class_="work-sub")))})
    ids = ["site", "app", "system", "product", "studio"]
    feed["sections"] = [dict(id=i, **s) for i, s in zip(ids, sections)]
    tabs_e = [re.sub(r"\s*\d+$", "", b.contents[0].strip()) for b in en.find(class_="wtabs").find_all("button")]
    tabs_a = [re.sub(r"\s*\d+$", "", b.contents[0].strip()) for b in ar.find(class_="wtabs").find_all("button")]
    for s, te, ta in zip(feed["sections"], tabs_e, tabs_a):
        s["tab"] = L(te, ta)
    feed["sections"][4]["tab"] = feed["sections"][4]["title"]

    works = []

    # studio strip (images posted on Instagram / launches)
    strip_e = en.find(id="work").find(class_="strip").find_all("a")
    strip_a = ar.find(id="work").find(class_="strip").find_all("a")
    studio = []
    for e, a in pairs(strip_e, strip_a, "studio"):
        fe, fa = e.find("figure"), a.find("figure")
        im = fe.find("img")
        studio.append({"id": "studio-" + stem(im["src"]), "kind": "studio",
                       "name": L(tx(fe.find("b")), tx(fa.find("b"))), "type": L(tx(fe.find("span")), tx(fa.find("span"))),
                       "image": im["src"], "imageW": int(im.get("width") or 0), "imageH": int(im.get("height") or 0),
                       "link": e.get("href")})

    site_shot = {"New website", "Store redesign", "E-commerce launch", "Website and dashboard", "Website launch"}

    # websites
    for e, a in pairs(en.find(id="wp-sites").find_all("li", class_="site"), ar.find(id="wp-sites").find_all("li", class_="site"), "sites"):
        link = e.find("a", class_="site-link")
        nolink_e, nolink_a = e.find(class_="site-nolink"), a.find(class_="site-nolink")
        logo = img_src(e.find(class_="site-top"))
        name_e = tx(e.find("h4"))
        w = {"id": "site-" + (stem(logo) if logo else re.sub(r"[^a-z0-9]+", "-", name_e.lower()).strip("-")), "kind": "site",
             "name": L(name_e, tx(a.find("h4"))), "type": L(tx(e.find(class_="plat")), tx(a.find(class_="plat"))),
             "desc": L(tx(e.find("p")), tx(a.find("p"))), "logo": logo}
        if not logo:
            w["mono"] = tx(e.find(class_="txt-tile"))
        if link is not None:
            w["link"] = link["href"]
            w["linkLabel"] = tx(link)
        elif nolink_e is not None:
            w["linkLabel"] = tx(nolink_e)
        shot = next((s for s in studio if s["name"]["en"] == name_e and s["type"]["en"] in site_shot), None)
        if shot:
            w.update(image=shot["image"], imageW=shot["imageW"], imageH=shot["imageH"])
        works.append(w)

    # apps
    for e, a in pairs(en.find(id="wp-apps").find_all("li", class_="papp"), ar.find(id="wp-apps").find_all("li", class_="papp"), "apps"):
        ph = e.find(class_="papp-ph").find("img")
        ide, ida = e.find(class_="papp-id"), a.find(class_="papp-id")
        ic = ide.find("img")
        store = e.find("a", href=re.compile(r"play\.google|apps\.apple"))
        w = {"id": "app-" + stem(ph["src"]), "kind": "app",
             "name": L(tx(ide.find("h4")), tx(ida.find("h4"))), "type": L(tx(ide.find("span")), tx(ida.find("span"))),
             "desc": L(tx(e.find("p", recursive=False)), tx(a.find("p", recursive=False))),
             "logo": ic["src"] if ic else None, "image": ph["src"],
             "imageW": int(ph.get("width") or 0), "imageH": int(ph.get("height") or 0),
             "platforms": [L(tx(x), tx(y)) for x, y in zip(e.find(class_="plats").find_all(class_="plat"), a.find(class_="plats").find_all(class_="plat"))]}
        if store is not None:
            w["store"] = store["href"]
        works.append(w)

    # systems
    for e, a in pairs(en.find(id="wp-systems").find_all("li", class_="sys"), ar.find(id="wp-systems").find_all("li", class_="sys"), "systems"):
        sh = e.find(class_="sys-shot")
        shot = sh.find("img")["src"] if sh is not None and sh.find("img") else None
        ide, ida = e.find(class_="sys-id"), a.find(class_="sys-id")
        logo = ide.find("img")
        name_e = tx(ide.find("h4"))
        w = {"id": "system-" + (stem(shot) if shot else re.sub(r"[^a-z0-9]+", "-", name_e.lower()).strip("-")), "kind": "system",
             "name": L(name_e, tx(ida.find("h4"))), "type": L(tx(ide.find("div").find("span")), tx(ida.find("div").find("span"))),
             "desc": L(tx(e.find("p", recursive=False)), tx(a.find("p", recursive=False))),
             "logo": logo["src"] if logo else None,
             "tags": [L(tx(x), tx(y)) for x, y in zip(e.find(class_="tags").find_all(class_="tag"), a.find(class_="tags").find_all(class_="tag"))]}
        if not logo:
            w["mono"] = tx(ide.find(class_="mono"))
        if shot:
            w["image"] = shot
        works.append(w)

    # our products
    for e, a in pairs(en.find(id="wp-products").find_all("li"), ar.find(id="wp-products").find_all("li"), "products"):
        link = e.find("a", href=True)
        logo = e.find("img")
        name_e = own_text(e.find("h4"))
        w = {"id": "product-" + re.sub(r"[^a-z0-9]+", "-", name_e.lower()).strip("-"), "kind": "product",
             "name": L(name_e, own_text(a.find("h4"))), "desc": L(tx(e.find("p")), tx(a.find("p"))),
             "logo": logo["src"] if logo else None}
        if not logo:
            w["mono"] = "CTRL"
        if link is not None:
            w["link"] = link["href"]
            w["linkLabel"] = tx(link)
        works.append(w)

    works.extend(studio)
    feed["works"] = works

    # results: headline numbers
    stats = []
    for e, a in pairs(en.find(id="results").find(class_="big").find_all("div", recursive=False),
                      ar.find(id="results").find(class_="big").find_all("div", recursive=False), "stats"):
        dd_e, dd_a = e.find("dd"), a.find("dd")
        stats.append({"value": tx(dd_e.find("bdi")), "unit": L(tx(dd_e.find("small")), tx(dd_a.find("small"))),
                      "label": L(tx(e.find("dt")), tx(a.find("dt")))})
    feed["stats"] = stats
    feed["statsNote"] = L(tx(en.find(id="results").find(class_="big-src")), tx(ar.find(id="results").find(class_="big-src")))
    feed["resultsTitle"] = L(tx(en.find(id="results-title")), tx(ar.find(id="results-title")))
    feed["resultsSub"] = L(tx(en.find(id="results").find(class_="lede")), tx(ar.find(id="results").find(class_="lede")))

    # results: case studies
    cases = []
    for e, a in pairs(en.find(id="results").find_all("article", class_="case"), ar.find(id="results").find_all("article", class_="case"), "cases"):
        rows = []
        for re_, ra in pairs(e.find(class_="ledger").find_all("div", recursive=False), a.find(class_="ledger").find_all("div", recursive=False), "case rows"):
            d_e, d_a = re_.find("dd", class_="d"), ra.find("dd", class_="d")
            rows.append({"label": L(tx(re_.find("dt")), tx(ra.find("dt"))), "value": tx(re_.find("dd", class_="v")),
                         "valueAr": tx(ra.find("dd", class_="v")),
                         "note": L(tx(d_e), tx(d_a)), "up": bool(d_e and "up" in (d_e.get("class") or []))})
        did_e, did_a = e.find(class_="did"), a.find(class_="did")
        logo = e.find(class_="case-brand").find("img")
        cases.append({"brand": L(tx(e.find(class_="case-brand")), tx(a.find(class_="case-brand"))),
                      "logo": logo["src"] if logo else None,
                      "title": L(tx(e.find("h3")), tx(a.find("h3"))), "desc": L(tx(e.find("p")), tx(a.find("p"))),
                      "rows": rows,
                      "did": [L(tx(x), tx(y)) for x, y in zip(did_e.find_all("li"), did_a.find_all("li"))] if did_e else [],
                      "source": L(tx(e.find_all("p", class_="src")[-1]), tx(a.find_all("p", class_="src")[-1]))})
    feed["cases"] = cases

    # results: screenshots from Ads Manager / Business Suite (names blurred on the site already)
    pe, pa = en.find(id="bp-shots"), ar.find(id="bp-shots")
    proof = []
    for e, a in pairs(pe.find_all("figure"), pa.find_all("figure"), "proof"):
        im = e.find("img")
        proof.append({"image": im["src"], "caption": L(tx(e.find("figcaption")), tx(a.find("figcaption")))})
    feed["proof"] = proof
    srcs_e = [tx(p) for p in pe.find_all("p")]
    srcs_a = [tx(p) for p in pa.find_all("p")]
    feed["proofNote"] = L(" ".join(srcs_e), " ".join(srcs_a))

    # clients
    clients, seen = [], set()
    be, ba = en.find(id="brands"), ar.find(id="brands")
    items_e = be.find_all("li", class_="mq-item")
    items_a = ba.find_all("li", class_="mq-item")
    for e, a in pairs(items_e, items_a, "clients"):
        im = e.find("img")
        name = tx(e.find(["b", "strong", "h4"])) or (im.get("alt", "").replace(" logo", "") if im else "")
        if not name or name in seen:
            continue
        seen.add(name)
        field_e, field_a = tx(e.find("small")), tx(a.find("small"))
        clients.append({"name": L(name, tx(a.find(["b", "strong", "h4"])) or name), "field": L(field_e, field_a),
                        "logo": im["src"] if im else None})
    feed["clients"] = clients
    feed["clientsTitle"] = L(tx(be.find(["h2", "h3"])), tx(ba.find(["h2", "h3"])))
    feed["clientsSub"] = L(tx(be.find(class_="brands-head").find("p")), tx(ba.find(class_="brands-head").find("p")))

    # services (Ctrl + A / C / V / S / T)
    services = []
    for key, pid in zip("ACVST", ["panel-ads", "panel-content", "panel-video", "panel-stores", "panel-talents"]):
        e, a = en.find(id=pid), ar.find(id=pid)
        ul_e, ul_a = e.find("ul"), a.find("ul")
        link = e.find("a", href=True)
        ps_e = [tx(p) for p in e.find_all("p")]
        ps_a = [tx(p) for p in a.find_all("p")]
        services.append({"key": key, "title": L(tx(e.find(["h3", "h2"])), tx(a.find(["h3", "h2"]))),
                         "desc": L(ps_e[0] if ps_e else "", ps_a[0] if ps_a else ""),
                         "result": L(ps_e[1] if len(ps_e) > 1 else "", ps_a[1] if len(ps_a) > 1 else ""),
                         "bullets": [L(tx(x), tx(y)) for x, y in zip(ul_e.find_all("li"), ul_a.find_all("li"))] if ul_e else [],
                         "url": urllib.parse.urljoin(BASE, link["href"]) if link else None,
                         "urlAr": urllib.parse.urljoin(BASE, a.find("a", href=True)["href"]) if a.find("a", href=True) else None})
    # the brief's checkbox labels for each service, straight from the contact form
    needs_e = [i.get("value") for i in en.find(id="brief").find_all("input", attrs={"name": "need"})]
    needs_a = [i.get("value") for i in ar.find(id="brief").find_all("input", attrs={"name": "need"})]
    for s, ne, na in zip(services, needs_e, needs_a):
        s["need"] = L(ne, na)
    feed["services"] = services
    feed["servicesTitle"] = L(tx(en.find(id="services-title")), tx(ar.find(id="services-title")))

    # founder
    fe, fa = en.find(id="founder"), ar.find(id="founder")
    cap_e, cap_a = fe.find("figcaption"), fa.find("figcaption")
    name_e, name_a = tx(cap_e.find("b")), tx(cap_a.find("b"))
    role_e = tx(cap_e).replace(name_e, "", 1).strip(" ,—-")
    role_a = tx(cap_a).replace(name_a, "", 1).strip(" ,—-")
    bio_e = " ".join(tx(p) for p in fe.find_all("p") if "quote" not in (p.get("class") or []))
    bio_a = " ".join(tx(p) for p in fa.find_all("p") if "quote" not in (p.get("class") or []))
    photo = fe.find("img")
    feed["founder"] = {"title": L(tx(fe.find("h2")), tx(fa.find("h2"))), "name": L(name_e, name_a), "role": L(role_e, role_a),
                       "quote": L(tx(fe.find(class_="quote")), tx(fa.find(class_="quote"))), "bio": L(bio_e, bio_a),
                       "photo": photo["src"] if photo else None,
                       "url": BASE + "/islam-mohamed/", "urlAr": BASE + "/ar/islam-mohamed/"}
    return feed


def images(feed):
    out = set()

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("image", "logo", "photo") and isinstance(v, str) and v.startswith("/assets/"):
                    out.add(v)
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(feed)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "works.json"))
    ap.add_argument("--seed")
    args = ap.parse_args()
    feed = build(args.src)
    paths = images(feed)
    if args.seed:
        from PIL import Image
        sizes = {}
        for p in paths:
            dest = os.path.join(args.seed, p.lstrip("/"))
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if not os.path.exists(dest):
                open(dest, "wb").write(fetch(BASE + p))
            with Image.open(dest) as im:
                sizes[p] = im.size
        # fill in real pixel sizes so the app can lay out before images load
        for w in feed["works"] + feed["proof"]:
            if w.get("image") in sizes:
                w["imageW"], w["imageH"] = sizes[w["image"]]
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    json.dump(feed, open(args.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kinds = {}
    for w in feed["works"]:
        kinds[w["kind"]] = kinds.get(w["kind"], 0) + 1
    print(f"works.json: {kinds}, {len(feed['stats'])} stats, {len(feed['cases'])} cases, {len(feed['proof'])} proof shots, "
          f"{len(feed['clients'])} clients, {len(feed['services'])} services, {len(paths)} images")


if __name__ == "__main__":
    main()
