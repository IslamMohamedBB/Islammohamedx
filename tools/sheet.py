"""Cheat sheet of post sizes (page /ad-sizes/) -> src_assets/guides/social-media-sizes-2026.jpg and .pdf
Images are cached for a year on the site: to change one that is already live, give it a new file name."""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NAME = "social-media-sizes-2026"
# name, size, width:height used for the small shape
ROWS = [("بوست فيسبوك وإنستجرام", "1080 × 1350", 4, 5), ("بوست مربع وكاروسيل", "1080 × 1080", 1, 1),
        ("ستوري فيسبوك وإنستجرام وواتساب", "1080 × 1920", 9, 16), ("ريلز وتيك توك وشورتس", "1080 × 1920", 9, 16),
        ("غلاف صفحة فيسبوك", "851 × 315", 851, 315), ("صورة بروفايل الصفحة", "320 × 320", 1, 1),
        ("فيديو يوتيوب", "1920 × 1080", 16, 9), ("صورة مصغرة ليوتيوب", "1280 × 720", 16, 9)]
logo = open(os.path.join(ROOT, "logo.svg"), encoding="utf-8").read()


def shape(w, h, name):
    k = min(96 / w, 78 / h)
    r = "50%" if "بروفايل" in name else "8px"
    return f'<i style="width:{w * k:.0f}px;height:{h * k:.0f}px;border-radius:{r}"></i>'


rows = "".join(f'<div class="row"><span class="s">{shape(w, h, n)}</span><b>{n}</b><em dir="ltr">{s}</em></div>' for n, s, w, h in ROWS)
html = f"""<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><title>مقاسات السوشيال ميديا 2026</title><style>
@font-face{{font-family:A;font-weight:400 800;src:url(../fonts/alexandria-arabic.woff2);unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFC}}
@font-face{{font-family:A;font-weight:400 800;src:url(../fonts/alexandria-latin.woff2);unicode-range:U+0000-00FF}}
*{{box-sizing:border-box}}@page{{margin:0;size:1080px 1350px}}
body{{margin:0;width:1080px;height:1350px;font-family:A;background:#2340E0;color:#0E1B4D;padding:54px 56px 44px;display:flex;flex-direction:column}}
h1{{font-size:62px;line-height:1.25;margin:0;color:#fff;font-weight:800}}
p{{margin:6px 0 28px;color:#DCE3FF;font-size:27px}}
.card{{background:#fff;border-radius:28px;padding:10px 34px;flex:1;display:flex;flex-direction:column;justify-content:space-evenly}}
.row{{display:flex;align-items:center;gap:26px;border-bottom:2px solid #EEF2FD;padding:9px 0}}
.row:last-child{{border:0}}
.s{{width:104px;display:grid;place-items:center;flex:none}}
.s i{{display:block;background:#DCE3FF;border:4px solid #2340E0}}
b{{font-size:30px;font-weight:700;flex:1}}
em{{font-style:normal;font-weight:800;font-size:33px;background:#FFC93C;border-radius:10px;padding:5px 16px;white-space:nowrap}}
.f{{display:flex;justify-content:space-between;align-items:center;color:#fff;font-size:25px;font-weight:600;margin-top:28px}}
.f svg{{height:52px;width:auto;color:#fff}} a{{color:#fff;text-decoration:none}}
</style><body><h1>مقاسات السوشيال ميديا 2026</h1><p>بالبكسل، والرقم اللي على الشمال هو العرض</p><div class="card">{rows}</div>
<div class="f"><a href="https://e3lan.ctrlsolutions-eg.com/ad-sizes/" dir="ltr">e3lan.ctrlsolutions-eg.com/ad-sizes</a>{logo}</div></body></html>"""

out = os.path.join(ROOT, "src_assets", "guides")
os.makedirs(out, exist_ok=True)
tmp = os.path.join(ROOT, "build_og", "_sheet.html")
open(tmp, "w", encoding="utf-8").write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.goto("file://" + os.path.abspath(tmp))
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(200)
    pg.screenshot(path=os.path.join(out, NAME + ".jpg"), type="jpeg", quality=84)
    pg.pdf(path=os.path.join(out, NAME + ".pdf"), width="1080px", height="1350px", print_background=True)
    b.close()
os.remove(tmp)
print({f: os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)})
