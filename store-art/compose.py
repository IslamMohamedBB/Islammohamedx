"""Frames raw simulator screenshots into App Store screenshots (1290x2796) with a headline.
Usage: python3 compose.py <raw_dir> <out_dir>"""
import os, sys, base64, json
from playwright.sync_api import sync_playwright

RAW, OUT = sys.argv[1], sys.argv[2]
FONTS = "/home/claude/ctrl-app/ios/CTRLSolutions/Fonts"
W, H = 1290, 2796

COPY = {
    "01-work":    {"ar": ("كل شغلنا في مكان واحد", "مواقع ومتاجر وتطبيقات وأنظمة وحملات"),
                   "en": ("All our work in one place", "Websites, stores, apps, systems and campaigns")},
    "03-app":     {"ar": ("كل شغلانة بالتفاصيل", "صور ووصف ولينكات، واحفظ اللي يعجبك"),
                   "en": ("Every project in detail", "Screenshots, links, and save what you like")},
    "05-results": {"ar": ("أرقام مش وعود", "من Meta Ads Manager وBusiness Suite"),
                   "en": ("Numbers, not promises", "Straight from Meta Ads Manager and Business Suite")},
    "06-calc":    {"ar": ("اعرف ربح الأوردر الحقيقي", "بعد التأكيد والتسليم والمرتجع"),
                   "en": ("Know your real profit per order", "After confirmation, delivery and returns")},
    "02-apps":    {"ar": ("تطبيقات آيفون وأندرويد عملناها", "متاجر وحجوزات وتعليم وولاء"),
                   "en": ("iPhone and Android apps we built", "Stores, bookings, learning and loyalty")},
    "04-system":  {"ar": ("أنظمة بتشغّل بيزنس حقيقي", "كاشير وERP وعيادات ومكالمات"),
                   "en": ("Systems that run real businesses", "Cashier, ERP, clinic and call systems")},
    "07-contact": {"ar": ("ابدأ مشروعك في دقيقة", "والرسالة هتفتح جاهزة على واتساب"),
                   "en": ("Start a project in a minute", "Your message opens ready in WhatsApp")},
    "08-sites":   {"ar": ("مواقع ومتاجر بتبيع", "شوبيفاي ووُلت وبرمجة خاصة"),
                   "en": ("Stores and websites that sell", "Shopify, Wuilt and custom builds")},
}
ORDER = ["01-work", "03-app", "05-results", "06-calc", "02-apps", "04-system", "07-contact", "08-sites"]

def font_face(name, file):
    data = base64.b64encode(open(os.path.join(FONTS, file), "rb").read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/ttf;base64,{data}) format('truetype');}}"

CSS_FONTS = (font_face("Unbounded", "Unbounded-SemiBold.ttf") + font_face("Alexandria", "Alexandria-Bold.ttf")
             + font_face("Plex", "IBMPlexSansArabic-Regular.ttf") + font_face("Instrument", "InstrumentSans-Regular.ttf"))

def page(lang, title, sub, shot_b64):
    rtl = lang == "ar"
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>
{CSS_FONTS}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#171717}}
.bg{{position:absolute;inset:0;background:
 radial-gradient(900px 760px at {'92%' if rtl else '8%'} 4%, rgba(246,160,60,.42), rgba(246,160,60,0) 70%),
 radial-gradient(760px 700px at {'80%' if rtl else '20%'} 16%, rgba(250,103,95,.20), rgba(250,103,95,0) 70%),
 radial-gradient(1100px 1000px at {'8%' if rtl else '92%'} 96%, rgba(122,60,240,.55), rgba(122,60,240,0) 70%),
 radial-gradient(900px 900px at {'20%' if rtl else '80%'} 80%, rgba(206,55,152,.35), rgba(206,55,152,0) 70%), #171717}}
.head{{position:absolute;top:150px;left:96px;right:96px;text-align:center}}
h1{{margin:0;color:#f4f2ee;font-family:{"'Alexandria'" if rtl else "'Unbounded'"};font-weight:700;
   font-size:{104 if rtl else 92}px;line-height:{1.28 if rtl else 1.1};letter-spacing:{0 if rtl else -2}px}}
p{{margin:30px 0 0;color:#a8a39d;font-family:{"'Plex'" if rtl else "'Instrument'"};font-size:52px;line-height:1.4}}
.dev{{position:absolute;left:50%;bottom:-6px;transform:translateX(-50%);width:1000px;height:{round(1000*2796/1290)+40}px;
   border-radius:132px;background:#0b0b0b;padding:22px;box-sizing:border-box;
   box-shadow:0 0 0 2px rgba(255,255,255,.12),0 60px 140px rgba(0,0,0,.65)}}
.dev img{{width:100%;height:auto;display:block;border-radius:112px}}
</style></head><body><div class="bg"></div>
<div class="head"><h1>{title}</h1><p>{sub}</p></div>
<div class="dev"><img src="data:image/png;base64,{shot_b64}"></div></body></html>"""

def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for lang in ("ar", "en"):
            os.makedirs(os.path.join(OUT, lang), exist_ok=True)
            for i, key in enumerate(ORDER, 1):
                raw = os.path.join(RAW, f"{lang}-{key}.png")
                if not os.path.exists(raw):
                    print("missing", raw); continue
                title, sub = COPY[key][lang]
                pg.set_content(page(lang, title, sub, base64.b64encode(open(raw, "rb").read()).decode()))
                pg.wait_for_timeout(250)
                out = os.path.join(OUT, lang, f"{i:02d}_{key}.png")
                pg.screenshot(path=out)
                print("wrote", out)
        b.close()
    # App Store wants RGB without alpha
    from PIL import Image
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".png"):
                fp = os.path.join(root, f)
                Image.open(fp).convert("RGB").save(fp)

main()
