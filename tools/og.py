"""Share images (WhatsApp, Facebook...) -> build_og/og-<site>[-<slug>].jpg
Usage: python3 tools/og.py <site> [slug ...]   (no slug = the site image + every page)
Images are cached for a year on the site: to change one that is already live, give it a new file name."""
import importlib, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "sites"))
TPL = open(os.path.join(ROOT, "build_og", "og.html"), encoding="utf-8").read()
CARD = {  # card title, rows, price, kicker, background
    "web": ("داخل في السعر", ["دومين باسم نشاطك", "استضافة لمدة سنة", "لوحة تحكم للطلبات", "دفع عند الاستلام وأونلاين"], "15,000ج", "مواقع ومتاجر", "#2340E0"),
    "apps": ("داخل في السعر", ["تطبيق أندرويد وآيفون", "رفع على جوجل بلاي", "رفع على آب ستور", "من غير حساب مطوّر"], "20,000ج", "تطبيقات موبايل", "#0E1B4D"),
    "publish": ("رفع تطبيقك", ["على حساب CTRL Solutions", "من غير رسوم المتاجر", "صفحة المتجر والخصوصية", "الاختبار المغلق لو مطلوب"], "3,000ج", "رفع التطبيقات", "#2340E0"),
}


def html(key, head, sub):
    t, rows, price, kicker, bg = CARD[key]
    size = 58 if len(head) <= 34 else 50 if len(head) <= 48 else 44
    return (TPL.replace("BG", bg).replace("HSIZE", str(size)).replace("KICKER", kicker).replace("HEAD", head)
            .replace("SUB", sub).replace("CARDT", t).replace("PRICE", price)
            .replace("ROWS", "".join(f'<div class="row"><i></i><span>{r}</span></div>' for r in rows)))


key = sys.argv[1]
S = importlib.import_module(key)
jobs = {"": (S.HOME["h1"], S.BAR[1])}
for p in S.PAGES:
    jobs[p["slug"]] = (p["h1"], S.BAR[1] if p["slug"] != "work" else "متاجر ومواقع وتطبيقات من تنفيذنا")
want = sys.argv[2:] or list(jobs)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = os.path.join(ROOT, "build_og", "_tmp.html")
    for slug in want:
        open(tmp, "w", encoding="utf-8").write(html(key, *jobs[slug]))
        pg.goto("file://" + os.path.abspath(tmp))
        pg.evaluate("document.fonts.ready")
        pg.add_style_tag(content=".r .row:nth-last-child(2){border-bottom:0}")
        pg.wait_for_timeout(150)
        out = os.path.join(ROOT, "build_og", f"og-{key}-{slug}.jpg" if slug else f"og-{key}.jpg")
        pg.screenshot(path=out, type="jpeg", quality=80)
        print("og", os.path.basename(out), os.path.getsize(out))
    os.remove(tmp)
    b.close()
