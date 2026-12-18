"""Share images (WhatsApp, Facebook...) for each page -> build_og/og-<slug>.jpg. Usage: python3 tools/og.py [slug ...]
Images are cached for a year on the site: to change one that is already live, give it a new file name."""
import os, re, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = open(os.path.join(ROOT, "build_og", "og.html"), encoding="utf-8").read()
WEEK = "باقات من 5,000 جنيه في الأسبوع، شاملة الإعلان والإدارة والتصميم."
# slug: (headline, line under it, card title, card rows) ; no card = the weekly receipt
PAGES = {
    "prices": ("سعر الإعلان الممول في مصر 2026", "فيسبوك وإنستجرام وتيك توك وجوجل. الحساب كله على المكشوف.", None, None),
    "packages": ("باقات إعلانات ممولة بالأسبوع", "5,000 أو 10,000 أو 20,000 جنيه، شاملة الإعلان والإدارة والتصميم.", None, None),
    "facebook-instagram-ads": ("إعلانات ممولة على فيسبوك وإنستجرام", WEEK, None, None),
    "tiktok-ads": ("إعلان تيك توك مرتبط بالواتساب", WEEK, None, None),
    "tiktok-promote": ("ترويج تيك توك بفودافون كاش", "بنفسك من التطبيق، أو نروّج الفيديو بدالك.", "نروّجه إزاي؟", ["تبعت لينك الفيديو", "تحوّل فودافون كاش", "تبعت كود الفيديو", "تستلم تقرير"]),
    "google-ads": ("اظهر في جوجل لما حد يدوّر على خدمتك", WEEK, None, None),
    "youtube-ads": ("إعلان ممول على اليوتيوب", "الأنواع والسعر وطريقة العمل.", "بتدفع على إيه؟", ["قابل للتخطي: 30 ثانية", "بامبر: الظهور", "شورتس: 10 ثواني", "وسط الفيديوهات: الضغطة"]),
    "messages-ads": ("خلي الزباين تكلمك على الواتساب", "إعلان رسايل على فيسبوك وإنستجرام.", None, None),
    "website-sales-ads": ("أوردرات أكتر لمتجرك الإلكتروني", "إعلانات مبيعات مع ربط البيكسل وتتبع الأوردرات.", None, None),
    "video-promotion": ("ترويج ريلز وفيديوهات فيسبوك وإنستجرام", "مشاهدات حقيقية على نفس البوست بتاعك.", None, None),
    "page-promotion": ("تمويل صفحتك وترويج المنشورات", "فيسبوك وإنستجرام وتيك توك، وتدفع فودافون كاش.", None, None),
    "pay-without-visa": ("ادفع إعلانك بفودافون كاش من غير فيزا", "أو إنستاباي أو تحويل بنكي، وإحنا نشحن الإعلان.", None, None),
    "industries": ("إعلانات ممولة حسب نوع نشاطك", "كل نشاط ليه طريقة إعلان بتجيب معاه نتيجة.", "نشاطك إيه؟", ["ملابس وعطور", "مطاعم وكافيهات", "عيادات وصالونات", "عقارات وإلكترونيات"]),
    "how-to-make-ad": ("طريقة عمل إعلان ممول خطوة بخطوة", "شرح بالبلدي لفيسبوك وإنستجرام.", "الخطوات", ["اختار الهدف", "حدد الجمهور", "حط الميزانية", "اكتب الإعلان وانشر"]),
    "ad-copy-examples": ("صيغة إعلان ممول جاهزة", "انسخ النموذج وعدّل على نشاطك.", "محل ملابس", ["[تيشيرت] بـ [350] جنيه", "مقاسات [L] لـ [3XL]", "عاين قبل ما تدفع", "ابعتلنا على الواتساب"]),
    "ad-account-restricted": ("الحساب الإعلاني مقيد أو معطل؟", "الأسباب وخطوات المراجعة الرسمية من ميتا.", "مشكلتك أنهي نوع؟", ["مقيد أو معطل", "مغلق", "دفعة اترفضت", "إعلان مرفوض"]),
    "ad-sizes": ("مقاسات البوستات والإعلانات 2026", "الجدول كامل، وأداة تظبّط صورتك على المقاس.", "بالبكسل", ["بوست <bdi dir='ltr'>1080 × 1350</bdi>", "ستوري وريلز <bdi dir='ltr'>1080 × 1920</bdi>", "غلاف <bdi dir='ltr'>851 × 315</bdi>", "يوتيوب <bdi dir='ltr'>1920 × 1080</bdi>"]),
    "restaurant-marketing": ("تسويق مطعم أو كافيه: أفكار وخطة شهر", "ومعاها حاسبة: العرض بيكسّبك ولا بيخسّرك؟", "خطة الشهر", ["1. ظبّط المنيو والخرايط", "2. جرّب طبقين بإعلانين", "3. كبّر اللي كسب", "4. رجّع زباينك"]),
    "price-on-private": ("«السعر على الخاص» مخالفة: الغرامة كام؟", "القانون بيقول إيه، وتكتب السعر إزاي.", "بدل «على الخاص» اكتب", ["[المنتج] بـ [350] جنيه", "التوصيل [60] جنيه", "المقاسات وأسعارها", "العرض لحد [الخميس]"]),
    "sell-online": ("إزاي تبيع أونلاين من البيت في مصر", "من أول صفحة لأول أوردر، ومعاها حاسبة مكسب.", "الخطوات", ["المنتج والمكسب", "الصفحة والتصوير", "الشحن والاستلام", "أول إعلان"]),
    "clinic-marketing": ("تسويق العيادات: إعلانات تجيب حجوزات", "الترخيص، والكلام الممنوع، ونماذج جاهزة.", "قبل ما تعلن", ["ترخيص الإعلان", "خدمة واحدة في الإعلان", "العنوان والمواعيد والسعر", "حد يرد ويأكد الحجز"]),
    "shop-marketing": ("طرق جذب الزبائن للمحل", "12 فكرة تزوّد مبيعات محلك، ومعاها حاسبة للعروض.", "ابدأ بإيه؟", ["يافطة وسعر واضح", "خرايط جوجل", "واتساب بيزنس", "إعلان حوالين المحل"]),
    "media-buyer": ("ميديا باير في مصر: تختاره إزاي؟", "بيعمل إيه، وبيتحاسب إزاي، و7 أسئلة قبل ما تتفق.", "اسأله", ["كام بيروح للإعلان؟", "هشوف الأرقام منين؟", "محتاج الباسورد؟", "بتضمن رقم؟"]),
    "websites-apps": ("ويب سايت ومتجر وأبليكيشن لنشاطك", "مربوطين بإعلاناتك من أول يوم.", "بنعمل إيه؟", ["متجر إلكتروني", "موقع تعريفي", "أبليكيشن أندرويد", "ربط بالبيكسل"]),
    "work": ("سابقة أعمال CTRL Solutions", "نتايج إعلانات، وبراندات، ومواقع وأبليكيشنات.", "من شغلنا", ["حملات إعلانية", "إطلاق متاجر", "مواقع وأبليكيشنات", "إنتاج فيديو"]),
}


def page_html(h, p, t, rows):
    s = re.sub(r"<h1>.*?</h1><p>.*?</p>", lambda m: f"<h1>{h}</h1><p>{p}</p>", BASE, flags=re.S)
    if rows:
        lis = "".join(f'<div class="row"><b>{r}</b></div>' for r in rows)
        a, b = s.index('<div class="r">'), s.index("</body>")
        s = s[:a] + f'<div class="r"><div style="font-size:28px;font-weight:800;margin-bottom:8px">{t}</div>{lis}</div>' + s[b:]
    return s


with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = os.path.join(ROOT, "build_og", "_tmp.html")
    for slug in (sys.argv[1:] or PAGES):
        open(tmp, "w", encoding="utf-8").write(page_html(*PAGES[slug]))
        pg.goto("file://" + os.path.abspath(tmp))
        pg.evaluate("document.fonts.ready")
        # no divider after the last card line, and some air under the logo
        pg.add_style_tag(content=".r .row:last-child{border-bottom:0}svg{display:block;margin-bottom:26px}")
        pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(ROOT, "build_og", f"og-{slug}.jpg"), type="jpeg", quality=80)
        print("og", slug, os.path.getsize(os.path.join(ROOT, "build_og", f"og-{slug}.jpg")))
    os.remove(tmp)
    b.close()
