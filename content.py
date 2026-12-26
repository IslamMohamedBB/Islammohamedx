# -*- coding: utf-8 -*-
"""Content for e3lan.ctrlsolutions-eg.com (Egyptian Arabic)."""

BASE = "https://e3lan.ctrlsolutions-eg.com"
DEFAULT_MSG = "أهلاً CTRL Solutions 👋 جاي من صفحة الإعلانات الممولة. عايز أعمل إعلان لنشاطي: "

# all-inclusive weekly totals; our fee = 20% of the ad spend => ad = total / 1.2
TIERS = []
for name, total in (("باقة البداية", 5000), ("باقة النمو", 10000), ("باقة التوسع", 20000)):
    ad = round(total / 1.2)
    TIERS.append({"name": name, "total": total, "ad": ad, "fee": total - ad})

INCLUDES = [
    "إعداد الحملة واختيار الهدف والجمهور المناسب",
    "تصميم بسيط للإعلان (بوست أو ستوري)",
    "متابعة وتعديل الإعلان طول الأسبوع",
    "تقرير بالصرف والنتايج",
]

ICON = {
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 10.5h7M8.5 14h4.5"/></svg>',
    "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2.5 3.5h2.6l2.3 11.2a1.5 1.5 0 0 0 1.5 1.2h8.9a1.5 1.5 0 0 0 1.5-1.1l1.7-6.8H6.2"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10.5 9.2v5.6l4.6-2.8z" fill="currentColor"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.3l3 3 6-6.3"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>',
}

GOALS = [
    {"icon": ICON["chat"], "t": "رسايل", "href": "/messages-ads/", "link": "إعلان الرسايل بالتفصيل",
     "d": "ناس تبعتلك على الواتساب أو الماسنجر أو الدايركت تسأل عن السعر وتطلب. مناسب للمحلات والخدمات والبيع أونلاين بالدفع عند الاستلام."},
    {"icon": ICON["cart"], "t": "مبيعات على الويب سايت", "href": "/website-sales-ads/", "link": "إعلان المبيعات بالتفصيل",
     "d": "زوار يدخلوا متجرك ويكملوا الأوردر. بنتأكد إن البيكسل شغال عشان المنصة تتعلم مين اللي بيشتري فعلًا."},
    {"icon": ICON["play"], "t": "الفيديو بتاعك ينتشر", "href": "/video-promotion/", "link": "ترويج الفيديو بالتفصيل",
     "d": "فيديو المحل أو المنتج يوصل لناس أكتر بكتير على تيك توك وفيسبوك وإنستجرام ويوتيوب، من نفس البوست بتاعك."},
]

PLATS = [
    {"t": "فيسبوك وإنستجرام", "short": "فيسبوك وإنستجرام", "href": "/facebook-instagram-ads/",
     "d": "إعلان واحد يظهر في الفيد والريلز والستوري والماسنجر."},
    {"t": "تيك توك", "short": "تيك توك", "href": "/tiktok-ads/",
     "d": "فيديوهات قصيرة لجمهور كبير، وزرار ممكن يفتح الواتساب بتاعك."},
    {"t": "جوجل", "short": "جوجل", "href": "/google-ads/",
     "d": "تظهر في أول النتايج لما حد يدوّر على خدمتك."},
    {"t": "يوتيوب", "short": "يوتيوب", "href": "/youtube-ads/",
     "d": "فيديو يظهر قبل الفيديوهات أو وسطها أو بين الشورتس."},
]

STEPS = [
    {"t": "ابعتلنا على واتساب", "d": "قولنا نشاطك إيه، وعايز رسايل ولا مبيعات ولا انتشار."},
    {"t": "نقترح ونجهّز", "d": "نرشحلك المنصة والباقة، ونجهز تصميم الإعلان والاستهداف."},
    {"t": "تدفع الباقة", "d": "بفودافون كاش أو إنستاباي أو تحويل، أو تشحن بكارتك على حسابك."},
    {"t": "الإعلان يشتغل", "d": "نتابعه ونعدّل عليه طول الأسبوع، وتستلم تقرير بالصرف والنتايج."},
]

PROOFS = {
    "laptops": {"file": "laptops.w.webp", "w": 740, "h": 356, "cap": "متجر لابتوبات: أعلى الحملات في قيمة المبيعات، من البداية",
                "alt": "جدول حملات مبيعات لمتجر لابتوبات من مدير إعلانات ميتا، وأسماء الحملات متخبية"},
    "perfume": {"file": "perfume.w.webp", "w": 844, "h": 539, "cap": "براند عطور: أكبر الحملات في الصرف، من البداية",
                "alt": "جدول حملات مبيعات لبراند عطور من مدير إعلانات ميتا، وأسماء الحملات متخبية"},
    "messages": {"file": "messages.w.webp", "w": 506, "h": 466, "cap": "متجر لابتوبات: حملات الرسائل، من البداية",
                 "alt": "جدول حملات رسائل من مدير إعلانات ميتا فيه عدد المحادثات وتكلفة المحادثة، وأسماء الحملات متخبية"},
    "pages": {"file": "pages.w.webp", "w": 678, "h": 792, "cap": "سلسلة محلات عطور: إحصائيات صفحة فيسبوك، 2026",
              "alt": "إحصائيات صفحة فيسبوك لسلسلة محلات عطور: مشاهدات وزيارات ومتابعين"},
}
PROOF_ORDER = ["laptops", "pages", "messages", "perfume"]

BRANDS = [
    ("dd-perfumes", "DD Perfumes Store"), ("lavie", "Lavie Perfumes"), ("a2z", "A2Z Perfumes"),
    ("zan2t", "Zan2t Satat"), ("turkish", "Turkish Perfumes"), ("sama", "Sama Perfumes"),
    ("roza", "Roza Perfumes"), ("evika", "Evika Store"), ("oxen", "OXEN Perfumes"),
    ("perfumes-house", "Perfumes House"), ("perfume-club", "Perfume Club"), ("halim", "Halim Group"),
    ("prizero", "PRIZERO Electronics"), ("moga-laptop", "Moga Laptop"), ("elfateh", "ELFATEH"),
    ("euro-brands", "Euro Brands"), ("rg-originals", "R&G Originals Brands"), ("brands-store", "Brands Store"),
    ("murasaki", "Murasaki Store"), ("kok-store", "KOK Store"), ("mall-issa", "Mall Issa"),
    ("zakharef", "Zakharef Al Nasr"), ("freshii", "Freshii Egypt"), ("maamly", "Maamly"),
    ("amartrips", "Amartrips"), ("abu-eid", "Abu Eid Salon"), ("cool-makers", "Cool Makers"),
    ("home-cool", "Home Cool"), ("emma-spa", "Emma's Spa"), ("ugc-arabia", "UGC ARABIA"),
]
BRANDS = [{"file": f + ".webp", "name": n} for f, n in BRANDS]
TRUST = [b for b in BRANDS if b["file"][:-5] in (
    "dd-perfumes", "lavie", "turkish", "sama", "evika", "prizero", "moga-laptop", "murasaki",
    "zakharef", "freshii", "emma-spa", "home-cool")]

WORK = [
    ("dd-growth.w.webp", "DD Perfumes Store: نمو الصفحة", "تصميم من CTRL Solutions عن زيادة متابعين صفحة محل عطور"),
    ("emma-spa-site.w.webp", "Emma's Spa & Nail Salon: موقع جديد", "شاشة موقع سبا وصالون على الموبايل فيها زرار اتصال وزرار حجز"),
    ("lavie-redesign.w.webp", "Lavie Perfumes: إعادة تصميم المتجر", "إعادة تصميم متجر عطور إلكتروني مع شكل المتجر قبل التعديل"),
    ("a2z-launch.w.webp", "A2Z Perfumes: إطلاق المتجر", "تصميم إعلان إطلاق متجر عطور أونلاين من تنفيذ CTRL Solutions"),
    ("zakharef.w.webp", "زخارف النصر، الأردن: حملة تسويق عقاري", "تصميم حملة تسويق عقاري لشركة عقارات، وفيه عمارات سكنية"),
    ("zs-launch.w.webp", "ZS Store: إطلاق المتجر", "تصميم إعلان إطلاق متجر إلكتروني جديد من تنفيذ CTRL Solutions"),
    ("prizero-site.w.webp", "PRIZERO Electronics: موقع ولوحة تحكم", "متجر لابتوبات وإلكترونيات مفتوح على كمبيوتر وتابلت وموبايل"),
    ("evika-site.w.webp", "Evika Store: إطلاق الموقع", "شاشات متجر عطور على الموبايل: البانر والأقسام وصفحة المنتجات"),
    ("konooz.w.webp", "كنوز: إنتاج برنامج رمضان", "غلاف برنامج رمضان 2025 من إنتاج CTRL Solutions"),
]
WORK = [{"file": f, "cap": c, "alt": a} for f, c, a in WORK]
SITES = [w for w in WORK if w["file"] in (
    "emma-spa-site.w.webp", "lavie-redesign.w.webp", "a2z-launch.w.webp",
    "zs-launch.w.webp", "prizero-site.w.webp", "evika-site.w.webp")]

APPS = [
    {"file": "dd-perfumes.w.webp", "name": "DD Perfumes Store", "alt": "شاشة أبليكيشن متجر عطور: قايمة العطور والأقسام والأسعار"},
    {"file": "turkish.w.webp", "name": "Turkish Perfumes", "alt": "شاشة أبليكيشن عطور فيها المنتجات وزرار إضافة للسلة"},
    {"file": "prizero.w.webp", "name": "PRIZERO", "alt": "شاشة أبليكيشن لابتوبات فيها زرار تسوق وزرار واتساب"},
]


def proof_fig(key, lazy=True):
    p = PROOFS[key]
    lz = ' loading="lazy" decoding="async"' if lazy else ""
    return (f'<figure class="proof"><img src="/assets/img/proof/{p["file"]}" width="{p["w"]}" height="{p["h"]}" '
            f'alt="{p["alt"]}"{lz}><figcaption>{p["cap"]}</figcaption></figure>')


def work_fig(file, cap):
    alt = next(w["alt"] for w in WORK if w["file"] == file)
    return (f'<figure class="proof"><img src="/assets/img/work/{file}" width="720" height="960" alt="{alt}" '
            f'loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>')


def grid_work(items):
    lis = "".join(f'<li><figure><img src="/assets/img/work/{w["file"]}" width="720" height="960" alt="{w["alt"]}" '
                  f'loading="lazy" decoding="async"><figcaption>{w["cap"]}</figcaption></figure></li>' for w in items)
    return f'<ul class="work-grid">{lis}</ul>'


def grid_apps():
    lis = "".join(f'<li><figure><img src="/assets/img/apps/{a["file"]}" width="440" height="900" alt="{a["alt"]}" '
                  f'loading="lazy" decoding="async"><figcaption>{a["name"]}</figcaption></figure></li>' for a in APPS)
    return f'<ul class="apps">{lis}</ul>'


def grid_logos():
    lis = "".join(f'<li><img src="/assets/img/brands/{b["file"]}" width="160" height="160" alt="لوجو {b["name"]}" '
                  f'loading="lazy" decoding="async"></li>' for b in BRANDS)
    return f'<ul class="logos">{lis}</ul>'


def price_table():
    rows = "".join(f'<tr><td>{t["name"]}</td><td>{t["total"]:,}ج</td><td>{t["ad"]:,}ج</td><td>{t["fee"]:,}ج</td></tr>' for t in TIERS)
    return ('<div class="tbl-wrap"><table class="tbl"><caption class="vh">باقات الإعلانات الممولة الأسبوعية</caption>'
            '<thead><tr><th scope="col">الباقة</th><th scope="col">الإجمالي في الأسبوع</th><th scope="col">بيتصرف على الإعلان</th>'
            f'<th scope="col">أتعابنا (20% من الصرف)</th></tr></thead><tbody>{rows}</tbody></table></div>')


# questions to ask any ads company, with our own answers (home page)
ASK = [
    {"q": "كام من فلوسي هيروح للإعلان فعلًا؟",
     "a": "في باقة الـ 5,000 جنيه: 4,167 بتتصرف على الإعلان و833 أتعاب. نسبتنا مكتوبة في كل باقة وثابتة: 20% من الصرف."},
    {"q": "هتاخدوا باسورد صفحتي؟",
     "a": "لأ. بتضيفنا كشريك أو معلن من إعدادات ميتا بيزنس، وتقدر تشيلنا في أي وقت."},
    {"q": "هشوف أرقام ولا هسمع كلام؟",
     "a": "بتستلم تقرير فيه المبلغ اللي اتصرف والنتايج اللي جت منه."},
    {"q": "هبقى مربوط معاكم قد إيه؟",
     "a": "أسبوع. بعده بتشوف النتايج وتقرر تكمّل، أو تكبّر الباقة، أو تغيّر المنصة."},
    {"q": "فين شغلكم؟",
     "a": "في <a href=\"/work/\">سابقة الأعمال</a>: نتايج من حسابات إعلانية بنديرها، وبراندات ومواقع وأبليكيشنات."},
]
HOME_GUIDES = ["howto", "copy", "shop", "size", "ttp", "pay", "promo", "sell", "rest", "clinic", "priv", "ind", "mb", "acc", "yt"]

HOME = {
    "slug": "", "path": "/",
    "title": "شركة إعلانات ممولة في مصر | باقات من 5,000ج | CTRL Solutions",
    "og_title": "إعلانات ممولة لنشاطك من 5,000 جنيه في الأسبوع | CTRL Solutions",
    "desc": "إعلان ممول على فيسبوك وإنستجرام وتيك توك وجوجل بباقات أسبوعية 5,000 و10,000 و20,000 جنيه شاملة التصميم. نسبتنا 20% من الصرف، والدفع فودافون كاش أو إنستاباي.",
    "wa_msg": DEFAULT_MSG,
    "faqs": [
        {"q": "الـ 5,000 جنيه فيها إيه بالظبط؟",
         "a": "<p>4,167 جنيه بتتصرف على الإعلان نفسه، و833 جنيه أتعابنا (20% من صرف الإعلان)، والتصميم البسيط للإعلان داخل الباقة. نفس الحساب في باقة الـ 10,000 والـ 20,000. <a href=\"/packages/\">الفرق بين الباقات</a></p>"},
        {"q": "أدفع فلوس الإعلان إزاي؟",
         "a": "<p>يا إما تدفعلنا بفودافون كاش أو إنستاباي أو تحويل بنكي وإحنا نشحن الإعلان، يا إما تشحن بكارتك على حسابك الإعلاني وتدفعلنا أتعابنا بس. <a href=\"/pay-without-visa/\">تفاصيل الدفع من غير فيزا</a></p>"},
        {"q": "هتضمنولي عدد رسايل أو مبيعات؟",
         "a": "<p>محدش يقدر يضمن رقم ثابت، لأن النتيجة بتفرق حسب المنتج والسعر والعرض والمنافسة. اللي بنعمله إننا نصرف فلوس الإعلان صح، ونتابعه ونعدّل عليه، ونوريك كل الأرقام.</p>"},
        {"q": "التصميم داخل الباقة؟",
         "a": "<p>أيوه، تصميم بسيط للإعلان (بوست أو ستوري) داخل كل الباقات. لو محتاج تصوير أو فيديو احترافي، بنعمله وسعره حسب المطلوب.</p>"},
        {"q": "الباقة لمدة قد إيه؟",
         "a": "<p>الباقة بالأسبوع. بعد الأسبوع بتشوف النتايج وتقرر تكمل، أو تكبّر الباقة، أو تغيّر المنصة.</p>"},
        {"q": "ينفع أعمل إعلان على أكتر من منصة؟",
         "a": "<p>ينفع. في باقة الـ 5,000 بننصح بمنصة واحدة عشان الميزانية ما تتفرقش، ومع الباقات الأكبر بنقسّم حسب نشاطك.</p>"},
        {"q": "بتشتغلوا مع محافظات برا القاهرة؟",
         "a": "<p>أيوه. التواصل كله على الواتساب، فينفع نشتغل مع نشاطك في أي محافظة: القاهرة والجيزة والإسكندرية والمنصورة وطنطا والزقازيق وأسيوط وغيرها. والإعلان نفسه ممكن يستهدف محافظتك أو مدينتك بس.</p>"},
        {"q": "بتعملوا ويب سايت وأبليكيشن؟",
         "a": "<p>أيوه، المواقع والمتاجر من 15,000ج شامل الدومين والاستضافة سنة، والأبليكيشنات من 20,000ج، وسعرهم غير باقات الإعلانات. <a href=\"/websites-apps/\">المواقع والأبليكيشنات</a></p>"},
    ],
}

REL = {
    "prices": {"href": "/prices/", "t": "أسعار الإعلانات الممولة", "d": "الباقات وإزاي بنحسب النسبة"},
    "fb": {"href": "/facebook-instagram-ads/", "t": "إعلان فيسبوك وإنستجرام", "d": "رسايل ومبيعات ومشاهدات"},
    "tt": {"href": "/tiktok-ads/", "t": "إعلان تيك توك", "d": "ومعاه زرار للواتساب"},
    "gg": {"href": "/google-ads/", "t": "إعلانات جوجل", "d": "اظهر للي بيدوّر على خدمتك"},
    "msg": {"href": "/messages-ads/", "t": "إعلان رسايل واتساب", "d": "زباين تكلمك على طول"},
    "sales": {"href": "/website-sales-ads/", "t": "إعلان مبيعات للموقع", "d": "أوردرات على متجرك"},
    "video": {"href": "/video-promotion/", "t": "ترويج فيديو وريلز", "d": "على فيسبوك وإنستجرام"},
    "pay": {"href": "/pay-without-visa/", "t": "دفع إعلانات فيسبوك بفودافون كاش", "d": "من غير فيزا، أو تحوّلنا وإحنا نشحن"},
    "dev": {"href": "/websites-apps/", "t": "مواقع وأبليكيشنات", "d": "متجر أو موقع أو أبليكيشن"},
    "work": {"href": "/work/", "t": "سابقة الأعمال", "d": "نتايج وبراندات ومواقع"},
    "promo": {"href": "/page-promotion/", "t": "تمويل صفحة فيسبوك وتيك توك", "d": "ترويج الصفحة والمنشورات"},
    "ind": {"href": "/industries/", "t": "إعلانات حسب نشاطك", "d": "ملابس، عطور، مطاعم، عقارات، عيادات"},
    "howto": {"href": "/how-to-make-ad/", "t": "طريقة عمل إعلان ممول", "d": "خطوة بخطوة على فيسبوك وإنستجرام"},
    "mb": {"href": "/media-buyer/", "t": "ميديا باير في مصر", "d": "بيعمل إيه وبيتحاسب إزاي"},
    "pkg": {"href": "/packages/", "t": "باقات الإعلانات الممولة", "d": "الفرق بين الباقات وتختار أنهي واحدة"},
    "ttp": {"href": "/tiktok-promote/", "t": "ترويج تيك توك بفودافون كاش", "d": "بنفسك من التطبيق أو نروّجه بدالك"},
    "yt": {"href": "/youtube-ads/", "t": "إعلان ممول على اليوتيوب", "d": "الأنواع والسعر وطريقة العمل"},
    "copy": {"href": "/ad-copy-examples/", "t": "صيغة إعلان ممول جاهزة", "d": "نماذج تنسخها وتعدّل عليها"},
    "acc": {"href": "/ad-account-restricted/", "t": "الحساب الإعلاني مقيد؟", "d": "الأسباب وخطوات المراجعة"},
    "size": {"href": "/ad-sizes/", "t": "مقاسات البوستات والإعلانات", "d": "الجدول وأداة تظبّط صورتك"},
    "rest": {"href": "/restaurant-marketing/", "t": "تسويق المطاعم والكافيهات", "d": "أفكار وعروض وخطة شهر"},
    "clinic": {"href": "/clinic-marketing/", "t": "إعلانات العيادات", "d": "الترخيص والصيغ وخطوات الحجز"},
    "sell": {"href": "/sell-online/", "t": "إزاي تبيع أونلاين", "d": "من أول صفحة لأول أوردر"},
    "priv": {"href": "/price-on-private/", "t": "«السعر على الخاص» ممنوع", "d": "الغرامة وتكتب السعر إزاي"},
    "shop": {"href": "/shop-marketing/", "t": "طرق جذب الزبائن للمحل", "d": "12 فكرة تزوّد مبيعات محلك"},
}

# official sources quoted in the guides
SRC = {
    "pricing": "https://www.facebook.com/business/ads/pricing",
    "apple": "https://www.facebook.com/business/help/704141224249342",
    "learning": "https://www.facebook.com/business/help/112167992830700",
    "review": "https://www.facebook.com/business/help/204798856225114",
    "currency": "https://www.facebook.com/business/help/291404291014138",
    "pharma": "https://transparency.meta.com/policies/ad-standards/restricted-goods-services/drugs-pharmaceuticals/",
    "restrict": "https://www.facebook.com/business/help/975570072950669",
    "fixacc": "https://www.facebook.com/business/help/422289316306981",
    "appeal": "https://www.facebook.com/business/help/530209463124901",
    "closed": "https://www.facebook.com/business/help/1798922733589154",
    "payfail": "https://www.facebook.com/business/help/268196136699959",
    "evade": "https://www.facebook.com/business/help/3858246497787265",
    "noboost": "https://www.facebook.com/business/help/244044399504197",
    "personal": "https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/",
    "tt_promote": "https://support.tiktok.com/ar/using-tiktok/growing-your-audience/use-promote-to-grow-your-tiktok-audience",
    "tt_spark": "https://ads.tiktok.com/help/article/spark-ads?lang=ar",
    "tt_code": "https://ads.tiktok.com/help/article/spark-ads-creation-guide?lang=ar",
    "yt_formats": "https://support.google.com/google-ads/answer/2375464?hl=ar",
    "yt_campaign": "https://support.google.com/google-ads/answer/2375497?hl=ar",
    "yt_promote": "https://support.google.com/youtube/answer/12199105?hl=ar",
    "yt_views": "https://support.google.com/google-ads/answer/2375431?hl=ar",
    "yt_promo": "https://support.google.com/youtube/answer/16869935?hl=ar",
    "health_law": "https://manshurat.org/node/21069",
    "tt_pay": "https://ads.tiktok.com/resources/help/article/supported-methods-of-payment-for-promote?lang=ar",
    "tt_pay_eg": "https://ads.tiktok.com/resources/help/article/europe-middle-east-and-africa-emea-supported-payment-methods?lang=ar",
    "tt_wa_promote": "https://ads.tiktok.com/resources/help/article/how-to-set-up-promote-for-other-messaging-apps?lang=ar",
    "tt_wa_ads": "https://ads.tiktok.com/resources/help/article/how-to-set-up-tiktok-instant-messaging-ads?lang=ar",
    "tt_web": "https://ads.tiktok.com/resources/help/article/how-to-set-up-promote-for-website-visits-and-conversions?lang=ar",
    "tt_account": "https://ads.tiktok.com/resources/help/article/create-tiktok-ads-manager-account?lang=ar",
    "tt_specs": "https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=ar",
    "vf_card": "https://web.vodafone.com.eg/ar/vodafone-cash-online-payment-service",
    "meta_pay_eg": "https://www.facebook.com/business/help/1622234084485141",
    "meta_addpay": "https://www.facebook.com/business/help/132073386867900",
    "meta_health": "https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/",
    "size_feed": "https://www.facebook.com/business/ads-guide/update/image/facebook-feed",
    "size_story": "https://www.facebook.com/business/ads-guide/update/image/instagram-story",
    "size_carousel": "https://www.facebook.com/business/ads-guide/update/carousel/facebook-feed",
    "size_cover": "https://www.facebook.com/help/125379114252045",
    "size_ig": "https://help.instagram.com/1631821640426723",
    "size_yt": "https://support.google.com/google-ads/answer/13547298?hl=ar",
    "gbp_rest": "https://support.google.com/business/answer/14189260?hl=ar",
    "law181": "https://lawyeregypt.net/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%AD%D9%85%D8%A7%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%87%D9%84%D9%83-%D8%B1%D9%82%D9%85-181-%D9%84%D8%B3%D9%86%D8%A9-2018/",
    "cpa_price": "https://www.masrawy.com/news/news_egypt/details/2026/12/8/3090698/",
    "fb_page": "https://www.facebook.com/help/104002523024878",
    "meta_loc": "https://www.facebook.com/business/help/365561350785642",
    "gbp_add": "https://support.google.com/business/answer/2911778?hl=ar",
    "meta_genai": "https://www.facebook.com/business/news/generative-ai-features-for-ads-coming-to-all-advertisers",
    "ctwa_page": "https://www.facebook.com/business/help/1874973492831043",
    "ctwa_am": "https://www.facebook.com/business/help/447934475640650",
    "meta_funds": "https://www.facebook.com/business/help/350519228479855",
    "meta_funds_methods": "https://www.facebook.com/business/help/311330675698510",
    "tt_budget": "https://ads.tiktok.com/help/article/budget?lang=ar",
}


def src(key, label="المصدر: ميتا"):
    return f'<a href="{SRC[key]}" target="_blank" rel="noopener">{label}</a>'


def tpl(title, *lines):
    """A ready ad text with a copy button (the button appears only when JS runs)."""
    return (f'<figure class="tpl"><figcaption><b>{title}</b><button type="button" class="cp" data-copy="{title}" hidden>نسخ</button>'
            f'</figcaption><blockquote>{"".join(f"<span>{x}</span>" for x in lines)}</blockquote></figure>')


def orders(n):
    """Arabic count of orders: 2 -> أوردرين, 3-10 -> أوردرات, 11+ -> أوردر."""
    return "أوردر واحد" if n == 1 else "أوردرين" if n == 2 else f"{n:,} أوردرات" if 3 <= n <= 10 else f"{n:,} أوردر"


def breakeven(profit=200):
    """Orders needed to cover each package (site.js recalculates when the profit changes)."""
    rows = ""
    for t in TIERS:
        n = -(-t["total"] // profit)
        rows += (f'<tr data-total="{t["total"]}"><td>{t["total"]:,}ج</td><td data-n>{orders(n)}</td>'
                 f'<td data-d>{orders(-(-n // 7))}</td></tr>')
    return (f'<div class="calc" id="calc" data-calc><label for="profit">مكسبك في الأوردر الواحد بالجنيه</label>'
            f'<input id="profit" type="text" inputmode="numeric" maxlength="7" value="{profit}" dir="ltr">'
            '<p class="calc-h">بعد تمن البضاعة والتوصيل، وقبل الإعلان.</p>'
            '<table class="tbl"><thead><tr><th scope="col">الباقة</th><th scope="col">محتاجة كام أوردر؟</th>'
            f'<th scope="col">يعني في اليوم حوالي</th></tr></thead><tbody aria-live="polite">{rows}</tbody></table></div>')


def field(label, value, maxlength=7):
    return (f'<label>{label}<input type="text" inputmode="decimal" maxlength="{maxlength}" value="{value}" dir="ltr"></label>')


def results(rows):
    return '<dl class="res" aria-live="polite">' + "".join(f"<div><dt>{t}</dt><dd>{v}</dd></div>" for t, v in rows) + "</dl>"


# words of the discount calculator: a dish (restaurants, the default) or a piece (shops)
DISH = {"price": "سعر الطبق", "cost": "تكلفته عليك", "in": "في الطبق", "ten": "10 أطباق",
        "units": ("طبق واحد", "طبقين", "أطباق", "طبق"), "loss": "بتخسر في كل طبق",
        "hint": "التكلفة يعني الخامات والتغليف، من غير الإيجار والمرتبات."}
PIECE = {"price": "سعر القطعة", "cost": "تكلفتها عليك", "in": "في القطعة", "ten": "10 قطع",
         "units": ("قطعة واحدة", "قطعتين", "قطع", "قطعة"), "loss": "بتخسر في كل قطعة",
         "hint": "التكلفة يعني تمن البضاعة عليك، من غير الإيجار والمرتبات والكهربا."}


def offer_calc(price=150, cost=90, off=20, u=DISH):
    """What a discount does to the profit of one dish or piece (site.js recalculates)."""
    a, b = price - cost, price * (1 - off / 100) - cost
    n = -(-a * 10 // b)
    one, two, few, many = u["units"]
    words = "" if u is DISH else f' data-u1="{one}" data-u2="{two}" data-u3="{few}" data-u11="{many}" data-loss="{u["loss"]}"'
    count = one if n == 1 else two if n == 2 else f"{n:,.0f} " + (few if n < 11 else many)
    return (f'<div class="calc" id="offer" data-offer{words}><div class="calc-in">'
            + field(u["price"], price) + field(u["cost"], cost) + field("الخصم في المية", off, 4) + "</div>"
            f'<p class="calc-h">بالجنيه. {u["hint"]}</p>'
            + results([(f"مكسبك {u['in']} من غير عرض", f"{a:,.0f}ج"), (f"مكسبك {u['in']} بعد الخصم", f"{b:,.0f}ج"),
                       (f"بدل كل {u['ten']}، لازم تبيع كام عشان تكسب نفس الفلوس؟", count)]) + "</div>")


def cod_calc(price=450, cost=200, ship=0, back=2, back_cost=60, ad=80):
    """Profit of cash-on-delivery orders after returns and ads, per 10 orders shipped (site.js recalculates)."""
    got = 10 - back
    before = got * (price - cost - ship) - back * back_cost
    net = before - 10 * ad
    return ('<div class="calc" id="profit-calc" data-cod><div class="calc-in">'
            + field("سعر البيع", price) + field("تكلفة القطعة بالتغليف", cost) + field("شحن بتدفعه إنت", ship)
            + field("كام أوردر بيرجع من كل 10؟", back, 4) + field("المرتجع بيكلفك كام؟", back_cost) + field("تكلفة الإعلان للأوردر", ad)
            + "</div>"
            '<p class="calc-h">الأرقام بالجنيه ومكتوبة للتوضيح، غيّرها بأرقامك. لو الزبون هو اللي بيدفع الشحن، سيب خانة الشحن صفر.</p>'
            + results([("صافي مكسبك من كل 10 أوردرات طلعت", f"{net:,.0f}ج"), ("يعني في كل أوردر اتسلّم", f"{net / got:,.0f}ج"),
                       ("أقصى تكلفة إعلان للأوردر قبل ما تخسر", f"{before // 10:,.0f}ج")]) + "</div>")


SIZES = [("1080x1350", "بوست بالطول 1080 × 1350"), ("1080x1080", "بوست مربع 1080 × 1080"),
         ("1080x1920", "ستوري أو ريلز 1080 × 1920"), ("851x315", "غلاف صفحة فيسبوك 851 × 315"),
         ("1280x720", "صورة مصغرة ليوتيوب 1280 × 720"), ("1920x1080", "فيديو أو شاشة عرض 1920 × 1080")]


def resizer():
    """Fits a picture to a size on the visitor's device. Hidden until site.js runs."""
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in SIZES)
    return ('<div class="calc" id="tool" data-resize hidden><label for="rz-file">اختار الصورة من جهازك</label>'
            '<input id="rz-file" type="file" accept="image/*">'
            f'<div class="rz-two calc-x"><label>المقاس<select>{opts}</select></label>'
            '<label>الطريقة<select><option value="fit">الصورة كاملة من غير قص</option><option value="fill">تملا المقاس والأطراف بتتقص</option></select></label></div>'
            '<p class="rz-msg" role="status"></p>'
            '<div class="rz-out" data-out hidden><a class="btn btn-line" href="#tool" download>نزّل الصورة</a></div>'
            '<p class="calc-h">الصورة بتتظبط على جهازك نفسه ومش بتترفع على أي موقع. لو التنزيل ما اشتغلش، دوس ضغطة طويلة على الصورة واحفظها.</p></div>')


def safe_area():
    """Story/Reels safe area from Meta's ads guide: 14% top, 35% bottom, 6% each side."""
    w, h = 170, 302
    top, bottom, side = h * .14, h * .35, w * .06
    return (f'<figure class="safe"><svg viewBox="0 0 {w} {h}" role="img" aria-label="رسم المساحة الآمنة في الستوري والريلز: 14% من فوق و35% من تحت و6% من كل جنب من غير كلام">'
            f'<rect width="{w}" height="{h}" rx="14" fill="#DCE3FF"/>'
            f'<rect x="{side:.1f}" y="{top:.1f}" width="{w - 2 * side:.1f}" height="{h - top - bottom:.1f}" rx="6" fill="#fff" stroke="#2340E0" stroke-width="2" stroke-dasharray="6 5"/>'
            f'<g fill="#0E1B4D" font-size="14" font-weight="700" text-anchor="middle"><text x="{w / 2}" y="{top / 2 + 5:.0f}">14% فاضي</text>'
            f'<text x="{w / 2}" y="{top + (h - top - bottom) / 2 - 4:.0f}">الكلام</text><text x="{w / 2}" y="{top + (h - top - bottom) / 2 + 18:.0f}">واللوجو هنا</text>'
            f'<text x="{w / 2}" y="{h - bottom / 2 + 5:.0f}">35% فاضي</text></g></svg>'
            '<figcaption>في تصميم 1080 × 1920: سيب حوالي 270 بكسل من فوق، و670 من تحت، و65 من كل جنب. دي الأماكن اللي بيبان فيها اسم الصفحة والأزرار.</figcaption></figure>')


PAGES = []

PAGES.append({
    "slug": "prices", "crumb": "الأسعار",
    "title": "سعر الإعلان الممول في مصر 2026: بكام على فيسبوك وتيك توك؟",
    "desc": "الإعلان الممول بكام في مصر؟ إنت اللي بتحدد الميزانية، وميتا بتنصح تبدأ بـ 5 دولار على الأقل لأكتر من 6 أيام. ولو عايز شركة تديره: من 5,000ج في الأسبوع.",
    "h1": "أسعار الإعلانات الممولة في مصر 2026: الإعلان الممول بكام؟",
    "lead": "أكتر سؤال بيجيلنا: الإعلان الممول بكام؟ هنا الحساب كله على المكشوف: كل باقة بمبلغ ثابت في الأسبوع، شامل الإعلان والإدارة والتصميم البسيط.",
    "service": "إدارة الإعلانات الممولة",
    "body": f"""
<div class="callout"><p><b>الإجابة المختصرة:</b> مفيش سعر ثابت للإعلان الممول. فيسبوك وإنستجرام وتيك توك وجوجل بيحاسبوك على قد الميزانية اللي إنت بتحددها، فتقدر تعمل إعلان بنفسك بمبلغ صغير، وميتا نفسها بتنصح تبدأ بـ 5 دولار على الأقل ولمدة أكتر من 6 أيام ({src("pricing")}). ولو عايز شركة تعمله وتديره، باقاتنا 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع، شاملة الإعلان والإدارة والتصميم البسيط.</p></div>
<h2>الباقات بالأرقام</h2>
{price_table()}
<p>التصميم البسيط للإعلان داخل كل الباقات. محتار تبدأ بأنهي واحدة؟ <a href="/packages/">الفرق بين الباقات، واحسب كام أوردر يغطي كل باقة</a></p>
<h2>إزاي بنحسب النسبة؟</h2>
<p>أتعابنا 20% من المبلغ اللي بيتصرف على الإعلان نفسه، ومحسوبة جوه الباقة مش فوقها. يعني في باقة الـ 5,000 جنيه: 4,167 جنيه بتتصرف على الإعلان، و20% منهم (833 جنيه) أتعابنا، والمجموع 5,000 جنيه بالظبط.</p>
<p>نفس الحساب في كل الباقات، ولو عايز ميزانية أكبر من 20,000 جنيه في الأسبوع النسبة بتفضل 20% برضه.</p>
<h2>طيب سعر الإعلان نفسه بيتحدد إزاي؟</h2>
<p>المنصات زي فيسبوك وتيك توك وجوجل ما بتبيعش الإعلان بسعر ثابت. إنت بتحدد ميزانية، والمنصة بتعرض إعلانك على الناس وتحاسبك على قد ما صرفت. عشان كده نفس المبلغ ممكن يجيب نتايج مختلفة من نشاط للتاني. أهم الحاجات اللي بتفرق:</p>
<ul>
<li><b>المنتج والعرض:</b> سعر واضح وعرض قوي بيجيبوا نتيجة أحسن من نفس الإعلان من غير عرض.</li>
<li><b>التصميم أو الفيديو:</b> أول تلات ثواني في الفيديو وأول سطر في الإعلان بيفرقوا جدًا في التكلفة.</li>
<li><b>الهدف:</b> إعلان الرسايل غير إعلان المبيعات غير إعلان المشاهدات، وكل واحد بيتحاسب على نتيجة مختلفة.</li>
<li><b>الجمهور والمكان:</b> إعلان لمحافظة واحدة غير إعلان لمصر كلها.</li>
<li><b>الموسم:</b> في المواسم زي رمضان والعيد والجمعة البيضاء المنافسة بتزيد، والإعلان بيغلى.</li>
</ul>
<h2>تكلفة الإعلان الممول على كل منصة</h2>
<ul>
<li><b>سعر الإعلان الممول على فيسبوك وإنستجرام:</b> المنصتين من مدير إعلانات واحد، فنفس الميزانية ممكن تتوزع على الاتنين. التكلفة بتتحسب على النتيجة اللي اخترتها: رسالة، أوردر، أو مشاهدة.</li>
<li><b>سعر الإعلان الممول على تيك توك:</b> تيك توك بيحاسب على الصرف برضه، والفيديو اللي شكله طبيعي وبيشد من أول ثانية غالبًا بيقلل التكلفة.</li>
<li><b>تكلفة إعلانات جوجل:</b> في إعلانات البحث بتدفع على الضغطة، وسعر الضغطة بيفرق حسب الكلمة والمنافسة عليها.</li>
<li><b>تكلفة الإعلان على يوتيوب:</b> بتتحسب على المشاهدة أو الظهور حسب نوع الإعلان. <a href="/youtube-ads/">أنواع إعلانات يوتيوب وبتدفع على إيه</a></li>
</ul>
<p>وفي كل المنصات، باقاتنا بنفس الحساب: المبلغ شامل الإعلان والإدارة والتصميم البسيط، ونسبتنا 20% من الصرف.</p>
<h2>ليه الباقة بالأسبوع؟</h2>
<p>المنصة محتاجة وقت تجرب فيه إعلانك على ناس مختلفة وتتعلم مين بيتفاعل ومين بيشتري. وميتا نفسها بتنصح بميزانية تكفي سبع أيام على الأقل ({src("pricing")}). الأسبوع مدة كفاية تشوف فيها أرقام حقيقية، وفي نفس الوقت مش التزام طويل: بعد أول أسبوع بتقرر تكمل أو تكبّر الباقة أو تغيّر حاجة.</p>
<p>لو وزّعنا الصرف على السبع أيام بالتساوي، متوسط اللي بيتصرف على الإعلان في اليوم حوالي 595 جنيه في باقة الـ 5,000، و1,190 في باقة الـ 10,000، و2,381 في باقة الـ 20,000.</p>
<h2>ليه مش إعلان بـ 500 جنيه؟</h2>
<p>ممكن تلاقي حد يعملك إعلان بمبلغ صغير جدًا. المشكلة إن الميزانية الصغيرة أوي غالبًا بتخلص قبل ما المنصة تلحق تتعلم، فبتبقى دفعت فلوس وما عرفتش الإعلان كان ناجح ولا لأ. باقاتنا معمولة عشان الإعلان ياخد فرصته، وتشوف أرقام تقدر تحكم بيها.</p>
<div class="callout"><p><b>محدش يقدر يضمنلك عدد رسايل أو مبيعات ثابت</b>، لأن النتيجة بتفرق حسب المنتج والسعر والمنافسة. اللي بنعمله إننا نصرف فلوس الإعلان صح، ونتابعه ونعدّل عليه، ونوريك الأرقام.</p></div>
""",
    "show_packages": True,
    "faqs": [
        {"q": "الأسعار دي شاملة التصميم؟", "a": "<p>أيوه، كل باقة فيها تصميم بسيط للإعلان (بوست أو ستوري). لو محتاج تصوير أو فيديو احترافي، بنعمله برضه وسعره حسب المطلوب.</p>"},
        {"q": "أقل سعر إعلان ممول عندكم كام؟", "a": "<p>أقل باقة 5,000 جنيه في الأسبوع، شاملة الإعلان والإدارة والتصميم البسيط. المنصات نفسها بتسمح تبدأ بمبلغ أصغر، بس الميزانية الصغيرة أوي غالبًا بتخلص قبل ما الإعلان ياخد فرصته.</p>"},
        {"q": "ينفع أعمل إعلان ممول بـ 200 جنيه؟", "a": "<p>المنصة نفسها ممكن تسمحلك، من زرار الترويج على البوست. بس 200 جنيه غالبًا بتخلص قبل ما تعرف الإعلان شغال ولا لأ، فاعتبرها تجربة مش حملة. ولو ميزانيتك في الحدود دي، اعمل الإعلان بنفسك وما تدفعش أتعاب لحد: <a href=\"/how-to-make-ad/\">الشرح خطوة بخطوة</a>.</p>"},
        {"q": "تكلفة إعلان ممول لمدة 3 أيام كام؟", "a": "<p>إنت اللي بتحدد المبلغ، ومفيش تسعيرة للـ 3 أيام. بس ميتا بتنصح تبدأ بـ 5 دولار على الأقل ولمدة أكتر من 6 أيام (" + src("pricing") + ")، لأن الإعلان بياخد وقت لحد ما يتعلم مين بيتفاعل. لو مستعجل، زوّد ميزانية اليوم ومتقللش الأيام.</p>"},
        {"q": "سعر الإعلان الممول على إنستجرام كام؟", "a": "<p>نفس حساب فيسبوك، لأن الاتنين بيتعلنوا من مدير إعلانات ميتا وبنفس الميزانية. وعندنا نفس الباقات، وتقدر تختار إنستجرام بس أو الاتنين مع بعض. <a href=\"/facebook-instagram-ads/\">إعلانات فيسبوك وإنستجرام</a></p>"},
        {"q": "سعر الإعلان الممول على تيك توك نفس فيسبوك؟", "a": "<p>الباقات عندنا واحدة على كل المنصات. اللي بيفرق هو النتيجة اللي بتجيبها الميزانية، ودي بتعتمد على المنتج والفيديو والجمهور.</p>"},
        {"q": "ترويج منشور على فيسبوك بيتكلف كام؟", "a": "<p>مفيش سعر ثابت للبوست. إنت بتحدد الميزانية والمدة، وفيسبوك بيعرض البوست على ناس أكتر لحد ما الميزانية تخلص. ولو عايزنا نعمله ونتابعه، بيدخل في نفس الباقات. <a href=\"/page-promotion/\">ترويج المنشورات والصفحات</a></p>"},
        {"q": "لو عندي كارت، هدفع إزاي؟", "a": "<p>تشحن فلوس الإعلان بكارتك على حسابك الإعلاني (4,167 جنيه في باقة الـ 5,000 مثلًا)، وتدفعلنا أتعابنا بس (833 جنيه).</p>"},
        {"q": "ينفع أوزّع الباقة على كذا منصة؟", "a": "<p>ينفع، بس في باقة الـ 5,000 بننصح بمنصة واحدة عشان الميزانية ما تتفرقش. مع الباقات الأكبر بنقسّم حسب نشاطك.</p>"},
    ],
    "related": ["pkg", "pay", "howto"],
    "cta_t": "عايز تعرف الباقة المناسبة ليك؟",
    "cta_d": "ابعتلنا نشاطك وميزانيتك ونقولك تبدأ بأنهي باقة ومنصة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 شفت أسعار الإعلانات الممولة وعايز أعرف الباقة المناسبة لنشاطي: ",
})

PAGES.append({
    "slug": "facebook-instagram-ads", "crumb": "فيسبوك وإنستجرام",
    "title": "شركة إعلانات ممولة على فيسبوك وإنستجرام | إدارة إعلانات ميتا",
    "desc": "شركة إعلانات ممولة على فيسبوك وإنستجرام: بنعمل إعلانك وندير الحملة عشان تجيبلك رسايل أو مبيعات أو مشاهدات. باقات من 5,000ج في الأسبوع شاملة التصميم.",
    "h1": "شركة إعلانات ممولة على فيسبوك وإنستجرام",
    "lead": "بنعمل إعلانك وندير الحملة من مدير إعلانات ميتا، فتظهر لزباينك على فيسبوك وإنستجرام والماسنجر بالهدف اللي يناسبك: رسايل، مبيعات، أو مشاهدات.",
    "service": "إعلانات فيسبوك وإنستجرام الممولة",
    "body": f"""
<h2>إعلان واحد بيظهر في كذا مكان</h2>
<p>فيسبوك وإنستجرام تبع شركة واحدة (ميتا)، وإعلاناتهم بتتعمل من مكان واحد. يعني الإعلان ممكن يظهر في الفيد، والريلز، والستوري، والماسنجر. إحنا بنختار الأماكن اللي تناسب تصميمك وجمهورك، أو نسيب المنصة توزّع لوحدها لما يكون ده أحسن.</p>
<h2>الأهداف اللي بنشتغل عليها</h2>
<ul>
<li><b>رسايل:</b> الناس تبعتلك على الواتساب أو الماسنجر أو الدايركت. <a href="/messages-ads/">تفاصيل إعلان الرسايل</a></li>
<li><b>مبيعات للموقع:</b> زيارات لمتجرك مع البيكسل عشان الإعلان يتعلم مين بيشتري. <a href="/website-sales-ads/">تفاصيل إعلان المبيعات</a></li>
<li><b>مشاهدات:</b> فيديو أو ريل يوصل لناس أكتر بكتير. <a href="/video-promotion/">تفاصيل ترويج الفيديو</a></li>
</ul>
{proof_fig("perfume")}
<h2>زرار الترويج ولا مدير الإعلانات؟</h2>
<p>زرار الترويج (Boost) اللي على البوست سهل، بس اختياراته قليلة. من مدير الإعلانات بنقدر نختار الهدف بالظبط، ونجرب أكتر من تصميم وأكتر من جمهور، ونعرف أنهي واحد بيجيب نتيجة أرخص ونقفل الباقي. عايز تجرب بنفسك الأول؟ <a href="/how-to-make-ad/">طريقة عمل إعلان ممول خطوة بخطوة</a></p>
<h2>محتاج إيه عشان نبدأ؟</h2>
<ul>
<li>صفحة فيسبوك لنشاطك، وحساب إنستجرام لو عندك (مش شرط).</li>
<li>تضيفنا على الصفحة كشريك أو معلن من إعدادات ميتا بيزنس. مش محتاجين الباسورد.</li>
<li>صور أو فيديو للمنتج أو الخدمة، والسعر والعرض لو فيه.</li>
</ul>
<p>والتصميم البسيط للإعلان علينا.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "الإعلان ممكن يترفض؟", "a": "<p>أيوه، ميتا بتراجع كل إعلان، وفيه منتجات وصياغات ممنوعة. بنكتب ونصمم الإعلان بشكل يمشي مع سياسات ميتا عشان نقلل فرص الرفض، ولو اترفض بنعدّل ونقدّم تاني. ولو الحساب نفسه هو اللي وقف: <a href=\"/ad-account-restricted/\">حل مشكلة الحساب الإعلاني المقيد</a></p>"},
        {"q": "هتحتاجوا باسورد الصفحة؟", "a": "<p>لأ. بتضيفنا كشريك أو معلن على الصفحة من إعدادات ميتا بيزنس، وتقدر تشيلنا في أي وقت.</p>"},
        {"q": "أقدر أستهدف محافظة أو منطقة معينة؟", "a": "<p>أيوه، ينفع نحدد محافظة أو مدينة أو مسافة حوالين محلك، وكمان السن والاهتمامات.</p>"},
        {"q": "ينفع الإعلان يبقى على إنستجرام بس؟", "a": "<p>ينفع نخليه على إنستجرام بس، أو فيسبوك بس، أو الاتنين مع بعض. بنختار حسب مكان زباينك.</p>"},
    ],
    "related": ["pkg", "howto", "promo"],
    "cta_t": "نبدأ إعلانك على فيسبوك وإنستجرام؟",
    "cta_d": "ابعتلنا لينك صفحتك وقولنا عايز رسايل ولا مبيعات ولا مشاهدات.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلان ممول على فيسبوك وإنستجرام. نشاطي: ",
})

PAGES.append({
    "slug": "tiktok-ads", "goal": "الفيديو ينتشر", "crumb": "تيك توك",
    "title": "إعلان ممول تيك توك مرتبط بالواتساب | شركة إعلانات تيك توك",
    "desc": "عمل إعلان ممول على تيك توك لنشاطك: ترويج فيديو من حسابك، أو إعلان بزرار يفتح الواتساب أو موقعك. باقات من 5,000ج في الأسبوع، وتقدر تدفع فودافون كاش.",
    "h1": "عمل إعلان ممول على تيك توك مرتبط بالواتساب",
    "lead": "تيك توك مكان كويس جدًا للمنتجات اللي بتبان حلوة في الفيديو. بنعمل إعلانك من مدير إعلانات تيك توك، وزرار الإعلان ممكن يفتح الواتساب بتاعك أو يودّي على موقعك.",
    "service": "إعلانات تيك توك الممولة",
    "body": f"""
<h2>تيك توك مناسب لمين؟</h2>
<p>لو منتجك أو خدمتك بتتشرح أحسن بفيديو قصير، تيك توك غالبًا هيفرق معاك: لبس، مكياج وعناية، أكل ومطاعم، إكسسوارات وأجهزة، وأي حاجة الناس بتحب تشوفها قبل ما تشتريها.</p>
<h2>إعلان تيك توك المرتبط بالواتساب بيشتغل إزاي؟</h2>
<p>مش لازم يكون عندك موقع. ممكن نخلي زرار الإعلان يفتح الواتساب بتاعك على طول، فاللي شاف الفيديو وعجبه يكلمك ويسأل ويطلب. ولو عندك متجر إلكتروني، الزرار يودّي على صفحة المنتج.</p>
<h2 id="whatsapp">إزاي تربط إعلان تيك توك بالواتساب بنفسك؟</h2>
<p>الخطوات من مدير إعلانات تيك توك ({src("tt_wa_ads", "الشرح من تيك توك")}):</p>
<ol>
<li>دوس «إنشاء»، واختار هدف «إنشاء بيانات العملاء المحتملين» (Lead generation).</li>
<li>في مكان التحسين اختار «تطبيقات المراسلة الفورية»، وبعدها WhatsApp.</li>
<li>خلي التحسين على «النقرات» لو رقمك واتساب عادي أو بيزنس. «المحادثات» محتاجة رقم على WhatsApp Business API ومنصة ربط.</li>
<li>اكتب الرقم بكود مصر، وجرّب اللينك من موبايلك قبل ما تكمّل.</li>
<li>حدد المحافظات والميزانية، والساعات اللي فيها حد بيرد.</li>
<li>ضيف الفيديو، واكتب طلب واضح زي «ابعتلنا المقاس على الواتساب»، وانشر.</li>
</ol>
<p>اللي يدوس على الإعلان بيفتحله شات معاك وفيه رسالة جاهزة إنه شافك على تيك توك، فتعرف هو جاي منين. والطريقة الأسرع من الموبايل هي <a href="/tiktok-promote/">زرار «ترويج»</a>.</p>
<h2>ترويج فيديو من حسابك (Spark Ads)</h2>
<p>لو عندك فيديو نزل على حسابك وعامل تفاعل، ممكن نروّجه هو نفسه بدل ما نعمل إعلان جديد. اللايكات والكومنتات والمتابعين بيفضلوا على الفيديو الأصلي وحسابك. كل اللي محتاجينه كود تفويض للفيديو بتطلعه من التطبيق. <a href="/tiktok-promote/">إزاي تطلّع الكود خطوة بخطوة</a></p>
<h2>زرار «ترويج» ولا مدير الإعلانات؟</h2>
<p>زرار «ترويج» (Promote) اللي جوه التطبيق سهل، وبتدفع فيه بكارت أو كوينز، لكن اختياراته محدودة. من مدير إعلانات تيك توك بنقدر نختار الهدف، ومنها المبيعات على موقعك، ونجرب أكتر من فيديو وجمهور ونتابع الأرقام بالتفصيل. <a href="/tiktok-promote/">المقارنة بين الطريقتين</a></p>
<h2 id="account">إنشاء حساب إعلاني على تيك توك</h2>
<p>لو هتشتغل بنفسك، دي الخطوات بالترتيب ({src("tt_account", "المصدر: تيك توك")}):</p>
<ol>
<li>سجّل بإيميل أو رقم موبايل على موقع إعلانات تيك توك، وأكّد الكود اللي هيوصلك.</li>
<li>اختار البلد مصر والعملة جنيه مصري، واكتب اسم النشاط زي ما هو في أوراقك، لأن الاسم المختلف ممكن يوقف الموافقة على الحساب.</li>
<li>كمّل بيانات الفوترة وضيف طريقة دفع.</li>
<li>استنى مراجعة الحساب. أغلب الحسابات بتخلص في 24 ساعة، والإعلانات مش بتظهر قبلها.</li>
</ol>
<h2 id="pay">طرق دفع إعلانات تيك توك في مصر</h2>
<p>تيك توك كاتب لمصر الطرق دي ({src("tt_pay_eg", "المصدر: تيك توك")}):</p>
<ul>
<li><b>حساب بالجنيه ودفع مسبق (يدوي):</b> الكروت البنكية أو فوري.</li>
<li><b>حساب بالجنيه ودفع تلقائي:</b> الكروت البنكية بس.</li>
<li><b>حساب بالدولار:</b> الكروت البنكية أو باي بال.</li>
</ul>
<p>فودافون كاش مش مكتوب في القايمة. ولو الكارت بتاعك مش بيقبل ومش عايز تدخل في فوري، تدفعلنا الباقة بفودافون كاش أو إنستاباي وإحنا نشحن الإعلان. <a href="/pay-without-visa/">تفاصيل الدفع</a></p>
<h2 id="budget">أقل ميزانية لإعلان تيك توك</h2>
<p>في مدير إعلانات تيك توك، الميزانية اليومية للمجموعة الإعلانية لازم تعدّي 20 دولار، ولو حطيت ميزانية للحملة نفسها لازم تعدّي 50 دولار ({src("tt_budget", "المصدر: تيك توك")}). يعني إعلان شغال أسبوع كامل محتاج صرف أكتر من 140 دولار. عشان كده لو عايز إعلان تيك توك يكمّل الأسبوع، بننصح بباقة 10,000 جنيه (8,333 جنيه منها بتتصرف على الإعلان). أما باقة 5,000 فنصيب الإعلان فيها 4,167 جنيه، ودول أقل من الحد ده لسبع أيام.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "لازم يكون عندي حساب بيزنس على تيك توك؟", "a": "<p>مش شرط لو هنعمل إعلان بفيديو جديد. لو عايز نروّج فيديو من حسابك، بنطلب منك كود التفويض بتاع الفيديو من إعدادات الفيديو في التطبيق.</p>"},
        {"q": "إزاي أدفع إعلان ممول تيك توك؟", "a": "<p>يا إما بكارتك على حسابك الإعلاني وتدفعلنا أتعابنا بس، يا إما تحوّلنا الباقة بفودافون كاش أو إنستاباي أو تحويل بنكي وإحنا نشحن الإعلان. وتيك توك نفسه بيقبل فوري للحساب اللي بالجنيه في الدفع المسبق. <a href=\"#pay\">طرق دفع إعلانات تيك توك في مصر</a></p>"},
        {"q": "باقة 5,000 تكفي إعلان تيك توك أسبوع؟", "a": "<p>لأ. تيك توك بيطلب ميزانية يومية للمجموعة الإعلانية أكتر من 20 دولار، و4,167 جنيه (نصيب الإعلان في الباقة) أقل من الحد ده لسبع أيام. للأسبوع الكامل على تيك توك بننصح بـ 10,000، وباقة 5,000 تكفي أسبوع على فيسبوك وإنستجرام.</p>"},
        {"q": "الإعلان بيجيب متابعين؟", "a": "<p>ممكن، بس هدفنا الأساسي بيبقى اللي إنت عايزه: رسايل أو مبيعات أو مشاهدات. المتابعين بيزيدوا مع الوقت لما الفيديوهات توصل لناس أكتر.</p>"},
        {"q": "ينفع أعمل إعلان تيك توك وفيسبوك مع بعض؟", "a": "<p>ينفع، ومع الباقات الأكبر غالبًا بننصح بكده. في باقة الـ 5,000 الأحسن نبدأ بمنصة واحدة.</p>"},
        {"q": "الفيديو لازم يكون متصوّر بشكل احترافي؟", "a": "<p>لأ. على تيك توك الفيديو البسيط اللي شكله طبيعي بيشتغل كويس جدًا، المهم يبيّن المنتج بوضوح في أول ثواني.</p>"},
    ],
    "related": ["ttp", "pkg", "pay"],
    "cta_t": "نعمل إعلان تيك توك لنشاطك؟",
    "cta_d": "ابعتلنا لينك حسابك أو الفيديو اللي عايز تروّجه.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلان ممول على تيك توك. نشاطي: ",
})

PAGES.append({
    "slug": "google-ads", "crumb": "إعلانات جوجل",
    "title": "شركة إعلانات جوجل في مصر | إعلانات البحث وخرايط جوجل",
    "desc": "شركة إعلانات جوجل في مصر: إعلانك يظهر لما حد يدوّر على خدمتك في بحث جوجل أو الخرايط. باقات أسبوعية من 5,000ج شاملة الإعلان والإدارة والتصميم البسيط.",
    "h1": "شركة إعلانات جوجل في مصر: اظهر لما حد يدوّر على خدمتك",
    "lead": "الفرق الكبير في جوجل إن الناس هي اللي بتدوّر. لو حد كتب اسم خدمتك أو منتجك، إعلانك يظهرله في أول النتايج، وإنت بتدفع لما يدوس عليه.",
    "service": "إعلانات جوجل",
    "body": """
<h2>إعلانات البحث</h2>
<p>إعلان نصي بيظهر فوق نتايج جوجل للكلمات اللي الناس بتدوّر بيها على خدمتك. بنختار الكلمات اللي وراها نية شراء (زي "سعر" و"قريب مني" و"احجز")، ونستبعد الكلمات اللي بتجيب زيارات من غير فايدة.</p>
<h2>إعلانات خرايط جوجل</h2>
<p>لو عندك محل أو عيادة أو ورشة ومكانك متسجل على خرايط جوجل، بنربطه بحملة البحث. فاللي بيدوّر قريب منك ممكن يشوف عنوانك مع الإعلان، ويدوس على الاتجاهات أو الاتصال. ولو مكانك لسه مش متسجل، سجّله الأول من «الملف التجاري على جوجل»، وده ببلاش.</p>
<h2>باقات إعلانات جوجل وتكلفتها</h2>
<p>في إعلانات البحث بتدفع على الضغطة، وسعر الضغطة بيفرق من كلمة لكلمة حسب المنافسة والمنطقة. وباقاتنا لجوجل هي نفس باقات باقي المنصات: 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع، شاملة صرف الإعلان وأتعابنا (20% من الصرف). <a href="/packages/">الفرق بين الباقات</a></p>
<h2>جوجل مناسب لمين؟</h2>
<p>أي نشاط الناس بتدوّر عليه لما بتحتاجه: صيانة، عيادات ومراكز، كورسات وتدريب، شحن وتوصيل، قطع غيار، عقارات، وخدمات للشركات. لو زباينك بيكتبوا اسم خدمتك في جوجل، يبقى لازم تكون موجود.</p>
<h2>محتاج ويب سايت؟</h2>
<p>إعلان البحث في جوجل محتاج صفحة يودّي عليها. لو عندك موقع، بنربطه ونتابع الطلبات اللي جاية منه. لو مش عندك، ممكن نعملك صفحة أو موقع بسيط (سعره لوحده). <a href="/websites-apps/">المواقع والأبليكيشنات</a></p>
<h2>وإعلانات يوتيوب؟</h2>
<p>يوتيوب تبع جوجل وإعلاناته بتتعمل من نفس الحساب، بس ليها أنواع وحساب مختلف. <a href="/youtube-ads/">إعلان ممول على اليوتيوب: الأنواع والسعر</a></p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "بدفع على إيه بالظبط في إعلانات جوجل؟", "a": "<p>في إعلانات البحث بتدفع لما حد يدوس على إعلانك ويدخل صفحتك، مش لما الإعلان يظهر بس. والمبلغ بيتخصم من ميزانية الباقة.</p>"},
        {"q": "ينفع أظهر في منطقة معينة بس؟", "a": "<p>أيوه، ينفع نحدد محافظة أو مدينة أو مسافة حوالين مكانك، ونحدد الأيام والساعات اللي الإعلان يشتغل فيها.</p>"},
        {"q": "إعلانات جوجل بتتكلف كام؟", "a": "<p>سعر الضغطة مش ثابت، بيفرق حسب الكلمة والمنافسة عليها والمنطقة. إنت بتحدد الميزانية، وباقاتنا من 5,000 جنيه في الأسبوع: 4,167 بتتصرف على الإعلان و833 أتعابنا. <a href=\"/prices/\">كل الأسعار</a></p>"},
        {"q": "فيه إعلانات جوجل مجانية؟", "a": "<p>الإعلانات نفسها بفلوس. اللي ببلاش حاجتين: تسجيل نشاطك على خرايط جوجل، وظهور موقعك في النتايج العادية لو صفحاته بترد على اللي الناس بتدوّر عليه. ودول بياخدوا وقت، فناس كتير بتبدأ بالإعلان وتشتغل عليهم جنبه.</p>"},
        {"q": "إعلاني هيظهر على طول في أول النتايج؟", "a": "<p>الظهور بيعتمد على المنافسة وجودة الإعلان والصفحة والميزانية. بنشتغل على إن إعلانك يظهر في الأماكن اللي تجيبلك زباين بسعر معقول.</p>"},
    ],
    "related": ["yt", "pkg", "dev"],
    "cta_t": "عايز تظهر في جوجل؟",
    "cta_d": "ابعتلنا نشاطك ولينك موقعك لو عندك.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلانات جوجل. نشاطي: ",
})

PAGES.append({
    "slug": "messages-ads", "goal": "رسايل على الواتساب", "crumb": "إعلان الرسايل",
    "title": "إعلان رسائل واتساب: إزاي تعمل إعلان ممول على الواتساب",
    "desc": "إعلان ممول على فيسبوك وإنستجرام زرّاره بيفتح شات واتساب أو ماسنجر معاك. خطواته من صفحتك أو مدير الإعلانات، وإمتى يناسبك، أو نعمله إحنا. من 5,000ج.",
    "h1": "إعلان رسائل واتساب وماسنجر",
    "lead": "إعلان الرسايل بيخلي الناس المهتمة بمنتجك تبعتلك على طول: تسأل عن السعر والمقاس والتوصيل، وتطلب. ومناسب جدًا للبيع بالدفع عند الاستلام.",
    "service": "إعلانات الرسايل على واتساب وماسنجر",
    "body": f"""
<h2>يعني إيه إعلان رسائل؟</h2>
<p>إعلان ممول على فيسبوك أو إنستجرام، بس الزرار بتاعه بيفتح شات معاك على طول: واتساب أو ماسنجر أو دايركت. ميتا بتدوّر بيه على الناس اللي غالبًا هتبعت رسالة، مش اللي بتعمل لايك وتمشي.</p>
<h2>إمتى إعلان الرسايل يبقى أنسب حاجة؟</h2>
<ul>
<li>لو زبونك محتاج يسأل قبل ما يشتري: مقاس، لون، سعر، توصيل.</li>
<li>لو بتبيع من غير ويب سايت، أو موقعك لسه مش جاهز.</li>
<li>لو خدمتك محتاجة حجز أو معاد، زي العيادات والصالونات والكورسات.</li>
<li>لو بتبيع بالدفع عند الاستلام وعايز تأكد الأوردر بالكلام.</li>
</ul>
<h2>واتساب ولا ماسنجر ولا دايركت؟</h2>
<p>اختار المكان اللي بترد فيه أسرع. الواتساب هو الأشهر في مصر، وعشان الإعلان يفتح الواتساب لازم رقمك يكون مربوط بصفحة الفيسبوك. لو مش مربوط، بنقولك تربطه إزاي.</p>
{proof_fig("messages")}
<h2 id="how">إزاي تعمل إعلان ممول على الواتساب بنفسك؟</h2>
<p>قبل أي حاجة، ميتا كاتبة إنك محتاج حساب أعمال على واتساب (تطبيق واتساب للأعمال أو واجهة API)، ويكون مربوط بصفحتك على فيسبوك. وبعدها قدامك طريقتين:</p>
<p><b>من صفحتك (الأسهل)</b> ({src("ctwa_page")}):</p>
<ol>
<li>ادخل على صفحتك ودوس «إعلان».</li>
<li>اختار إنشاء إعلان جديد، وفي الهدف اختار «تلقي المزيد من الرسائل».</li>
<li>في التطبيقات اختار واتساب ورقمك، واكتب رسالة الترحيب.</li>
<li>حدد الجمهور والمدة والميزانية، ودوس «نشر».</li>
</ol>
<p>الطريقة دي بتنفع مع المنشور اللي فيه صورة واحدة أو فيديو أو لينك.</p>
<p><b>من مدير الإعلانات (تحكم أكتر)</b> ({src("ctwa_am")}):</p>
<ol>
<li>دوس «+ إنشاء»، واختار هدف «التفاعل» أو «الزيارات».</li>
<li>في قسم التحويل اختار «وجهات الرسائل»، وبعدها صفحتك، وعلّم على واتساب. لو الاختيار رمادي، دوس «ربط الحساب» واكتب رقمك.</li>
<li>حدد الميزانية والمدة والجمهور.</li>
<li>في قالب الرسالة اكتب ترحيب أو أسئلة جاهزة يدوس عليها الزبون، وبعدها انشر.</li>
</ol>
<p>عايز الرسايل تيجي من غير ما تتعب في الإعدادات؟ إحنا بنعمل الإعلان ونتابعه ضمن <a href="/packages/">الباقات</a>.</p>
<h2>الكلام اللي يخلي الناس تبعت</h2>
<p>اكتب السعر والتوصيل في الإعلان (<a href="/price-on-private/">«السعر على الخاص» مخالفة</a> أصلًا)، واطلب حاجة واحدة واضحة: «ابعتلنا المقاس واللون» أحسن من «تواصل معنا». كل ما الرسالة الأولى تبقى سهلة، ناس أكتر هتبعتها. <a href="/ad-copy-examples/">نماذج إعلانات جاهزة لأنشطة مختلفة</a></p>
<h2>نص النتيجة عليك: الرد بسرعة</h2>
<p>إعلان الرسايل بيجيبلك ناس مهتمة، لكن البيع بيحصل في الشات. كل ما ترد أسرع وأوضح، كل ما الرسايل تتحول لأوردرات أكتر. حاجات بسيطة بتفرق:</p>
<ul>
<li>جهّز ردود سريعة فيها السعر والعرض ومصاريف الشحن.</li>
<li>رد في أول دقايق على قد ما تقدر، خصوصًا وقت الإعلان.</li>
<li>اسأل الزبون عن العنوان والمقاس على طول بدل ما تستناه يسأل.</li>
</ul>
<h2>هتعرف الرسالة كلفتك كام</h2>
<p>في التقرير بتشوف عدد المحادثات اللي بدأت من الإعلان وتكلفة المحادثة الواحدة، فتعرف بالظبط فلوسك راحت فين.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "الرسالة الواحدة هتكلفني كام؟", "a": "<p>مفيش رقم ثابت. تكلفة الرسالة بتفرق حسب المنتج والعرض والتصميم والجمهور والموسم. اللي بنعمله إننا نجرب أكتر من تصميم وجمهور ونركّز الميزانية على اللي بيجيب رسايل أرخص.</p>"},
        {"q": "لازم يكون عندي واتساب بيزنس؟", "a": "<p>ميتا كاتبة في خطوات إعلان الواتساب إنك تعمل حساب أعمال: تطبيق واتساب للأعمال أو واجهة API، وتربطه بصفحتك على فيسبوك. وكمان بيديك ردود سريعة ورسالة ترحيب.</p>"},
        {"q": "اختيار الواتساب رمادي ومش راضي يتعلّم، أعمل إيه؟", "a": "<p>ميتا بتقول تدوس «ربط الحساب»، وتختار كود الدولة وتكتب رقمك، وتكمّل. وخلي بالك إن الرقم اللي بيتربط بالإعلان هو الرقم المربوط بصفحتك.</p>"},
        {"q": "ينفع إعلان تيك توك يفتح الواتساب؟", "a": "<p>أيوه، ممكن نخلي زرار إعلان تيك توك يفتح الواتساب بتاعك. <a href=\"/tiktok-ads/\">تفاصيل إعلان تيك توك</a></p>"},
        {"q": "مين هيرد على الرسايل؟", "a": "<p>إنت أو فريقك، لأنك أدرى بمنتجك وأسعارك. شغلنا إننا نجيبلك الناس المهتمة بأقل تكلفة نقدر عليها.</p>"},
    ],
    "related": ["copy", "pkg", "tt"],
    "cta_t": "عايز رسايل أكتر على الواتساب؟",
    "cta_d": "ابعتلنا نشاطك وإحنا نقولك نبدأ منين.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلان رسايل على الواتساب. نشاطي: ",
})

PAGES.append({
    "slug": "website-sales-ads", "goal": "مبيعات على الموقع", "crumb": "إعلان المبيعات",
    "title": "زيادة مبيعات المتجر الإلكتروني بالإعلانات الممولة",
    "desc": "إعلان مبيعات على فيسبوك وإنستجرام وتيك توك وجوجل يجيب أوردرات لمتجرك الإلكتروني، مع ربط البيكسل وتتبع الأوردرات. باقات من 5,000ج في الأسبوع.",
    "h1": "إعلانات مبيعات تزوّد أوردرات متجرك الإلكتروني",
    "lead": "لو عندك متجر أونلاين، إعلان المبيعات بيخلي المنصة تدوّر على الناس اللي غالبًا هتكمل الأوردر، مش بس اللي هتدخل تتفرج.",
    "service": "إعلانات المبيعات للمتاجر الإلكترونية",
    "body": f"""
<h2>إعلان المبيعات بيشتغل إزاي؟</h2>
<p>بنحط البيكسل على موقعك (ومعاه Conversions API لما ينفع)، فكل ما حد يضيف للسلة أو يكمل أوردر، المنصة بتعرف. مع الوقت الإعلان بيتعلم شكل الناس اللي بتشتري، ويركّز عليهم.</p>
<h2>قبل ما نصرف أول جنيه</h2>
<ul>
<li>نتأكد إن البيكسل شغال وبيسجل الأوردرات صح.</li>
<li>نبص على صفحة المنتج والسلة: السعر واضح؟ الصفحة سريعة على الموبايل؟ الأوردر سهل؟</li>
<li>نتفق على المنتجات اللي نبدأ بيها والعرض.</li>
</ul>
<p>لو فيه حاجة في الموقع هتضيّع فلوس الإعلان، بنقولك عليها الأول.</p>
{proof_fig("laptops")}
<h2>متجرك على شوبيفاي ولا ويلت ولا موقع خاص؟</h2>
<p>بنشتغل مع متاجر شوبيفاي وويلت والمواقع الخاصة، وبنعمل متاجر كمان. لو لسه ما عندكش موقع: <a href="/websites-apps/">المواقع والمتاجر اللي بنعملها</a></p>
<h2>هتشوف الأرقام اللي تهمك</h2>
<p>عدد الأوردرات، وتكلفة الأوردر الواحد، وقيمة المبيعات اللي جت من الإعلان مقارنة باللي اتصرف عليه. دي الأرقام اللي بتقولك الإعلان بيكسّب ولا لأ.</p>
{proof_fig("perfume")}
""",
    "show_packages": True,
    "faqs": [
        {"q": "ينفع إعلان مبيعات على فيسبوك من غير موقع؟", "a": "<p>لو لسه ما عندكش موقع، ابدأ بإعلان الرسائل: الزباين تطلب على الواتساب وإنت تأكد الأوردر. ولما الطلبات تزيد، نعملك متجر ونشغّل عليه إعلان مبيعات بالبيكسل. <a href=\"/messages-ads/\">إعلان الرسائل</a></p>"},
        {"q": "الإعلان هيجيب مبيعات من أول يوم؟", "a": "<p>ممكن، بس الطبيعي إن أول أيام المنصة بتجرب وتتعلم. عشان كده الباقة بالأسبوع، وبنحكم على الإعلان بعد ما ياخد فرصته.</p>"},
        {"q": "محتاج أديكم صلاحية على الموقع؟", "a": "<p>محتاجين نضيف كود البيكسل أو نربط التطبيق بتاعه. على شوبيفاي وويلت ده بيتعمل من الإعدادات، ولو موقع خاص بنقولك تضيف إيه.</p>"},
        {"q": "ينفع أعمل مبيعات على تيك توك وجوجل كمان؟", "a": "<p>أيوه، تيك توك وجوجل ليهم بيكسل وإعلانات مبيعات برضه. بنختار المنصة حسب منتجك وجمهورك.</p>"},
    ],
    "related": ["pkg", "dev", "fb"],
    "cta_t": "نزوّد مبيعات متجرك؟",
    "cta_d": "ابعتلنا لينك المتجر ونقولك نبدأ بأنهي منتجات.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلانات مبيعات لمتجري. لينك المتجر: ",
})

PAGES.append({
    "slug": "video-promotion", "goal": "الفيديو ينتشر", "crumb": "ترويج فيديو وريلز",
    "title": "ترويج ريلز وفيديو فيسبوك وإنستجرام بمشاهدات حقيقية",
    "desc": "ترويج ريلز إنستجرام وفيديو فيسبوك بإعلانات رسمية من ميتا، على نفس البوست بتاعك، لناس حقيقية مهتمة بمجالك. وليه الريل أوقات ما بيتروّجش. باقات من 5,000ج.",
    "h1": "ترويج ريلز وفيديوهات فيسبوك وإنستجرام",
    "lead": "عندك فيديو للمحل أو المنتج وعايزه يوصل لناس أكتر؟ بنروّجه بإعلانات رسمية من جوه المنصة، فيظهر لناس حقيقية مهتمة بمجالك، واللايكات والكومنتات بتفضل على الفيديو بتاعك.",
    "service": "ترويج الفيديو والريلز بالإعلانات الممولة",
    "body": f"""
<p>الصفحة دي عن ريلز وفيديوهات فيسبوك وإنستجرام. بتدوّر على تيك توك؟ ليه صفحة لوحده: <a href="/tiktok-promote/">ترويج فيديو تيك توك بفودافون كاش</a>.</p>
<h2>ترويج ريلز إنستجرام وفيسبوك</h2>
<p>الريل اللي نزل على حسابك ممكن يتحول لإعلان زي ما هو. بنختار الريلز اللي الناس كمّلتها للآخر من غير إعلان، ونزوّد عليها الميزانية، لأن اللي شغال لوحده غالبًا بيشتغل أحسن لما يتموّل.</p>
<h2>ليه الريل مش بيتروّج؟</h2>
<p>أشهر سبب هو الأغنية. ميتا مش بتسمح بترويج الريلز اللي فيها ({src("noboost")}):</p>
<ul>
<li>موسيقى عليها حقوق نشر.</li>
<li>صور GIF أو ملصقات تفاعلية زي التصويت والأسئلة.</li>
<li>فلاتر الوش وتأثيرات الكاميرا.</li>
<li>ريمكس على ريل حد تاني، أو ريل منشور جوه جروب.</li>
</ul>
<p>الحل إنك تنزّل نسخة تانية من نفس الفيديو بصوتك أو بموسيقى مجانية الحقوق، ومن غير ملصقات وفلاتر، وتروّج النسخة دي.</p>
<h2>مشاهدات ولا انتشار؟</h2>
<ul>
<li><b>مشاهدات:</b> المنصة بتدوّر على الناس اللي غالبًا هتتفرج على الفيديو لآخره.</li>
<li><b>انتشار:</b> الفيديو يوصل لأكبر عدد من الناس في منطقتك أو جمهورك.</li>
</ul>
<p>والهدفين بيزوّدوا التفاعل على حسابك مع الوقت. لو عايز الناس تكلمك أو تشتري بعد الفيديو، يبقى الأنسب <a href="/messages-ads/">إعلان الرسايل</a> أو <a href="/website-sales-ads/">إعلان المبيعات</a>.</p>
{proof_fig("pages")}
<h2>زيادة مشاهدات الريلز قبل ما تدفع جنيه</h2>
<p>الترويج بيكبّر الفيديو الكويس، بس مش بيصلّح الضعيف. قبل ما تموّل، ظبّط دول:</p>
<ul>
<li>أول تلات ثواني فيها حاجة تشد: المنتج، أو نتيجة، أو سؤال. من غير مقدمة ولوجو.</li>
<li>كلام مكتوب على الفيديو للي بيتفرج من غير صوت.</li>
<li>فيديو طولي <a href="/ad-sizes/#story">1080 × 1920</a> والمنتج باين فيه بوضوح.</li>
<li>فكرة واحدة في كل ريل، ونزّل كذا ريل وشوف أنهي واحد بيمسك الناس، وده اللي يستاهل الفلوس.</li>
</ul>
<p>مش معاك فيديو؟ التصميم البسيط داخل الباقة، ولو محتاج تصوير أو مونتاج احترافي بنعمله بسعر لوحده.</p>
{work_fig("dd-growth.w.webp", "من شغلنا: DD Perfumes Store")}
<h2>الفيديو على تيك توك أو يوتيوب؟</h2>
<p>كل واحد ليه طريقته: <a href="/tiktok-promote/">ترويج فيديو تيك توك بفودافون كاش</a>، و<a href="/youtube-ads/">إعلان ممول على اليوتيوب</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "ترويج ريلز إنستجرام بيتكلف كام؟", "a": "<p>مفيش سعر ثابت للريل. إنت بتحدد ميزانية ومدة، والمنصة بتعرضه لحد ما الميزانية تخلص، وعدد المشاهدات بيفرق حسب الفيديو والجمهور. وعندنا الترويج بيدخل في نفس الباقات، من 5,000 جنيه في الأسبوع. <a href=\"/prices/\">تفاصيل الأسعار</a></p>"},
        {"q": "فيه ترويج ريلز مجاني؟", "a": "<p>الترويج الرسمي من المنصة بيبقى بفلوس. المجاني الحقيقي هو إن الفيديو نفسه يعجب الناس ويتشارك. أي موقع بيعرض مشاهدات مجانية مقابل باسورد حسابك ابعد عنه، لأنها غالبًا حسابات وهمية وممكن تضر حسابك.</p>"},
        {"q": "المشاهدات دي حقيقية؟", "a": "<p>أيوه. الترويج بيتعمل من إعلانات المنصة الرسمية، فاللي بيشوف الفيديو مستخدمين حقيقيين للمنصة، مش حسابات وهمية.</p>"},
        {"q": "ينفع أروّج فيديو على أكتر من منصة؟", "a": "<p>ينفع ننزّل نفس الفيديو على تيك توك والريلز ونروّجه على الاتنين. في باقة الـ 5,000 بننصح نبدأ بمنصة واحدة.</p>"},
        {"q": "الترويج هيزوّد المتابعين؟", "a": "<p>غالبًا أيوه، لأن ناس كتير بتتابع بعد ما يعجبها الفيديو. بس عدد المتابعين نفسه مش مضمون.</p>"},
    ],
    "related": ["ttp", "promo", "yt"],
    "cta_t": "عندك فيديو عايزه ينتشر؟",
    "cta_d": "ابعتلنا لينك الفيديو ونقولك أنسب منصة وطريقة لترويجه.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أروّج فيديو. لينك الفيديو: ",
})

PAGES.append({
    "slug": "pay-without-visa", "crumb": "الدفع من غير فيزا",
    "title": "طريقة دفع إعلانات الفيس بوك وتيك توك بفودافون كاش",
    "desc": "فيسبوك مش بيقبل فودافون كاش مباشرة. الطرق اللي بيقبلها هو وتيك توك في مصر زي فوري والكارت، وليه كارت فودافون كاش بيقف، أو حوّل الباقة لينا ونشغّل الإعلان.",
    "h1": "تمويل إعلان فيسبوك وتيك توك بفودافون كاش، من غير فيزا",
    "lead": "مش لازم يكون معاك كارت بيدفع بالدولار عشان تعمل إعلان ممول. تدفعلنا بالجنيه، وإحنا نشحن الإعلان ونشغّله ونتابعه.",
    "service": "تمويل وإدارة الإعلانات الممولة بالدفع المحلي",
    "body": f"""
<div class="callout"><p><b>الإجابة المختصرة:</b> فودافون كاش مش من طرق الدفع اللي ميتا كاتباها لإعلانات فيسبوك في مصر ({src("meta_pay_eg")})، يعني مفيش زرار تدفع بيه من المحفظة على طول. قدامك تلات طرق: تحوّل الباقة لينا بفودافون كاش وإحنا ندفع للمنصة ونشغّل الإعلان، أو <a href="#fawry">تدفع بنفسك عن طريق فوري</a> لو حسابك الإعلاني مصر وبالجنيه ومختار الدفع اليدوي من أول ما عملته، أو <a href="#vodafone-card">تطلّع كارت أونلاين من فودافون كاش</a>، وده صالح 24 ساعة ولعمليتين شراء بس، فالإعلان بيقف لما ييجي سحب بعدهم.</p></div>
<p>بتروّج فيديو تيك توك بنفسك من التطبيق وعايز تدفع من فودافون كاش؟ الخطوات في صفحة لوحدها: <a href="/tiktok-promote/">ترويج تيك توك بفودافون كاش</a>.</p>
<h2>طريقة دفع إعلانات الفيس بوك بفودافون كاش عن طريقنا</h2>
<ol>
<li>تختار الباقة: 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع.</li>
<li>تحوّل المبلغ بفودافون كاش أو إنستاباي أو تحويل بنكي.</li>
<li>إحنا نشحن الإعلان ونشغّله على المنصة اللي اتفقنا عليها.</li>
<li>تستلم تقرير بالصرف والنتايج.</li>
</ol>
<p>المبلغ شامل كل حاجة: في باقة الـ 5,000 جنيه، 4,167 جنيه بتتصرف على الإعلان و833 جنيه أتعابنا (20% من الصرف)، والتصميم البسيط داخل الباقة.</p>
<h2 id="methods">طرق دفع إعلانات فيسبوك وتيك توك في مصر</h2>
<p>لو عايز تدفع بنفسك على حسابك الإعلاني، دي من الطرق اللي كل منصة كاتبة إنها بتقبلها في مصر:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">المنصة</th><th scope="col">بتقبل إيه</th></tr></thead>
<tbody>
<tr><td><b>فيسبوك وإنستجرام</b></td><td>فيزا وماستركارد وأمريكان إكسبريس وباي بال. وبالدفع اليدوي (رصيد مسبق): فوري، أو كارت ميزة أو كارت ائتمان محلي، بشرط الحساب يبقى مصر وعملته جنيه، وتختار الدفع اليدوي من أول ما تعمل الحساب ({src("meta_pay_eg")})</td></tr>
<tr><td><b>تيك توك</b></td><td>الحساب بالجنيه: الكروت البنكية، وفوري كمان لو الدفع مسبق (يدوي). الحساب بالدولار: الكروت أو باي بال ({src("tt_pay_eg", "المصدر: تيك توك")})</td></tr>
<tr><td><b>فودافون كاش أو إنستاباي</b></td><td>مش مكتوبين كطريقة دفع مباشرة عند الاتنين، وعشان كده بتحوّل لينا وإحنا نشحن</td></tr>
</tbody></table></div>
<h2 id="fawry">طريقة دفع إعلانات الفيس بوك عن طريق فوري</h2>
<p>فوري من طرق الدفع اللي ميتا كاتباها لمصر، بس بالدفع اليدوي: بتحط رصيد في الحساب الإعلاني الأول، وميتا بتخصم منه تمن الإعلانات مرة في اليوم تقريبًا ({src("meta_funds_methods")}). والشروط:</p>
<ul>
<li>بلد الحساب الإعلاني مصر، وعملته جنيه مصري.</li>
<li>تكون اخترت طريقة دفع يدوية زي فوري من أول ما عملت الحساب. لو حسابك ماشي على كارت بيتسحب منه تلقائي، ميتا بتقول إن الدفع اليدوي بيتاح بس وقت إعداد الحساب أول مرة ({src("meta_pay_eg")}).</li>
</ul>
<p>وبعدها تشحن الرصيد كده ({src("meta_funds")}):</p>
<ol>
<li>افتح «إعدادات الدفع» في حسابك الإعلاني، من المتصفح أو تطبيق مدير الإعلانات.</li>
<li>في «الأموال المتوفرة» دوس «إضافة أموال»، واكتب المبلغ.</li>
<li>اختار فوري، وراجع المبلغ، وكمّل الدفع بالخطوات اللي هتظهرلك.</li>
</ol>
<p>الرصيد ممكن يظهر على طول أو بعد كام يوم حسب طريقة الدفع. ميتا مش بتاخد رسوم على إضافة الرصيد، بس مقدّم خدمة الدفع ممكن ياخد رسومه. وبلاش تشحن من تطبيق فيسبوك أو إنستجرام على الآيفون، لأن آبل بتاخد رسوم خدمة على المبلغ. ونفس الفكرة في مدير إعلانات تيك توك: فوري متاح للحساب اللي بالجنيه في الدفع المسبق ({src("tt_pay_eg", "المصدر: تيك توك")}).</p>
<p>فوري ده للدفع لميتا أو تيك توك على حسابك إنت. أما باقاتنا فبتتدفع بفودافون كاش أو إنستاباي أو تحويل بنكي.</p>
<h2 id="vodafone-card">فيزا فودافون كاش (الكارت الأونلاين): بتطلع إزاي وبتقف ليه؟</h2>
<p>ناس كتير بتطلع كارت أونلاين من فودافون كاش وتحطه في الحساب الإعلاني. الخطوات زي ما فودافون كاتباها، وبعدها إضافة الكارت في مدير الإعلانات:</p>
<ol>
<li>اطلب <span dir="ltr">*9*100#</span> أو افتح تطبيق أنا فودافون، وحدد مبلغ الكارت.</li>
<li>هتوصلك رسالة فيها رقم الكارت وتاريخ الانتهاء والـ CVV.</li>
<li>في مدير الإعلانات افتح «الفوترة وعمليات الدفع»، وبعدها «إعدادات الدفع»، وبعدها «إضافة طريقة دفع»، واكتب بيانات الكارت ({src("meta_addpay")}).</li>
</ol>
<p>وشروط الكارت عند فودافون ({src("vf_card", "المصدر: فودافون")}):</p>
<ul>
<li>للشراء من المواقع اللي جوه مصر.</li>
<li>صالح 24 ساعة بس.</li>
<li>لعمليتين شراء وخلاص.</li>
<li>ما ينفعش تدفع بيه أكتر من المبلغ اللي حددته للكارت.</li>
<li>إصداره بـ 10 جنيه كل مرة.</li>
</ul>
<p>والإعلان بيسحب كذا مرة طول ما هو شغال. يعني حتى لو الكارت عدّى أول يوم، السحب اللي بعده بيترفض والإعلان بيقف. حصلت معاك؟ <a href="/ad-account-restricted/#payment">تعمل إيه لو الدفعة اترفضت</a></p>
<h2>والفيزا بتترفض ليه؟</h2>
<p>كتير من الكروت في مصر عليها حدود للدفع بالعملة الأجنبية، أو مش متفعّل عليها الشراء أونلاين من مواقع برا. والنتيجة إن الإعلان يقف في نص الأسبوع، أو ما يبدأش أصلًا.</p>
<h2>أفضل فيزا للإعلانات الممولة: تختارها إزاي؟</h2>
<p>أي كارت فيزا أو ماستركارد متفعّل عليه الشراء أونلاين، وحدّه يكفي ميزانية الإعلان. قبل ما تبدأ اسأل البنك عن تلات حاجات:</p>
<ul>
<li>الشراء من مواقع برا مصر متفعّل؟</li>
<li>الحد في الشهر كام؟</li>
<li>فيه رسوم على العملة الأجنبية؟</li>
</ul>
<p>وبعدها ضيفه من «الفوترة وعمليات الدفع»، وبعدها «إعدادات الدفع»، وبعدها «إضافة طريقة دفع» ({src("meta_addpay")}). خلي الموبايل المربوط بالكارت جنبك عشان كود التأكيد، وخلي عملة الحساب الإعلاني جنيه مصري من الأول.</p>
<h2 id="topup">شحن رصيد إعلانات فيسبوك وتيك توك وجوجل</h2>
<p>الشحن عندنا داخل الباقة: بنشحن الإعلان اللي بنعمله ونتابعه، وبتستلم تقرير فيه المبلغ اللي اتصرف. وخلي بالك من أي حد بيبيعلك رصيد إعلانات بأقل من تمنه، لأن الكارت اللي وراه ممكن يبقى مش سليم، والحساب اللي بيتقفل في الآخر بيبقى حسابك إنت.</p>
<h2>ولو معاك كارت شغال؟</h2>
<p>تشحن فلوس الإعلان بكارتك على حسابك الإعلاني بنفسك، وتدفعلنا أتعابنا بس. الاختيار ليك.</p>
<div class="callout"><p>تحويل الباقة لينا بينفع لإعلانات فيسبوك وإنستجرام وتيك توك وجوجل، ولتمويل صفحتك أو ترويج فيديو على تيك توك. التفاصيل: <a href="/page-promotion/">تمويل صفحة فيسبوك وإنستجرام</a>، و<a href="/tiktok-promote/">ترويج تيك توك بفودافون كاش</a>.</p></div>
""",
    "show_packages": True,
    "faqs": [
        {"q": "ينفع أعمل إعلان ممول عن طريق فودافون كاش؟", "a": "<p>أيوه. تختار الباقة وتحوّل المبلغ بفودافون كاش، وإحنا نشحن الإعلان ونشغّله على فيسبوك أو إنستجرام أو تيك توك أو جوجل.</p>"},
        {"q": "أدفع بأنهي طريقة بالظبط؟", "a": "<p>فودافون كاش، أو إنستاباي، أو تحويل بنكي. وبنبعتلك بيانات التحويل على الواتساب.</p>"},
        {"q": "إزاي أتأكد إن الفلوس اتصرفت على الإعلان؟", "a": "<p>بتستلم تقرير فيه المبلغ اللي اتصرف والنتايج اللي جت منه.</p>"},
        {"q": "ينفع أدفع إعلان فيسبوك بإنستاباي؟", "a": "<p>فيسبوك نفسه ما عندوش زرار إنستاباي. اللي بيحصل إنك تحوّل الباقة لينا بإنستاباي، وإحنا ندفع للمنصة ونشغّل الإعلان.</p>"},
        {"q": "كارت ميزة بينفع لإعلانات فيسبوك؟", "a": "<p>ميتا كاتبة إنه من طرق الدفع اليدوي في مصر، بشرط بلد الحساب الإعلاني مصر وعملته جنيه، وإنك تختار الدفع اليدوي وإنت بتعمل الحساب لأول مرة. لو حسابك قديم وعليه كارت تلقائي، ممكن الاختيار ما يظهرش.</p>"},
        {"q": "ينفع أدفع إعلانات فيسبوك بفيزا فودافون كاش؟", "a": "<p>تقدر تضيفها زي أي كارت، بس فودافون كاتبة إنها للشراء من المواقع اللي جوه مصر، وصالحة 24 ساعة ولعمليتين شراء بس، وما تدفعش أكتر من المبلغ اللي حددته. والإعلان بيسحب أكتر من مرة، فبيقف بعد ما الكارت يخلص. لو عايز الإعلان يكمّل الأسبوع، حوّل الباقة لينا بفودافون كاش وإحنا ندفع للمنصة.</p>"},
        {"q": "إزاي أدفع إعلانات فيسبوك من مصر؟", "a": "<p>من الطرق اللي ميتا كاتبة إنها بتقبلها في مصر: فيزا وماستركارد وأمريكان إكسبريس وباي بال، وبالدفع اليدوي فوري أو كارت ميزة أو كارت ائتمان محلي، لو الحساب مصر وعملته جنيه. ولو مفيش معاك كارت شغال، تحوّل الباقة لينا وإحنا ندفع ونشغّل الإعلان.</p>"},
        {"q": "ينفع أدفع إعلانات فيسبوك عن طريق فوري؟", "a": "<p>أيوه، فوري من طرق الدفع اليدوي اللي ميتا كاتباها لمصر: بتشحن رصيد في الحساب الإعلاني الأول، بشرط الحساب يبقى مصر وعملته جنيه، وتكون اخترت الدفع اليدوي من أول ما عملته. <a href=\"#fawry\">خطوات الدفع بفوري</a>. وخلي بالك إن باقاتنا نفسها مش بتتدفع بفوري: بتتدفع بفودافون كاش أو إنستاباي أو تحويل بنكي.</p>"},
        {"q": "فوري مش ظاهر في طرق الدفع عندي، ليه؟", "a": "<p>ميتا بتقول إن طرق الدفع اليدوي في مصر بتظهر لو بلد الحساب مصر وعملته جنيه، وبتتاح بس لو اخترتها وإنت بتعمل الحساب أول مرة. لو حسابك متظبط على كارت بيتسحب منه تلقائي أو عملته دولار، الاختيار مش هيظهر. ساعتها تقدر تدفع بالكارت، أو تحوّلنا الباقة ونشغّل الإعلان.</p>"},
        {"q": "الإعلان وقف بسبب الدفع، أعمل إيه؟", "a": "<p>غالبًا الكارت رفض السحب أو خلص رصيده. الخطوات من أول تسديد المبلغ المستحق لحد رجوع الإعلان: <a href=\"/ad-account-restricted/#payment\">لو المشكلة في الدفع</a></p>"},
        {"q": "ده بينفع لترويج فيديو تيك توك؟", "a": "<p>أيوه، ينفع نروّج فيديو من حسابك بالطريقة دي، من غير ما تحتاج تشحن كوينز. <a href=\"/tiktok-promote/\">ترويج تيك توك بفودافون كاش</a></p>"},
    ],
    "related": ["pkg", "ttp", "promo"],
    "cta_t": "جاهز تبدأ من غير فيزا؟",
    "cta_d": "ابعتلنا الباقة اللي تناسبك ونبعتلك بيانات التحويل.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلان وأدفع بفودافون كاش / إنستاباي. نشاطي: ",
})

PAGES.append({
    "slug": "websites-apps", "goal": "ويب سايت أو أبليكيشن", "crumb": "مواقع وأبليكيشنات",
    "title": "تصميم ويب سايت ومتجر إلكتروني وأبليكيشن | CTRL Solutions",
    "desc": "مواقع ومتاجر من 15,000ج شامل الدومين والاستضافة سنة، وأبليكيشنات أندرويد وآيفون من 20,000ج، ورفع تطبيقات من 3,000ج. شوف شغلنا واطلب على واتساب.",
    "h1": "ويب سايت ومتجر إلكتروني وأبليكيشن لنشاطك",
    "lead": "بجانب الإعلانات، بنعمل مواقع ومتاجر من 15,000ج شامل الدومين والاستضافة سنة، وأبليكيشنات أندرويد وآيفون من 20,000ج، ونرفع التطبيقات على المتاجر من 3,000ج.",
    "service": "تصميم المواقع والمتاجر الإلكترونية والأبليكيشنات",
    "wide": True,
    "body": f"""
<div class="prose">
<h2>بنعمل إيه؟</h2>
<ul>
<li><b>متجر إلكتروني:</b> منتجات وسلة وطلب بالدفع عند الاستلام أو أونلاين، ولوحة تحكم تضيف منها المنتجات وتتابع الأوردرات.</li>
<li><b>موقع تعريفي:</b> لشركتك أو عيادتك أو محلك، فيه خدماتك وأسعارك وطريقة الحجز أو التواصل.</li>
<li><b>أبليكيشن:</b> لمتجرك أو خدمتك على أندرويد وآيفون، ومرفوع على جوجل بلاي وآب ستور.</li>
<li><b>ربط بالإعلانات:</b> بيكسل ميتا وتيك توك وجوجل من أول يوم، عشان إعلاناتك تتعلم مين بيشتري.</li>
</ul>
<h2>كل خدمة بالتفصيل</h2>
</div>
<ul class="rel">
<li><a href="https://web.ctrlsolutions-eg.com/">تصميم مواقع ومتاجر<span>من 15,000ج شامل الدومين والاستضافة سنة</span></a></li>
<li><a href="https://apps.ctrlsolutions-eg.com/">برمجة تطبيقات أندرويد وآيفون<span>من 20,000ج ومرفوع على جوجل بلاي وآب ستور</span></a></li>
<li><a href="https://publish.ctrlsolutions-eg.com/">رفع تطبيق على جوجل بلاي وآب ستور<span>من 3,000ج على حساب CTRL Solutions</span></a></li>
</ul>
<div class="prose" style="margin-top:40px">
<h2>مواقع ومتاجر من شغلنا</h2>
</div>
{grid_work(SITES)}
<div class="prose" style="margin-top:40px">
<h2>أبليكيشنات منشورة باسم CTRL Solutions على جوجل بلاي</h2>
</div>
{grid_apps()}
<p style="margin-top:14px"><a href="https://play.google.com/store/apps/developer?id=CTRL+Solutions" rel="noopener">شوف الأبليكيشنات على جوجل بلاي</a></p>
<div class="prose" style="margin-top:40px">
<h2>عايز تعرف السعر؟</h2>
<p>المواقع والمتاجر بتبدأ من 15,000ج، والأبليكيشنات من 20,000ج، والسعر النهائي حسب اللي محتاجه. ابعتلنا على الواتساب: نشاطك إيه، عايز متجر ولا موقع تعريفي ولا أبليكيشن، وعدد المنتجات تقريبًا، وعندك لوجو وصور ولا لأ. ونرد عليك بعرض سعر.</p>
</div>
""",
    "show_packages": False,
    "faqs": [
        {"q": "الموقع هيبقى فيه لوحة تحكم؟", "a": "<p>أيوه، ممكن الموقع يبقى معاه لوحة تحكم تضيف منها المنتجات والأسعار وتتابع الطلبات.</p>"},
        {"q": "ينفع تعملولي إعلانات للموقع بعد ما يخلص؟", "a": "<p>أيوه، وده أحسن وقت نبدأ فيه، لأن البيكسل بيبقى متركّب صح من الأول. <a href=\"/website-sales-ads/\">إعلانات المبيعات</a></p>"},
        {"q": "سعر الموقع كام؟", "a": "<p>بيبدأ من 15,000ج شامل الدومين والاستضافة لمدة سنة، والسعر النهائي حسب نوع الموقع والمميزات وعدد المنتجات. <a href=\"https://web.ctrlsolutions-eg.com/prices/\">تفاصيل أسعار المواقع</a></p>"},
    ],
    "related": ["sales", "gg", "work"],
    "cta_t": "محتاج موقع أو أبليكيشن؟",
    "cta_d": "ابعتلنا التفاصيل ونرد عليك بعرض سعر.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز عرض سعر لويب سايت / أبليكيشن. نشاطي: ",
})

PAGES.append({
    "slug": "work", "crumb": "سابقة الأعمال",
    "title": "سابقة أعمال CTRL Solutions في الإعلانات الممولة والمواقع",
    "desc": "نتايج من حسابات إعلانية بنديرها، وبراندات اشتغلنا معاها، ومتاجر ومواقع وأبليكيشنات من تنفيذنا.",
    "h1": "سابقة أعمالنا",
    "lead": "نتايج من حسابات إعلانية بنديرها، وبراندات اشتغلنا معاها، ومواقع وأبليكيشنات من تنفيذنا.",
    "service": "الإعلانات الممولة وتصميم المواقع",
    "wide": True,
    "body": f"""
<div class="sec-head">
<h2>نتايج إعلانات</h2>
<p>صور من مدير الإعلانات. أسماء البراندات والحملات متخبية احترامًا لعملائنا.</p>
</div>
<div class="proofs">{"".join(proof_fig(k) for k in PROOF_ORDER)}</div>
<div class="sec-head" style="margin-top:56px"><h2>من شغلنا</h2><p>إطلاق متاجر، مواقع، حملات، وإنتاج فيديو.</p></div>
{grid_work(WORK)}
<div class="sec-head" style="margin-top:56px"><h2>براندات اشتغلنا معاها</h2></div>
{grid_logos()}
<div class="sec-head" style="margin-top:56px"><h2>أبليكيشنات منشورة باسم CTRL Solutions</h2></div>
{grid_apps()}
""",
    "show_packages": True,
    "faqs": [],
    "related": ["prices", "mb", "dev"],
    "cta_t": "عايز نشتغل على نشاطك؟",
    "cta_d": "ابعتلنا ونقولك نبدأ منين.",
    "wa_msg": "أهلاً CTRL Solutions 👋 شفت سابقة أعمالكم وعايز أعمل إعلان لنشاطي: ",
})

PAGES.append({
    "slug": "page-promotion", "crumb": "تمويل صفحة",
    "title": "تمويل صفحة فيسبوك وإنستجرام وتيك توك | ترويج صفحة ومنشور",
    "desc": "تمويل صفحة الفيسبوك أو الإنستجرام أو التيك توك وترويج المنشورات بإعلانات رسمية، وتدفع بفودافون كاش أو إنستاباي. باقات من 5,000ج في الأسبوع شاملة التصميم.",
    "h1": "تمويل صفحة فيسبوك وإنستجرام وتيك توك",
    "lead": "لما حد بيقول «عايز أمول الصفحة» أو «أروّج المنشور»، غالبًا قصده إن الصفحة توصل لناس أكتر، والبوستات تتشاف، والزباين تكلمه. ده بالظبط اللي بنعمله، بإعلانات رسمية من جوه المنصة.",
    "service": "تمويل وترويج صفحات فيسبوك وإنستجرام وتيك توك",
    "goal": "رسايل على الواتساب",
    "body": f"""
<h2>تمويل الصفحة يعني إيه بالظبط؟</h2>
<p>تمويل الصفحة هو إنك تدفع للمنصة عشان تعرض بوستاتك أو فيديوهاتك على ناس مش متابعينك. المهم قبل ما تدفع إنك تحدد عايز إيه من التمويل، لأن كل هدف ليه إعداد مختلف:</p>
<ul>
<li><b>ناس تكلمك:</b> إعلان رسايل على الواتساب أو الماسنجر أو الدايركت. <a href="/messages-ads/">إعلان الرسايل</a></li>
<li><b>البوست أو الفيديو يتشاف:</b> إعلان مشاهدات أو انتشار. <a href="/video-promotion/">ترويج الفيديو</a></li>
<li><b>زيارات وأوردرات لموقعك:</b> إعلان مبيعات مع البيكسل. <a href="/website-sales-ads/">إعلان المبيعات</a></li>
<li><b>متابعين للصفحة:</b> إعلان هدفه متابعين.</li>
</ul>
<h2>ترويج منشور ولا حملة كاملة؟</h2>
<p>زرار «ترويج المنشور» اللي تحت البوست سهل، لكنه بيديك اختيارات قليلة. الحملة من مدير الإعلانات بتخلينا نختار الهدف بالظبط، ونجرب أكتر من بوست وأكتر من جمهور، ونوقف اللي مش جايب نتيجة. وفي الحالتين بنروّج نفس البوست اللي على صفحتك، فاللايكات والكومنتات بتفضل عليه.</p>
<h2>ليه فيسبوك بيقولك «لا يمكن ترويج هذا المنشور»؟</h2>
<p>حط الماوس على «الترويج غير متوفر» تحت البوست من الكمبيوتر، وفيسبوك هيكتبلك السبب. وفيه أنواع بوستات ميتا مش بتسمح بترويجها أصلًا ({src("noboost")}):</p>
<ul>
<li>صورة البروفايل أو الغلاف، والألبومات، والبوست اللي فيه صور كتير أحيانًا.</li>
<li>البوست اللي عامله «مشاركة» من صفحة أو حساب تاني.</li>
<li>الريلز اللي عليها أغنية محمية أو فلاتر أو ملصقات. <a href="/video-promotion/">التفاصيل هنا</a></li>
<li>المسودات، والبث المباشر لو الصفحة مش موثقة.</li>
</ul>
<p>الحل في أغلب الحالات: انشر بوست جديد بنفس الكلام وصورة واحدة أو فيديو أصلي، وروّجه هو. ولو الزرار مقفول على كل البوستات، غالبًا المشكلة في الحساب الإعلاني نفسه: <a href="/ad-account-restricted/">الحساب الإعلاني مقيد أو معطل</a>.</p>
<h2>زيادة متابعين حقيقيين لفيسبوك وإنستجرام وتيك توك</h2>
<p>على فيسبوك ينفع إعلان هدفه إعجابات ومتابعين للصفحة، وعلى تيك توك إعلان هدفه متابعين، وعلى إنستجرام إعلان بيودّي على البروفايل. المتابعين دول ناس شافت الإعلان وعجبها اللي بتقدمه، مش حسابات وهمية. بس لو هدفك إنك تبيع، المتابعين لوحدهم مش كفاية، وغالبًا إعلان الرسايل أو المبيعات بيجيب نتيجة أحسن.</p>
<h2>تمويل صفحة بفودافون كاش</h2>
<p>مش لازم يكون معاك فيزا. تدفعلنا بفودافون كاش أو إنستاباي أو تحويل، وإحنا نشحن ونموّل. ولو معاك كارت شغال، تشحن بيه على حسابك وتدفعلنا أتعابنا بس. <a href="/pay-without-visa/">تفاصيل الدفع</a></p>
{proof_fig("pages")}
<h2>أسعار تمويل صفحات الفيسبوك</h2>
<p>مفيش سعر ثابت للتمويل نفسه، لأنك بتدفع على قد الميزانية اللي بتحددها. باقاتنا بالأسبوع: 5,000 أو 10,000 أو 20,000 جنيه، شاملة الإعلان والإدارة والتصميم البسيط، ونسبتنا 20% من الصرف. <a href="/prices/">تفاصيل الأسعار</a></p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "أموّل الصفحة كلها ولا بوست بوست؟", "a": "<p>التمويل بيكون على بوستات أو فيديوهات معينة، مش على الصفحة كلها مرة واحدة. بنختار معاك البوستات الأقوى ونروّجها، أو نعمل تصميم جديد للإعلان.</p>"},
        {"q": "تمويل الصفحة بيزوّد المتابعين؟", "a": "<p>غالبًا أيوه، خصوصًا لو المحتوى بيعجب الناس. ولو المتابعين هدفك الأساسي، بنعمل إعلان هدفه متابعين. بس عدد المتابعين نفسه مش مضمون.</p>"},
        {"q": "ينفع أعمل إعلان ممول لجروب فيسبوك؟", "a": "<p>أيوه، لو الجروب مربوط بصفحة نشاطك والصفحة أدمن فيه. بنعمل إعلان هدفه إن الناس تنضم للجروب.</p>"},
        {"q": "ينفع أموّل صفحة الفيس بوك بفودافون كاش؟", "a": "<p>أيوه: تحوّل الباقة لينا بفودافون كاش أو إنستاباي، وإحنا نموّل بوستات صفحتك من حساب إعلاني ونتابعها. ولو عايز تموّلها بنفسك، فيسبوك مش بيقبل المحفظة مباشرة، لكنه بيقبل فوري بالدفع اليدوي لو حسابك الإعلاني مصر وبالجنيه. التفاصيل في <a href=\"/pay-without-visa/\">طريقة دفع إعلانات الفيس بوك بفودافون كاش</a>، و<a href=\"/pay-without-visa/#fawry\">الدفع عن طريق فوري</a>.</p>"},
        {"q": "فيه تمويل صفحة فيسبوك مجاني؟", "a": "<p>التمويل معناه إنك بتدفع للمنصة، فمفيش تمويل رسمي ببلاش. اللي ببلاش هو الشغل على المحتوى: ريلز منتظمة، ورد سريع، ومشاركة البوستات في جروبات منطقتك. وأي حد يطلب باسورد صفحتك مقابل تمويل مجاني، بلاش منه.</p>"},
        {"q": "مواقع زيادة المتابعين المجانية بتنفع؟", "a": "<p>الرقم ممكن يزيد، بس أغلبه حسابات وهمية أو ناس من برا مصر مش هتشتري منك. ولما المتابعين ما يتفاعلوش، بوستاتك غالبًا بتوصل لناس أقل. ولو الموقع طلب الباسورد، إنت كده بتدي حسابك لحد غريب.</p>"},
        {"q": "هتحتاجوا باسورد الصفحة أو الحساب؟", "a": "<p>لأ. على فيسبوك وإنستجرام بتضيفنا كشريك أو معلن من ميتا بيزنس، وعلى تيك توك بتبعتلنا كود تفويض للفيديو.</p>"},
    ],
    "related": ["pkg", "video", "ttp"],
    "cta_t": "عايز تموّل صفحتك؟",
    "cta_d": "اكتب بيانات نشاطك ولينك الصفحة، ونقولك تبدأ بأنهي بوست وأنهي هدف.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أموّل صفحتي. لينك الصفحة: ",
})

PAGES.append({
    "slug": "industries", "crumb": "حسب نشاطك",
    "title": "إعلانات ممولة للملابس والعطور والمطاعم والعقارات والعيادات",
    "desc": "إزاي تعمل إعلان ممول ناجح لمحل الملابس أو العطور أو المطعم أو العقارات أو العيادة والصالون أو الإلكترونيات. باقات من 5,000ج في الأسبوع شاملة التصميم.",
    "h1": "إعلانات ممولة حسب نوع نشاطك",
    "lead": "كل نشاط ليه طريقة إعلان بتجيب معاه نتيجة. دوّر على نشاطك تحت، وشوف الأنسب ليه يبدأ بإيه.",
    "service": "إعلانات ممولة للمحلات والشركات حسب النشاط",
    "body": """
<h2>إعلان ممول لمحل ملابس أو أحذية</h2>
<ul>
<li>ريلز وفيديوهات قصيرة للقطع وهي ملبوسة، لأن الناس عايزة تشوف المقاس والخامة.</li>
<li>إعلان رسايل على الواتساب عشان أسئلة المقاسات والألوان والتوصيل.</li>
<li>لو عندك متجر إلكتروني، إعلان مبيعات بالكتالوج يعرض للناس القطع اللي شافوها قبل كده.</li>
</ul>
<p><a href="/ad-copy-examples/#clothes">نموذج إعلان جاهز لمحل ملابس</a></p>
<h2>إعلانات العطور</h2>
<ul>
<li>عروض واضحة (زي اشتري أكتر من عطر بسعر مخفّض) بتفرق جدًا في التكلفة.</li>
<li>فيديو بيوصف الريحة ويقارنها بعطر مشهور، بدل صورة الزجاجة لوحدها.</li>
<li>إعلان مبيعات للمتجر مع رسايل للي عايز يسأل قبل ما يطلب.</li>
</ul>
<p><a href="/ad-copy-examples/#perfumes">نموذج إعلان جاهز لمحل عطور</a></p>
<h2>إعلان ممول لمطعم أو كافيه</h2>
<ul>
<li>استهداف بمسافة حوالين المطعم أو مناطق التوصيل بس.</li>
<li>فيديو للأكل وهو بيتحضر أو بيتقدّم، وده غالبًا أقوى من الصور.</li>
<li>زرار يفتح الواتساب للأوردر أو الحجز، وإعلانات في أوقات الوجبات.</li>
</ul>
<p><a href="/restaurant-marketing/">تسويق المطاعم والكافيهات: أفكار عروض وخطة شهر وحاسبة مكسب</a></p>
<h2>إعلان ممول للعقارات</h2>
<ul>
<li>إعلان رسايل أو نموذج بيانات عشان يوصلك المهتم برقمه.</li>
<li>استهداف حسب المنطقة والسن والاهتمامات، وفيديو للوحدة أو المشروع.</li>
<li>متابعة سريعة للي بيسأل، لأن قرار العقار بياخد وقت ومحتاج تواصل.</li>
</ul>
<h2>صالونات وكوافير وسبا</h2>
<ul>
<li>إعلان حجز على الواتساب، مع استهداف الناس القريبة.</li>
<li>عرض لأول زيارة أو باقة خدمات بسعر واضح.</li>
<li>صور وفيديوهات حقيقية للمكان والشغل.</li>
</ul>
<h2>إعلانات العيادات والمراكز الطبية</h2>
<ul>
<li>الإعلان الطبي محتاج ترخيص قبل ما ينزل.</li>
<li>خدمة واحدة في كل إعلان، ومعاها العنوان والمواعيد وسعر الكشف.</li>
<li>بحث جوجل للي بيدوّر وهو تعبان، وفيسبوك وإنستجرام للخدمات اللي بيفكر فيها.</li>
</ul>
<p><a href="/clinic-marketing/">تسويق العيادات: الترخيص، والكلام الممنوع، ونماذج جاهزة</a></p>
<h2>صيدليات وسوبر ماركت</h2>
<ul>
<li>استهداف بمسافة صغيرة حوالين المحل أو مناطق التوصيل بس، عشان كل جنيه يروح لحد يقدر يطلب.</li>
<li>عرض الأسبوع أو خدمة التوصيل بزرار يفتح الواتساب للطلب.</li>
<li>في الصيدليات ركّز على منتجات العناية والأطفال والتوصيل. الأدوية اللي بروشتة ميتا مش بتسمح بإعلانها في مصر (""" + src("pharma") + """).</li>
</ul>
<p><a href="/shop-marketing/#supermarket">أفكار لجذب الزبائن للسوبر ماركت والصيدلية وأي محل في الشارع</a></p>
<h2>لابتوبات وموبايلات وإلكترونيات</h2>
<ul>
<li>إعلانات بالمواصفات والسعر والضمان بشكل واضح، لأن الزبون بيقارن.</li>
<li>إعلان رسايل للي محتاج يسأل عن المواصفات، وإعلان مبيعات للمتجر.</li>
<li>فيديو بيوري الجهاز شغال وحالته، خصوصًا في المستورد.</li>
</ul>
<div class="callout"><p>نشاطك مش في القايمة؟ ابعتلنا ونقولك أنسب طريقة إعلان ليه.</p></div>
""",
    "show_packages": True,
    "faqs": [
        {"q": "الباقة بتفرق حسب النشاط؟", "a": "<p>لأ، الباقات واحدة لكل الأنشطة: 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع. اللي بيفرق هو طريقة الإعلان والمنصة اللي بنختارها لنشاطك.</p>"},
        {"q": "اشتغلتوا مع نشاط زي نشاطي قبل كده؟", "a": "<p>اشتغلنا مع براندات عطور وملابس وإلكترونيات وصالونات وعقارات وغيرهم. <a href=\"/work/\">شوف سابقة الأعمال</a></p>"},
    ],
    "related": ["copy", "pkg", "work"],
    "cta_t": "قولنا نشاطك إيه",
    "cta_d": "اكتب بيانات نشاطك، ونقترح عليك المنصة ونوع الإعلان والباقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلان ممول لنشاطي: ",
})

PAGES.append({
    "slug": "how-to-make-ad", "crumb": "طريقة عمل إعلان ممول", "article": True,
    "title": "طريقة عمل إعلان ممول على فيسبوك وإنستجرام 2026 خطوة بخطوة",
    "desc": "إزاي تعمل إعلان ممول ناجح على فيسبوك وإنستجرام بنفسك، من الموبايل أو الكمبيوتر: الهدف، الجمهور، الميزانية، صيغة الإعلان، وحل مشكلة الإعلان الواقف.",
    "h1": "طريقة عمل إعلان ممول على فيسبوك وإنستجرام خطوة بخطوة",
    "lead": "شرح من الأول للآخر وبالبلدي: تجهّز إيه، تختار أنهي هدف، تحط ميزانية قد إيه، وتعمل إيه لو الإعلان وقف أو اترفض. ولو مش عايز توجع دماغك، إحنا بنعمله بدالك.",
    "service": "عمل إعلان ممول على فيسبوك وإنستجرام",
    "goal": "رسايل على الواتساب",
    "body": f"""
<h2>يعني إيه إعلان ممول؟</h2>
<p>بوست أو فيديو بتدفع للمنصة عشان تعرضه على ناس مش متابعينك، وبيبان فوقه كلمة «ممول». إنت بتحدد يظهر لمين: المحافظة والسن والاهتمامات. وبتحدد عايزهم يعملوا إيه: يبعتولك، يطلبوا من موقعك، أو يتفرجوا على الفيديو.</p>
<h2>قبل ما تبدأ، جهّز 4 حاجات</h2>
<ul>
<li><b>صفحة فيسبوك لنشاطك:</b> الإعلان بيطلع باسمها. ولو عندك إنستجرام، اربطه بالصفحة.</li>
<li><b>حساب إعلاني بالجنيه المصري:</b> اختار العملة والتوقيت صح من أول مرة، لأن تغييرهم بعد كده بيقفل الحساب القديم وبيفتحلك واحد جديد ({src("currency")}).</li>
<li><b>طريقة دفع شغالة:</b> كارت متفعّل عليه الشراء أونلاين. مش معاك كارت؟ <a href="/pay-without-visa/">شوف الدفع من غير فيزا</a>.</li>
<li><b>المحتوى:</b> صورة أو فيديو واضح للمنتج، والسعر، والعرض لو فيه.</li>
</ul>
<h2>الفرق بين ترويج المنشور والإعلان من مدير الإعلانات</h2>
<p>الاتنين إعلان ممول وبتدفع فيهم. الفرق في التحكم:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">المقارنة</th><th scope="col">ترويج المنشور</th><th scope="col">مدير الإعلانات</th></tr></thead>
<tbody>
<tr><td>السهولة</td><td>من الموبايل في دقايق</td><td>محتاج شوية تعلّم</td></tr>
<tr><td>الأهداف</td><td>رسايل أو تفاعل أو زيارات</td><td>كل الأهداف، ومنها المبيعات بالبيكسل</td></tr>
<tr><td>التجربة</td><td>البوست اللي اخترته بس</td><td>أكتر من تصميم وأكتر من جمهور</td></tr>
<tr><td>مناسب لـ</td><td>بوست شغال وعايزه يوصل لناس أكتر</td><td>إعلان عايز تبيع بيه وتقيس نتيجته</td></tr>
</tbody></table></div>
<div class="callout"><p><b>بتروّج من آيفون؟</b> لو دفعت من جوه تطبيق فيسبوك أو إنستجرام على الآيفون، ممكن آبل تاخد رسوم خدمة 30% من المبلغ. ادخل على facebook.com من المتصفح أو استخدم مدير الإعلانات وهتوفرها ({src("apple")}).</p></div>
<h2>خطوات عمل الإعلان من مدير الإعلانات</h2>
<ol>
<li><b>افتح مدير إعلانات ميتا ودوس «إنشاء».</b> من الكمبيوتر أسهل، ومن الموبايل فيه تطبيق اسمه Meta Ads Manager.</li>
<li><b>اختار هدف الحملة.</b> ده أهم قرار في الإعلان، لأن ميتا بتدوّر على الناس اللي غالبًا هتعمل الهدف ده بالذات. الجدول اللي تحت هيساعدك.</li>
<li><b>حدد الجمهور.</b> المحافظة أو مسافة حوالين محلك، والسن والنوع. ما تضيّقوش أوي بالاهتمامات، وسيب للمنصة مساحة تدوّر.</li>
<li><b>سيب أماكن الظهور تلقائي</b> في الأول، فالإعلان يظهر في الفيد والريلز والستوري حسب النتيجة.</li>
<li><b>حدد الميزانية والمدة.</b> ميتا بتنصح بميزانية تكفي سبع أيام على الأقل عشان النظام يتعلم ({src("pricing")}).</li>
<li><b>حط التصميم والكلام.</b> جرّب تصميمين أو تلاتة بدل واحد، وخلي الأرقام هي اللي تختار. ولو الصورة بتتقص في الستوري، <a href="/ad-sizes/">شوف المقاسات وظبّطها</a>.</li>
<li><b>راجع وانشر.</b> الإعلان بيدخل مراجعة، وأغلب الإعلانات بتتراجع في خلال 24 ساعة ({src("review")}).</li>
</ol>
<h2>أنهي هدف يناسبك؟</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">عايز إيه؟</th><th scope="col">الهدف في مدير الإعلانات</th></tr></thead>
<tbody>
<tr><td>ناس تكلمك على الواتساب أو الماسنجر</td><td>التفاعل (Engagement) مع تطبيقات المراسلة. <a href="/messages-ads/">إعلان الرسائل</a></td></tr>
<tr><td>أوردرات على موقعك</td><td>المبيعات (Sales) مع البيكسل. <a href="/website-sales-ads/">إعلان المبيعات</a></td></tr>
<tr><td>أسماء وأرقام ناس مهتمة</td><td>العملاء المحتملون (Leads)</td></tr>
<tr><td>الفيديو يتشاف</td><td>الوعي (Awareness) أو التفاعل. <a href="/video-promotion/">ترويج الفيديو</a></td></tr>
<tr><td>زيارات لصفحة أو لينك</td><td>الزيارات (Traffic)</td></tr>
</tbody></table></div>
<h2>تكتب الإعلان إزاي؟</h2>
<p>أربع حاجات بالترتيب: أول سطر فيه العرض أو المشكلة اللي بتحلها (لأنه اللي بيبان قبل «عرض المزيد»)، وبعده المنتج في سطرين، وبعده السعر والتوصيل، وفي الآخر طلب واحد واضح.</p>
<div class="callout"><p><b>مثال للتوضيح:</b> «طقم ملاية قطن 4 قطع بـ 650 جنيه بدل 800 لحد الجمعة. 5 ألوان، ومقاس 160 و180. التوصيل لباب البيت والدفع عند الاستلام. ابعتلنا على الواتساب بالمقاس واللون اللي يعجبك.»</p></div>
<p>عايز كلام لنشاطك إنت؟ <a href="/ad-copy-examples/">نماذج إعلانات جاهزة</a> لملابس وعطور ومطاعم وعيادات وخدمات، تنسخها وتعدّل عليها.</p>
<h2>إزاي تعرف إن الإعلان ناجح؟</h2>
<p>ما تحكمش عليه من أول يوم. ميتا بتقول إن الإعلان بيستقر غالبًا بعد حوالي 50 نتيجة في الأسبوع، وأي تعديل كبير بيرجّعه يتعلم من الأول ({src("learning")}). بعد كده بص على تلات حاجات:</p>
<ul>
<li><b>تكلفة النتيجة:</b> الرسالة أو الأوردر واقف عليك بكام.</li>
<li><b>البيع من الرسايل:</b> من كل 10 بعتولك، كام واحد اشترى؟</li>
<li><b>مكسبك بعد الإعلان:</b> مثلًا لو بتكسب في القطعة 200 جنيه والأوردر بيكلفك 120 جنيه إعلان، يبقى فاضلك 80. لو بيكلفك 250، يبقى العرض أو التصميم أو الرد على الرسايل محتاج يتغير.</li>
</ul>
<h2>الإعلان مش بيصرف أو وقف؟</h2>
<ul>
<li>لسه في المراجعة أو بيتجهز، وده ممكن ياخد لحد 24 ساعة.</li>
<li>الكارت اترفض، أو فيه مبلغ متأخر على الحساب.</li>
<li>تاريخ البداية لسه ما جاش، أو إنت محدد ساعات قليلة.</li>
<li>الحملة أو الحساب وصلوا لحد الإنفاق اللي إنت حاطه.</li>
<li>الميزانية قليلة على الهدف، أو الجمهور ضيق أوي.</li>
</ul>
<p><b>ولو اترفض:</b> اقرا السبب، وعدّل الكلام أو الصورة وانشر تاني. ولو شايف إن الرفض غلط، اطلب مراجعة تانية من مدير الإعلانات. ولو الرسالة بتقول إن <b>الحساب نفسه</b> متقيد أو معطل، دي خطوات تانية: <a href="/ad-account-restricted/">حل مشكلة الحساب الإعلاني المقيد</a>.</p>
<h2>نفس الخطوات على تيك توك ويوتيوب؟</h2>
<p>الفكرة واحدة: هدف وجمهور وميزانية ومحتوى. بس كل منصة ليها زرارها وأنواع إعلاناتها: <a href="/tiktok-promote/">ترويج فيديو على تيك توك خطوة بخطوة</a>، و<a href="/youtube-ads/">عمل إعلان على اليوتيوب</a>.</p>
<h2>تعمله بنفسك ولا تسيبه لحد متخصص؟</h2>
<p>لو بتجرب لأول مرة وعندك وقت، اعمله بنفسك بالخطوات دي وهتتعلم كتير. ولو الإعلان هو اللي بيجيب زباينك، أو صرفت قبل كده من غير نتيجة، الأحسن حد يتابعه ويعدّل عليه. إحنا بنعمل الإعلان كله، من التصميم للتقرير، بباقات من 5,000 جنيه في الأسبوع. <a href="/prices/">شوف الأسعار</a> أو <a href="/media-buyer/">اعرف الميديا باير بيعمل إيه</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "عمل إعلان ممول على الفيسبوك بيتكلف كام؟", "a": "<p>مفيش سعر ثابت، إنت اللي بتحدد الميزانية. ميتا بتنصح تبدأ بـ 5 دولار على الأقل ولمدة أكتر من 6 أيام. ولو عايزنا إحنا نعمله، أقل باقة 5,000 جنيه في الأسبوع شاملة الإعلان والإدارة والتصميم البسيط. <a href=\"/prices/\">تفاصيل الأسعار</a></p>"},
        {"q": "ينفع أعمل إعلان ممول من الموبايل؟", "a": "<p>أيوه، من زرار الترويج في تطبيق فيسبوك، أو من تطبيق Meta Ads Manager. ولو معاك آيفون، اعمل الترويج من المتصفح أو مدير الإعلانات عشان رسوم آبل.</p>"},
        {"q": "فيه إعلان ممول مجاني؟", "a": "<p>لأ. «ممول» معناها إنك بتدفع للمنصة. اللي ببلاش هو النشر العادي: ريلز وبوستات وجروبات. وأي موقع بيوعدك بإعلان مجاني مقابل باسورد صفحتك، ابعد عنه.</p>"},
        {"q": "إيه شروط عمل إعلان ممول على فيسبوك؟", "a": "<p>صفحة إنت أدمن عليها، وحساب إعلاني، وطريقة دفع شغالة، وإعلان ماشي مع سياسات ميتا: منتج مسموح، وكلام مش بيهاجم حد ولا بيوعد بنتيجة، وصفحة أو واتساب شغالين. ميتا في العادة مش بتطلب سجل تجاري عشان تبدأ، بس القانون في مصر بيطلب إن <a href=\"/price-on-private/\">السعر يبقى مكتوب</a>.</p>"},
        {"q": "إزاي أعمل إعلان ممول بالجنيه المصري؟", "a": "<p>وإنت بتعمل الحساب الإعلاني اختار العملة «جنيه مصري» والبلد مصر. لو الحساب القديم بالدولار، تغيير العملة بيفتح حساب جديد وبيقفل القديم (" + src("currency") + ").</p>"},
        {"q": "أفضل وقت لعمل إعلان ممول على فيسبوك إمتى؟", "a": "<p>مفيش ساعة واحدة تنفع للكل. سيب المنصة تختار الوقت في الأول، وبعد كام يوم شوف الرسايل بتيجي إمتى. المهم تكون فاضي ترد في الوقت اللي الإعلان شغال فيه، وتسيبه أسبوع على الأقل قبل ما تحكم عليه.</p>"},
        {"q": "مدة مراجعة الإعلان الممول قد إيه؟", "a": "<p>أغلب الإعلانات بتتراجع في خلال 24 ساعة، وأوقات بتاخد أكتر. لو الإعلان فضل «قيد المراجعة» أكتر من يومين، ما تعدّلش فيه كل شوية، لأن تغيير الكلام أو التصميم أو الجمهور بيدخّله مراجعة من جديد.</p>"},
        {"q": "إزاي أوقف إعلان ممول على فيسبوك؟", "a": "<p>من مدير الإعلانات اقفل زرار التشغيل اللي جنب الحملة. ولو عملته بزرار الترويج، وقّفه من مركز الإعلانات في صفحتك. اللي اتصرف قبل ما توقفه بيتحسب عليك عادي.</p>"},
    ],
    "related": ["copy", "pkg", "acc"],
    "cta_t": "عايز حد يعمل الإعلان بدالك؟",
    "cta_d": "ابعتلنا نشاطك ولينك صفحتك، ونقولك نبدأ بأنهي هدف وأنهي باقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 قريت شرح عمل الإعلان الممول وعايزكم تعملوه بدالي. نشاطي: ",
})

PAGES.append({
    "slug": "media-buyer", "crumb": "ميديا باير",
    "title": "ميديا باير في مصر: بيعمل إيه وبيتحاسب إزاي؟ | CTRL Solutions",
    "desc": "محتاج ميديا باير لنشاطك؟ اعرف الميديا باير بيعمل إيه، وطرق الحساب من مبلغ شهري لنسبة من الصرف، و7 أسئلة تسألها قبل ما تتفق مع فريلانسر أو شركة.",
    "h1": "ميديا باير في مصر: بيعمل إيه، وبيتحاسب إزاي، وتختاره إزاي؟",
    "lead": "الميديا باير هو اللي بيصرف فلوس إعلاناتك على فيسبوك وتيك توك وجوجل. اختياره غلط ممكن يكلفك أكتر من أتعابه بكتير، فهنا اللي محتاج تعرفه قبل ما تتفق مع حد.",
    "service": "ميديا باينج وإدارة الحملات الإعلانية",
    "body": f"""
<h2>الميديا باير بيعمل إيه؟</h2>
<p>شغله إنه يحوّل ميزانيتك لزباين بأقل تكلفة يقدر عليها. يعني:</p>
<ul>
<li>يختار المنصة والهدف حسب منتجك وزباينك.</li>
<li>يظبط الاستهداف والميزانية، والبيكسل لو عندك موقع.</li>
<li>يجرب أكتر من إعلان، ويوقف الضعيف ويزوّد على الشغال.</li>
<li>يتابع الأرقام: تكلفة الرسالة، وتكلفة الأوردر، والمبيعات قصاد اللي اتصرف.</li>
<li>يقولك لو المشكلة بره الإعلان: السعر، أو العرض، أو صفحة المنتج، أو الرد على الرسايل.</li>
</ul>
<p>اللي مش من شغله في العادة: الرد على الزباين، وتأكيد الأوردرات، والتصوير. لو محتاجهم، اتفق عليهم من الأول.</p>
<h2>سعر الميديا باير: بيتحاسب إزاي؟</h2>
<p>مفيش سعر واحد في السوق. فيه أربع طرق حساب، والمهم تعرف كل طريقة هتكلفك كام في الآخر:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">الطريقة</th><th scope="col">تناسبك إمتى</th><th scope="col">خلي بالك من إيه</th></tr></thead>
<tbody>
<tr><td>مبلغ ثابت في الشهر</td><td>صرفك كبير وثابت</td><td>بتدفعه حتى لو الإعلان واقف</td></tr>
<tr><td>نسبة من صرف الإعلان</td><td>ميزانيتك صغيرة أو بتتغير</td><td>اتأكد من الصرف الفعلي على المنصة</td></tr>
<tr><td>نسبة من المبيعات</td><td>متجر بيسجل أوردراته كويس</td><td>اتفقوا: الأوردر المؤكد ولا المستلَم؟</td></tr>
<tr><td>باقة شاملة الصرف والأتعاب</td><td>عايز مبلغ واحد واضح</td><td>اسأل كام من الباقة بيروح للإعلان</td></tr>
</tbody></table></div>
<p><b>وإحنا شغالين بإيه؟</b> باقة شاملة بالأسبوع، وجواها أتعابنا 20% من صرف الإعلان. يعني باقة الـ 5,000 جنيه: 4,167 بتتصرف على الإعلان و833 أتعابنا، والتصميم البسيط داخل فيها. <a href="/packages/">الفرق بين الباقات</a></p>
<h2>فريلانسر ولا موظف ولا شركة؟</h2>
<ul>
<li><b>فريلانسر:</b> مرن وبتتعامل معاه على طول. اسأله معاه كام عميل غيرك، ومين بيعمل التصميم.</li>
<li><b>موظف عندك:</b> منطقي لما يكون صرفك اليومي كبير وعندك منتجات كتير محتاجة متابعة كل يوم.</li>
<li><b>شركة:</b> التصميم والإعلان والمتابعة والتقرير في مكان واحد، ومناسبة لو مش عايز تنسّق بين كذا حد.</li>
</ul>
{proof_fig("laptops")}
<h2>7 أسئلة تسألها لأي ميديا باير قبل ما تتفق</h2>
<ol>
<li>كام من فلوسي هيتصرف على الإعلان فعلًا، وكام أتعاب؟</li>
<li>هشوف الأرقام منين، وكل قد إيه؟</li>
<li>الصفحة والبيكسل والموقع هيفضلوا باسمي؟</li>
<li>محتاج باسورد الصفحة؟ الإجابة الصح «لأ»، الصلاحية بتتضاف كشريك أو معلن.</li>
<li>هتجرب كام تصميم وكام جمهور في الأول؟</li>
<li>لو أول أسبوع ما جابش نتيجة، هتعمل إيه؟</li>
<li>بتضمن رقم مبيعات؟ اللي يضمن رقم قبل ما يعرف منتجك وسعرك، اقلق منه.</li>
</ol>
<h2>إمتى ما تحتاجش ميديا باير؟</h2>
<ul>
<li>لو لسه ما بعتش المنتج ولا مرة. بيع الأول لمعارفك وفي الجروبات، وشوف الناس بتقول إيه على السعر.</li>
<li>لو مش هتلحق ترد على الرسايل، أو البضاعة لسه ما وصلتش.</li>
<li>لو لسه بتجرب بميزانية صغيرة. اعمل أول إعلان بنفسك من <a href="/how-to-make-ad/">شرح عمل إعلان ممول خطوة بخطوة</a>.</li>
</ul>
""",
    "show_packages": True,
    "faqs": [
        {"q": "إيه الفرق بين الميديا باير والميديا باينج؟", "a": "<p>الميديا باينج هو الشغلانة نفسها: شراء مساحات إعلانية على المنصات وإدارتها. والميديا باير هو الشخص اللي بيعملها.</p>"},
        {"q": "الميديا باير هو نفسه المسوّق؟", "a": "<p>مش بالظبط. المسوّق بيشتغل على الصورة كلها: المنتج والسعر والمحتوى والإعلان. الميديا باير متخصص في الإعلان الممول نفسه وأرقامه.</p>"},
        {"q": "الميديا باير عندكم بيتكلف كام؟", "a": "<p>أتعابنا 20% من صرف الإعلان ومحسوبة جوه الباقة الأسبوعية: 833 جنيه في باقة الـ 5,000، و1,667 في باقة الـ 10,000، و3,333 في باقة الـ 20,000.</p>"},
        {"q": "بتشتغلوا على أنهي منصات؟", "a": "<p>فيسبوك وإنستجرام وتيك توك وجوجل ويوتيوب. وفي الميزانية الصغيرة بننصح بمنصة واحدة عشان الفلوس ما تتفرقش.</p>"},
    ],
    "related": ["pkg", "work", "prices"],
    "cta_t": "محتاج حد يدير إعلاناتك؟",
    "cta_d": "ابعتلنا نشاطك ولينك صفحتك، ونقولك هنبدأ بإيه وبأنهي باقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 محتاج ميديا باير يدير إعلاناتي. نشاطي: ",
})

PAGES.append({
    "slug": "packages", "crumb": "الباقات",
    "title": "باقات إعلانات ممولة: 5,000 و10,000 و20,000ج في الأسبوع",
    "desc": "باقات إعلانات ممولة بالأسبوع على فيسبوك وإنستجرام وتيك توك وجوجل، شاملة ميزانية الإعلان والإدارة وتصميم بسيط. شوف الفرق بينهم واحسب كام أوردر يغطي الباقة.",
    "h1": "باقات إعلانات ممولة بالأسبوع، شاملة الإعلان والإدارة والتصميم",
    "lead": "تلات باقات بسعر واضح: 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع. المبلغ فيه صرف الإعلان وأتعابنا والتصميم البسيط، والالتزام أسبوع واحد.",
    "service": "باقات إدارة الإعلانات الممولة",
    "packages_first": True,
    "ghost": {"href": "#calc", "t": "احسبها قبل ما تدفع"},
    "body": f"""
<h2>أسعار باقات الإعلانات الممولة والفرق بينها</h2>
<p>الحساب واحد في التلاتة: أتعابنا 20% من صرف الإعلان. اللي بيفرق هو الإعلان هيوصل لكام واحد، وهنقدر نجرب قد إيه في نفس الأسبوع.</p>
<div class="tbl-wrap"><table class="tbl tbl-cmp">
<thead><tr><th scope="col"><span class="vh">المقارنة</span></th>{"".join(f'<th scope="col">{t["total"]:,}ج</th>' for t in TIERS)}</tr></thead>
<tbody>
<tr><th scope="row">بيتصرف على الإعلان</th>{"".join(f'<td>{t["ad"]:,}ج</td>' for t in TIERS)}</tr>
<tr><th scope="row">متوسط الصرف في اليوم</th>{"".join(f'<td>{round(t["ad"] / 7):,}ج</td>' for t in TIERS)}</tr>
<tr><th scope="row">أتعابنا</th>{"".join(f'<td>{t["fee"]:,}ج</td>' for t in TIERS)}</tr>
<tr><th scope="row">المنصات</th><td>منصة واحدة</td><td>منصة أو اتنين</td><td>حسب نشاطك</td></tr>
<tr><th scope="row">مناسبة لـ</th><td>أول إعلان أو منتج جديد</td><td>إعلان شغال وعايز تكبّره</td><td>متجر طلباته كتير</td></tr>
</tbody></table></div>
<h2>تختار أنهي باقة؟</h2>
<ul>
<li><b>ابدأ بـ 5,000</b> لو دي أول مرة تعلن، أو بتجرب منتج أو عرض جديد، أو زباينك كلهم في منطقة واحدة.</li>
<li><b>خد الـ 10,000</b> لو جربت قبل كده وعارف العرض اللي بيبيع، أو بتوصّل لمحافظات كتير، أو عايز تشتغل على منصتين.</li>
<li><b>على تيك توك أسبوع كامل:</b> ابدأ من 10,000، لأن تيك توك بيطلب ميزانية يومية للمجموعة الإعلانية أكتر من 20 دولار ({src("tt_budget", "المصدر: تيك توك")})، ونصيب الإعلان في باقة 5,000 (4,167 جنيه) مش بيكفّي ده سبع أيام. <a href="/tiktok-ads/#budget">التفاصيل</a></li>
<li><b>خد الـ 20,000</b> لو عندك بضاعة تكفي وحد بيرد على الطلبات بسرعة، وعايز تجرب أكتر من منتج أو جمهور في نفس الأسبوع.</li>
</ul>
<p>محتار بين اتنين؟ ابدأ بالأصغر. لو الأرقام حلوة كبّر الأسبوع اللي بعده، ولو مش حلوة تبقى عرفت السبب بأقل مبلغ.</p>
<h2>كام أوردر يغطي الباقة؟</h2>
<p>قبل ما تدفع، احسبها. اكتب مكسبك في الأوردر الواحد، وشوف كل باقة محتاجة كام أوردر عشان ترجّع فلوسها.</p>
{breakeven()}
<p>ده حساب التعادل بس، مش وعد بعدد أوردرات، لأن محدش يقدر يضمن رقم. لو العدد كبير على نشاطك، راجع السعر أو اعمل عرض على أكتر من قطعة، عشان مكسبك في الأوردر يزيد قبل ما تعلن. ولو بتقدم خدمة، اكتب مكسبك من الزبون الواحد.</p>
<h2>الباقة فيها إيه ومفيهاش إيه؟</h2>
<ul>
<li><b>فيها:</b> إعداد الحملة واختيار الهدف والجمهور، وتصميم بسيط للإعلان (بوست أو ستوري)، ومتابعة وتعديل طول الأسبوع، وتقرير بالصرف والنتايج.</li>
<li><b>مش فيها:</b> التصوير والفيديو الاحترافي، والمواقع والمتاجر والأبليكيشنات. دول بنعملهم بسعر لوحده حسب المطلوب.</li>
<li><b>عليك إنت:</b> الرد على الزباين وتأكيد الأوردرات، لأنك أدرى بمنتجك.</li>
</ul>
<h2>الأسبوع بيمشي إزاي؟</h2>
<ol>
<li><b>نتفق:</b> تبعتلنا نشاطك وعايز إيه من الإعلان، ونختار المنصة والباقة.</li>
<li><b>تدفع:</b> تحوّل الباقة بفودافون كاش أو إنستاباي أو تحويل بنكي، أو تشحن بكارتك على حسابك الإعلاني وتدفعلنا الأتعاب بس.</li>
<li><b>الإعلان يدخل مراجعة:</b> بعد ما نجهّز التصميم والاستهداف، المنصة بتراجعه. على ميتا مثلًا أغلب الإعلانات بتتراجع في خلال 24 ساعة ({src("review")}).</li>
<li><b>نتابع ونعدّل:</b> نوقف اللي مش جايب نتيجة ونزوّد على الشغال.</li>
<li><b>تستلم التقرير وتقرر:</b> تكمّل زي ما إنت، تكبّر الباقة، تغيّر المنصة، أو تقف.</li>
</ol>
<h2>باقة بالأسبوع ولا باقة شهرية؟</h2>
<p>وإنت بتقارن بين الشركات، أهم سؤال: <b>المبلغ ده فيه فلوس الإعلان ولا أتعاب بس؟</b> باقات شهرية كتير بتبقى أتعاب إدارة، وصرف الإعلان بتدفعه فوقيها. فباقة رقمها أصغر ممكن تطلع أغلى. اسأل كمان عن دول:</p>
<ul>
<li>التصميم داخل ولا بحساب لوحده؟ (عندنا التصميم البسيط داخل)</li>
<li>مربوط معاهم قد إيه؟ (عندنا أسبوع)</li>
<li>الأتعاب ثابتة ولا نسبة؟ (عندنا 20% من الصرف في كل الباقات)</li>
<li>هستلم إيه في الآخر؟ (عندنا تقرير بالصرف والنتايج)</li>
</ul>
<h2>باقات إعلانات فيسبوك وتيك توك وجوجل</h2>
<p>نفس الباقات بنفس الأسعار على كل المنصات. اللي بيتغير هو نوع الإعلان:</p>
<ul>
<li><a href="/facebook-instagram-ads/">فيسبوك وإنستجرام</a>: رسايل على الواتساب، أو مبيعات للموقع، أو مشاهدات.</li>
<li><a href="/tiktok-ads/">تيك توك</a>: فيديو بزرار يفتح الواتساب، أو <a href="/tiktok-promote/">ترويج فيديو من حسابك</a>.</li>
<li><a href="/google-ads/">جوجل</a>: تظهر للي بيدوّر على خدمتك.</li>
<li><a href="/youtube-ads/">يوتيوب</a>: إعلان فيديو قبل أو جوه الفيديوهات.</li>
</ul>
""",
    "show_packages": True,
    "faqs": [
        {"q": "فيه باقة إعلانات أقل من 5,000 جنيه؟", "a": "<p>لأ، أصغر باقة 5,000 جنيه في الأسبوع. لو ميزانيتك أقل من كده، الأوفر ليك تعمل الإعلان بنفسك من زرار الترويج بدل ما تدفع أتعاب على مبلغ صغير. <a href=\"/how-to-make-ad/\">طريقة عمل إعلان ممول خطوة بخطوة</a></p>"},
        {"q": "شفت باقات إعلانات ممولة بـ 300 جنيه، الفرق إيه؟", "a": "<p>اسأل سؤال واحد: كام من الـ 300 بيتصرف على الإعلان نفسه، وفين التقرير اللي يثبت؟ بعد الأتعاب الباقي بيبقى قليل على إن المنصة تجرب وتتعلم. لو دي ميزانيتك، الأحسن تصرفها كلها على البوست بنفسك من زرار الترويج.</p>"},
        {"q": "ينفع أغيّر الباقة بعد أول أسبوع؟", "a": "<p>أيوه. كل باقة أسبوع لوحدها. بعد التقرير تقدر تكبّر أو تصغّر أو تغيّر المنصة أو تقف.</p>"},
        {"q": "عايز ميزانية أكبر من 20,000 في الأسبوع، بتتحسب إزاي؟", "a": "<p>نفس الحساب: أتعابنا 20% من صرف الإعلان مهما كبرت الميزانية. ابعتلنا المبلغ ونقولك التقسيمة على المنصات.</p>"},
        {"q": "ينفع أوزّع الباقة على فيسبوك وتيك توك؟", "a": "<p>ينفع. في باقة الـ 5,000 بننصح بمنصة واحدة عشان الميزانية ما تتفرقش، ومن الـ 10,000 وطالع التقسيم بيبقى منطقي أكتر.</p>"},
        {"q": "بتضمنوا عدد رسايل أو مبيعات في كل باقة؟", "a": "<p>لأ، ومحدش يقدر يضمن رقم ثابت، لأن النتيجة بتفرق حسب المنتج والسعر والعرض والمنافسة. اللي بنعمله إننا نصرف فلوس الإعلان صح، ونتابعه، ونوريك كل الأرقام.</p>"},
        {"q": "أدفع الباقة إزاي؟", "a": "<p>فودافون كاش أو إنستاباي أو تحويل بنكي، وبنبعتلك البيانات على الواتساب. ولو معاك كارت شغال، تشحن بيه على حسابك الإعلاني وتدفعلنا الأتعاب بس. <a href=\"/pay-without-visa/\">الدفع من غير فيزا</a></p>"},
    ],
    "related": ["prices", "pay", "work"],
    "cta_t": "اخترت باقتك؟",
    "cta_d": "اكتب بيانات نشاطك والباقة اللي تناسبك، ونبدأ معاك من الواتساب. ولو محتار، سيبها «لسه مش عارف» ونرشحلك.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعرف أنهي باقة إعلانات تناسبني. نشاطي: ",
})

PAGES.append({
    "slug": "tiktok-promote", "goal": "الفيديو ينتشر", "crumb": "ترويج تيك توك", "article": True,
    "title": "ترويج تيك توك بفودافون كاش: إزاي تدفع الترويج خطوة بخطوة",
    "desc": "ازاي تدفع أو تشحن ترويج فيديو تيك توك من فودافون كاش من غير فيزا: الخطوات، وسعر الترويج، وكود الفيديو، وحل «الترويج غير متاح في المنطقة».",
    "h1": "ترويج فيديو تيك توك بفودافون كاش",
    "lead": "عندك فيديو وعايزه يوصل لناس أكتر ومش معاك فيزا؟ قدامك طريقتين: تروّجه بنفسك من زرار «ترويج» في التطبيق، أو تحوّلنا بفودافون كاش وإحنا نروّج نفس الفيديو من مدير إعلانات تيك توك.",
    "service": "ترويج فيديوهات وحسابات تيك توك",
    "body": f"""
<h2>ازاي تدفع أو تشحن ترويج تيك توك من فودافون كاش؟</h2>
<p>غالبًا مش هتلاقي زرار اسمه فودافون كاش جوه «ترويج»، لأن طرق الدفع بتفرق من بلد لبلد ({src("tt_pay", "المصدر: تيك توك")}). فقدامك حاجة من اتنين:</p>
<ul>
<li><b>كارت أونلاين من فودافون كاش:</b> بتطلبه من تطبيق أنا فودافون أو من كود <span dir="ltr">*9*100#</span>، وتحط بياناته في صفحة الدفع. بس شروطه عند فودافون إنه للمواقع اللي جوه مصر، وصالح 24 ساعة ولعمليتين شراء بس، وإصداره بـ 10 جنيه ({src("vf_card", "المصدر: فودافون")}). عشان كده ساعات بيعدّي، وساعات تيك توك بيرفضه.</li>
<li><b>تحوّلنا وإحنا نروّج:</b> تبعت <a href="/packages/">الباقة</a> بفودافون كاش أو إنستاباي، وإحنا نشحن الإعلان ونروّج الفيديو اللي على حسابك إنت. من غير كارت ومن غير كوينز.</li>
</ul>
<h2>زرار «ترويج» ولا مدير الإعلانات؟</h2>
<div class="tbl-wrap"><table class="tbl tbl-cmp">
<thead><tr><th scope="col"><span class="vh">المقارنة</span></th><th scope="col">زرار «ترويج» في التطبيق</th><th scope="col">مدير الإعلانات (Spark Ads)</th></tr></thead>
<tbody>
<tr><th scope="row">مين بيعمله</th><td>إنت، من الموبايل</td><td>إحنا، بكود من الفيديو</td></tr>
<tr><th scope="row">الدفع</th><td>كارت أو كوينز</td><td>فودافون كاش أو إنستاباي أو تحويل لينا</td></tr>
<tr><th scope="row">الهدف</th><td>مشاهدات، متابعين، رسايل، زيارات لموقعك</td><td>كلهم، ومعاهم المبيعات على موقعك بالبيكسل</td></tr>
<tr><th scope="row">التحكم</th><td>باقات جاهزة أو إعدادات بسيطة</td><td>الجمهور والميزانية وكذا فيديو مع بعض</td></tr>
<tr><th scope="row">مناسب لـ</th><td>تجربة بمبلغ صغير</td><td>نشاط عايز زباين ويتابع الأرقام</td></tr>
</tbody></table></div>
<p>وفي الطريقتين اللايكات والكومنتات والمتابعين بيتحسبوا على الفيديو الأصلي بتاعك ({src("tt_spark", "المصدر: تيك توك")}).</p>
<h2>إزاي تروّج فيديو تيك توك بنفسك؟</h2>
<ol>
<li>افتح الفيديو ودوس على التلات نقط، وبعدين <b>ترويج</b> (Promote). أو من بروفايلك: القايمة، وبعدها TikTok Studio، وبعدها ترويج.</li>
<li>اختار الهدف: مشاهدات، أو متابعين، أو زيارات لموقعك، أو رسايل. عايزها على الواتساب؟ اختار «الحصول على بيانات العملاء المحتملين»، وبعدها «تطبيقات المراسلة الأخرى»، واكتب رقمك ودوس «التحقّق من الرابط» ({src("tt_wa_promote", "الشرح من تيك توك")}). الاختيار ده مش ظاهر لكل الحسابات.</li>
<li>اختار باقة جاهزة، أو «مخصص» عشان تحدد الجمهور والميزانية والمدة على مزاجك.</li>
<li>راجع المبلغ وادفع. الفيديو بيدخل مراجعة، ويوصلك إشعار لما يتوافق عليه.</li>
</ol>
<div class="callout"><p><b>قبل ما تدفع بالكوينز:</b> تيك توك بيقول إن الدفع بالكوينز أو Apple Pay أو Google Pay ممكن يتحط عليه رسوم من آبل أو جوجل حوالي 30%، غير الضرايب ({src("tt_promote", "المصدر: تيك توك")}). ادفع بالكارت أو من المتصفح وهتوفرها.</p></div>
<h2 id="web">روّج من المتصفح من غير رسوم الموبايل</h2>
<p>نفس الترويج موجود على <a href="https://www.tiktok.com/promote/web/main" target="_blank" rel="noopener">صفحة الترويج على الويب</a>. سجّل دخول بحسابك من كمبيوتر أو من متصفح الموبايل، واختار الفيديو. وده جدول تيك توك للرسوم الإضافية ({src("tt_pay", "المصدر: تيك توك")}):</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">بتروّج منين</th><th scope="col">بتدفع بإيه</th><th scope="col">رسوم موبايل إضافية</th></tr></thead>
<tbody>
<tr><td>تطبيق الأندرويد</td><td>كوينز</td><td>أيوه</td></tr>
<tr><td>تطبيق الأندرويد</td><td>كارت أو رصيد الترويج</td><td>لأ</td></tr>
<tr><td>تطبيق الآيفون</td><td>Apple Pay أو كوينز</td><td>أيوه</td></tr>
<tr><td>المتصفح</td><td>كارت أو كوينز</td><td>لأ</td></tr>
</tbody></table></div>
<h2>إزاي نروّجه إحنا بفودافون كاش؟</h2>
<ol>
<li>ابعتلنا لينك الفيديو على الواتساب، وقولنا عايز مشاهدات ولا متابعين ولا ناس تكلمك.</li>
<li>اختار <a href="/packages/">الباقة</a> وحوّل المبلغ بفودافون كاش أو إنستاباي أو تحويل بنكي.</li>
<li>ابعتلنا كود الفيديو: افتح الفيديو، ودوس على التلات نقط، وبعدين <b>إعدادات الإعلانات</b>، وبعدين <b>إنشاء</b>، وانسخ الكود ({src("tt_code", "الشرح من تيك توك")}). الكود بيسمحلنا نعلن بالفيديو ده بس، ومش محتاجين الباسورد.</li>
<li>نشغّل الإعلان ونتابعه، وآخر الأسبوع تستلم تقرير بالصرف والنتايج.</li>
</ol>
<h2>سعر ترويج فيديو تيك توك كام؟</h2>
<p>مفيش سعر ثابت للفيديو. إنت بتحدد الميزانية والمدة، والتطبيق بيوريك تقدير للمشاهدات قبل ما تدفع. التقدير ده مبني على حملات قديمة، وتيك توك نفسه بيقول إنه مش مضمون. أما عندنا فأصغر باقة 5,000 جنيه في الأسبوع: 4,167 بتتصرف على الإعلان و833 أتعابنا. لو ميزانيتك أقل من كده، جرّب زرار «ترويج» بنفسك الأول. ولأن مدير إعلانات تيك توك بيطلب ميزانية يومية للمجموعة الإعلانية أكتر من 20 دولار ({src("tt_budget", "المصدر: تيك توك")})، لو عايزنا نروّج الفيديو أسبوع كامل بننصح بباقة 10,000.</p>
<h2>ترويج حساب تيك توك وزيادة متابعين</h2>
<p>الترويج بيبقى على فيديو، مش على الحساب كله مرة واحدة. لو عايز متابعين، اختار هدف المتابعين، وروّج فيديو بيوضح حسابك بيقدم إيه. وقبل ما تبدأ، ثبّت أحسن تلات فيديوهات فوق في البروفايل، لأن اللي هيعجبه الفيديو هيدخل يبص عليهم قبل ما يتابعك.</p>
<h2 id="not-available">رسالة «الترويج غير متاح في المنطقة التي نشرت فيها هذا الفيديو»</h2>
<p>معناها إن تيك توك شايف الفيديو منشور من بلد زرار «ترويج» مش شغال فيه. غالبًا بتظهر لو الحساب معمول برا مصر، أو نشرت الفيديو وإنت مشغّل VPN. جرّب بالترتيب:</p>
<ol>
<li>اقفل أي VPN، وحدّث التطبيق، واقفله وافتحه.</li>
<li>نزّل الفيديو من جديد وإنت على شبكة مصرية، وجرّب الترويج على النسخة الجديدة.</li>
<li>لو الرسالة فضلت، ابعت للدعم من «الإبلاغ عن مشكلة» في إعدادات التطبيق.</li>
</ol>
<p>وبلاش فيديوهات «الحل» اللي بتقولك شغّل VPN، لأن تغيير البلد غالبًا هو اللي عمل المشكلة من الأول. ولو مستعجل، ابعتلنا لينك الفيديو ونجرب نروّجه من مدير الإعلانات.</p>
<h2>زرار الترويج رمادي أو الفيديو اترفض؟</h2>
<p>دوس على الزرار الرمادي وهيكتبلك السبب. والأسباب المشهورة ({src("tt_promote", "المصدر: تيك توك")}):</p>
<ul>
<li>الصوت مش مسموح للاستخدام التجاري. استخدم صوتك، أو موسيقى من مكتبة تيك توك التجارية.</li>
<li>الفيديو مش عام. غيّر الخصوصية لـ «الجميع».</li>
<li>سن صاحب الحساب أقل من 18 سنة.</li>
<li>المحتوى مخالف لإرشادات المجتمع أو سياسة الإعلانات.</li>
</ul>
""",
    "show_packages": True,
    "faqs": [
        {"q": "ازاي أمول فيديو على التيك توك من الموبايل؟", "a": "<p>افتح الفيديو، ودوس على التلات نقط، وبعدين «ترويج»، واختار الهدف والميزانية وادفع. كل الخطوات من التطبيق نفسه ومش محتاج كمبيوتر.</p>"},
        {"q": "فيه ترويج تيك توك مجاني؟", "a": "<p>الترويج الرسمي بفلوس. ساعات تيك توك بيدي كوبون خصم وبيبان في صفحة الترويج. غير كده، أي حد بيوعدك بترويج مجاني مقابل الباسورد أو بيبعتلك متابعين بالألف، دي حسابات وهمية ومش هتشتري منك.</p>"},
        {"q": "محتاجين باسورد حسابي على تيك توك؟", "a": "<p>لأ. كود الفيديو كفاية، وإنت اللي بتحدد مدة التفويض وإنت بتطلّع الكود. والكود بيخص الفيديو ده بس، مش الحساب كله.</p>"},
        {"q": "ازاي أطلّع الكود الترويجي (كود الفيديو) من تيك توك؟", "a": "<p>افتح الفيديو، ودوس على التلات نقط، وبعدين «إعدادات الإعلانات»، وبعدين «إنشاء»، وانسخ الكود. ده اسمه كود التخويل، وبيخلّي حساب إعلانات تاني يروّج الفيديو ده من غير الباسورد (" + src("tt_code", "المصدر: تيك توك") + "). أما كوبون الخصم، فلو تيك توك اداك واحد بيظهر لوحده في صفحة الترويج.</p>"},
        {"q": "ازاي أشحن ترويج تيك توك من فودافون كاش؟", "a": "<p>«الشحن» هنا معناه إنك تدفع تمن الترويج، ومش لازم تشتري كوينز. في صفحة الدفع اختار الكارت، وحط بيانات كارت فودافون كاش الأونلاين. ولو موبايلك آيفون، ادفع من المتصفح، لأن التطبيق هناك بياخد Apple Pay أو كوينز وعليهم رسوم زيادة. ولو الكارت اترفض، حوّلنا الباقة ونروّجه بدالك.</p>"},
        {"q": "أقدر أوقف الترويج بعد ما يبدأ؟", "a": "<p>أيوه. من صفحة تفاصيل الطلب في التطبيق تقدر تنهيه في أي وقت، والباقي من المبلغ بيرجع لرصيد الترويج عندك وتستخدمه بعدين.</p>"},
        {"q": "ينفع الترويج يفتح الواتساب؟", "a": "<p>أيوه. لو ظاهرلك «تطبيقات المراسلة الأخرى» في أهداف الترويج، اختارها واكتب رقمك. لو مش ظاهرة، الفيديو بيشتغل كإعلان من مدير الإعلانات وعليه زرار واتساب. <a href=\"/tiktok-ads/#whatsapp\">خطوات ربط إعلان تيك توك بالواتساب</a></p>"},
        {"q": "ينفع أدفع ترويج تيك توك عن طريق فوري؟", "a": f"<p>تيك توك كاتب لزرار «ترويج» إنه بيقبل الكوينز والكروت والحساب البنكي وكروت الهدايا والمحافظ، وإن الطرق بتفرق من بلد لبلد، ومش كاتب فوري بالاسم ({src('tt_pay', 'المصدر: تيك توك')}). لو فوري ظهرلك في صفحة الدفع، كمّل بالخطوات اللي على الشاشة. اللي تيك توك كاتبه بالاسم إن فوري متاح في مدير إعلانات تيك توك للحساب اللي بالجنيه في الدفع المسبق ({src('tt_pay_eg', 'المصدر: تيك توك')}). ولو مش عايز تدخل في ده، حوّلنا الباقة بفودافون كاش ونروّج الفيديو بدالك.</p>"},
        {"q": "ازاي أشحن كوينز تيك توك من فودافون كاش؟", "a": "<p>من موقع تيك توك على المتصفح بكارت فودافون كاش الأونلاين، لو الموقع قبله، ومن غير رسوم الموبايل اللي بتتحط جوه التطبيق. بس لو هدفك الترويج، ادفع تمن الترويج نفسه بالكارت من المتصفح، ومش محتاج كوينز أصلًا.</p>"},
        {"q": "المشاهدات والمتابعين من الترويج حقيقيين؟", "a": "<p>أيوه، لأن الفيديو بيتعرض كإعلان رسمي لمستخدمين حقيقيين. بس العدد نفسه محدش يضمنه، بيفرق حسب الفيديو والجمهور والميزانية.</p>"},
    ],
    "related": ["tt", "pay", "pkg"],
    "cta_t": "عايز نروّج الفيديو بدالك؟",
    "cta_d": "اكتب بيانات نشاطك وحط لينك الفيديو أو الحساب، ونقولك نبدأ بأنهي باقة وهدف.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أروّج فيديو تيك توك وأدفع فودافون كاش. لينك الفيديو: ",
})

PAGES.append({
    "slug": "youtube-ads", "goal": "الفيديو ينتشر", "crumb": "إعلان يوتيوب",
    "title": "عمل إعلان ممول على اليوتيوب: الخطوات والتكلفة والأنواع",
    "desc": "عمل إعلان ممول على اليوتيوب من إعلانات جوجل، أو لقناتك من استوديو يوتيوب: الخطوات، والتكلفة بتتحسب إزاي، وأنواع الإعلانات. أو نعمله إحنا وتدفع فودافون كاش.",
    "h1": "عمل إعلان ممول على اليوتيوب: الأنواع والتكلفة والخطوات",
    "lead": "إعلانك ممكن يظهر قبل الفيديو، أو وسط نتايج البحث، أو بين الشورتس. هنا كل نوع بيحاسبك على إيه، وخطوات الإعلان بنفسك من إعلانات جوجل أو من استوديو يوتيوب لقناتك، وإمتى يوتيوب ما يكونش أنسب اختيار ليك.",
    "service": "إعلانات يوتيوب الممولة",
    "body": f"""
<h2>أنواع إعلانات يوتيوب، وبتدفع على إيه</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">النوع</th><th scope="col">بيظهر فين</th><th scope="col">بتدفع على إيه</th></tr></thead>
<tbody>
<tr><td><b>قابل للتخطي</b></td><td>قبل الفيديو أو جواه، وزرار التخطي بيظهر بعد 5 ثواني</td><td>لما حد يكمل 30 ثانية (أو الإعلان كله لو أقصر) أو يدوس عليه</td></tr>
<tr><td><b>غير قابل للتخطي</b></td><td>قبل الفيديو أو جواه، لحد 60 ثانية</td><td>عدد مرات الظهور</td></tr>
<tr><td><b>بامبر</b></td><td>6 ثواني من غير تخطي</td><td>عدد مرات الظهور</td></tr>
<tr><td><b>وسط الفيديوهات</b></td><td>صورة وعنوان في نتايج بحث يوتيوب والصفحة الرئيسية</td><td>لما حد يدوس ويتفرج</td></tr>
<tr><td><b>شورتس</b></td><td>بين فيديوهات الشورتس</td><td>لما حد يتفرج 10 ثواني أو يتفاعل</td></tr>
</tbody></table></div>
<p>ده الحساب المعتاد لكل نوع. ولو هدف الحملة مبيعات أو وصول، جوجل ممكن يحاسبك على الظهور حتى في الأنواع اللي بتتخطى ({src("yt_formats", "المصدر: جوجل")}).</p>
<h2>تكلفة عمل إعلان ممول على اليوتيوب</h2>
<p>يوتيوب ما عندوش تسعيرة ثابتة. إنت بتحدد ميزانية، وجوجل بيصرفها على مشاهدات أو ظهور، والسعر بيفرق حسب نوع الإعلان والجمهور والمنافسة. وفي الإعلان القابل للتخطي، لو بتدفع على المشاهدة، اللي بيعدّي الإعلان بدري ما بتدفعش عليه.</p>
<p>ولو بتروّج فيديو لقناتك من استوديو يوتيوب، بتحدد ميزانية وتاريخ انتهاء، واللي بيتصرف ما بيعدّيش الميزانية دي. <a href="#channel">الخطوات تحت</a></p>
<p>لو عايزنا نعمله ونتابعه، بيدخل في نفس <a href="/packages/">الباقات</a>: من 5,000 جنيه في الأسبوع، منهم 4,167 بتتصرف على الإعلان و833 أتعابنا. الفيديو نفسه بيبقى من عندك، ولو محتاج تصوير أو مونتاج بنعمله بسعر لوحده.</p>
<h2>طريقة عمل إعلان ممول على اليوتيوب من إعلانات جوجل</h2>
<ol>
<li><b>ارفع الفيديو على قناتك.</b> إعلان يوتيوب لازم يكون فيديو مرفوع على يوتيوب.</li>
<li><b>افتح إعلانات جوجل ودوس «حملة جديدة».</b></li>
<li><b>اختار الهدف.</b> مبيعات، أو عملاء مهتمين، أو زيارات للموقع، أو «الوصول إلى الجمهور والمشاهدات والتفاعلات على YouTube». وأول تلاتة محتاجين تتبع التحويلات يكون متركّب على موقعك ({src("yt_campaign", "المصدر: جوجل")}).</li>
<li><b>حدد الميزانية.</b> يومية، أو إجمالية للحملة بتاريخ بداية ونهاية. لو بتجرب، الإجمالية أأمن لأنها ليها سقف.</li>
<li><b>حدد المكان والجمهور.</b> محافظتك أو مصر كلها، والسن، والاهتمامات.</li>
<li><b>حط لينك الفيديو</b> والعنوان والزرار والصفحة اللي هيودّي عليها، وانشر.</li>
</ol>
<h2 id="channel">إعلان ممول لقناتك على اليوتيوب من استوديو يوتيوب</h2>
<p>لو مش بتبيع حاجة وعايز مشتركين أو مشاهدات أو زيارات لموقعك، فيه طريق أسهل من إعلانات جوجل: ميزة «الترويج» جوه استوديو يوتيوب.</p>
<ol>
<li><b>افتح استوديو يوتيوب</b>، ومن القايمة اختار «المحتوى»، وبعدها تبويب «الإعلانات الترويجية» و«إعلان ترويجي جديد».</li>
<li><b>اختار حساب إعلانات جوجل</b>، أو خلّيه يعملك حساب جديد. لازم يكون عليه طريقة دفع.</li>
<li><b>اختار الهدف:</b> مشتركين جداد، أو مشاهدات وتفاعل، أو زيارات لموقعك.</li>
<li><b>اختار الفيديو.</b> لازم يكون علني أو «غير مدرج»، ومدته 10 ثواني على الأقل، وماشي مع سياسات إعلانات جوجل.</li>
<li><b>حدد الجمهور:</b> اللغة والبلد والسن والنوع والاهتمامات.</li>
<li><b>حدد الميزانية وتاريخ الانتهاء</b>، ودوس «الترويج».</li>
</ol>
<p>وتقدر توقف الترويج في أي وقت من «التفاصيل» جوه الحملة، وبعدها «الحالة» ({src("yt_promo", "المصدر: يوتيوب")}).</p>
<div class="callout"><p><b>خلي بالك لو هدفك تحقيق الربح:</b> المشتركين وساعات المشاهدة اللي بتيجي من الترويج مش بتتحسب في شروط برنامج شركاء يوتيوب ({src("yt_promote", "المصدر: يوتيوب")}). يعني الترويج بيعرّف الناس بقناتك، بس الأرقام دي مش هتقرّبك من شروط الربح.</p></div>
<h2>يوتيوب مناسب لمين؟</h2>
<ul>
<li>منتج محتاج شرح أو تجربة: أجهزة، أدوات، كورسات، عقارات.</li>
<li>حاجة الناس بتدوّر على مراجعتها قبل ما تشتريها.</li>
<li>عندك فيديو واضح وفيه كلام، مش صور متركّبة على أغنية.</li>
</ul>
<p>ولو عايز رسايل على الواتساب بسرعة وميزانيتك صغيرة، غالبًا <a href="/messages-ads/">إعلان الرسايل على فيسبوك وإنستجرام</a> هيكون بداية أحسن.</p>
<h2>الفيديو يبقى شكله إيه؟</h2>
<ul>
<li>قول أهم حاجة في أول 5 ثواني، قبل ما زرار التخطي يظهر.</li>
<li>اسم نشاطك أو منتجك يبان من الأول، عشان حتى اللي هيعدّي الإعلان يعرفك.</li>
<li>اطلب حاجة واحدة في الآخر: ادخل الموقع، أو احجز، أو اتصل.</li>
<li>اعمل نسخة بالعرض للفيديوهات العادية، ونسخة بالطول للشورتس.</li>
</ul>
""",
    "show_packages": True,
    "faqs": [
        {"q": "لازم يكون عندي قناة على يوتيوب؟", "a": "<p>الفيديو لازم يكون مرفوع على يوتيوب، فالأحسن يبقى عندك قناة باسم نشاطك، وعملها ببلاش. كده اللي يعجبه الإعلان يدخل يشوف باقي فيديوهاتك.</p>"},
        {"q": "ليه الفيديو مش ظاهر لما أجي أروّجه؟", "a": "<p>يوتيوب بيطلب الفيديو يكون علني أو «غير مدرج»، ومدته 10 ثواني على الأقل، وماشي مع سياسات إعلانات جوجل (" + src("yt_promo", "المصدر: يوتيوب") + "). لو الفيديو خاص أو أقصر من كده، مش هيظهر في الاختيارات.</p>"},
        {"q": "مشاهدات الإعلان بتبان تحت الفيديو؟", "a": "<p>أيوه، مشاهدات الإعلان بتدخل في العدد اللي ظاهر للناس تحت الفيديو (" + src("yt_views", "المصدر: جوجل") + "). بس ده رقم مشاهدات، مش دليل إن حد اشترى. بص على التكلفة والطلبات.</p>"},
        {"q": "ينفع الإعلان يظهر في مصر أو محافظتي بس؟", "a": "<p>أيوه، بنحدد مصر كلها أو محافظة أو مدينة معينة، وكمان السن والاهتمامات.</p>"},
        {"q": "ينفع أعلن على يوتيوب من غير فيزا؟", "a": "<p>أيوه. تحوّلنا الباقة بفودافون كاش أو إنستاباي أو تحويل بنكي، وإحنا نشحن الإعلان ونشغّله. <a href=\"/pay-without-visa/\">الدفع من غير فيزا</a></p>"},
        {"q": "إعلان يوتيوب ولا إعلان بحث جوجل؟", "a": "<p>لو الناس بتكتب اسم خدمتك وهي محتاجاها دلوقتي (صيانة، عيادة، شحن)، ابدأ بالبحث. لو منتجك الناس لسه ما تعرفوش ومحتاج شرح، يوتيوب أنسب. <a href=\"/google-ads/\">إعلانات جوجل</a></p>"},
    ],
    "related": ["gg", "video", "pkg"],
    "cta_t": "نعمل إعلانك على يوتيوب؟",
    "cta_d": "اكتب بيانات نشاطك ولينك الفيديو أو القناة، ونقولك النوع والباقة المناسبين.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز أعمل إعلان ممول على اليوتيوب. نشاطي: ",
})

PAGES.append({
    "slug": "ad-copy-examples", "goal": "رسايل على الواتساب", "crumb": "صيغة إعلان جاهزة", "article": True,
    "title": "نموذج إعلان جاهز مكتوب: 38 صيغة (توصيل طلبات، افتتاح، منتج)",
    "desc": "38 نموذج إعلان جاهز مكتوب بالمصري تنسخه وتعدّل عليه: توصيل طلبات، افتتاح محل أو صيدلية، ملابس، عطور، أكل بيتي، سوبر ماركت، وإعلان عن منتج قصير وسهل.",
    "h1": "نموذج إعلان جاهز مكتوب: صيغة إعلان ممول تنسخها وتعدّل عليها",
    "lead": "38 صيغة إعلان مكتوبة بالمصري وجاهزة للنسخ، من محل الملابس لإعلان المنتج. غيّر اللي بين القوسين [ ] ببياناتك إنت، واكتب بس اللي تقدر تنفذه. وفي آخر الصفحة برومبت يكتبلك إعلان منتجك بالذكاء الاصطناعي، وعبارات لأول سطر، وكلام ما تكتبهوش عشان الإعلان ما يترفضش.",
    "service": "كتابة وتصميم الإعلانات الممولة",
    "body": f"""
<nav class="jump" aria-label="اختار نشاطك">
<a href="#clothes">ملابس</a><a href="#opening">افتتاح محل جديد</a><a href="#delivery">توصيل طلبات</a><a href="#perfumes">عطور</a><a href="#flowers">ورد</a><a href="#accessories">إكسسوارات وفضة</a><a href="#food">مطعم وحلويات وأكل بيتي</a><a href="#supermarket">سوبر ماركت</a><a href="#detergents">منظفات</a><a href="#fish">سمك</a><a href="#mobiles">موبايلات</a><a href="#home-goods">أدوات منزلية</a><a href="#clinic">عيادة وكوافير</a><a href="#nursery">حضانة</a><a href="#course">كورسات</a><a href="#service">صيانة وتنضيف</a><a href="#travel">سياحة ورحلات</a><a href="#realestate">عقارات</a><a href="#product">إعلان عن منتج</a><a href="#ai">بالذكاء الاصطناعي</a><a href="#phrases">عبارات قصيرة</a>
</nav>
<h2 id="clothes">إعلان عن محل ملابس</h2>
<p>الزبون عايز يعرف المقاس والخامة والسعر قبل ما يبعت. كل ما تقول أكتر في الإعلان، الأسئلة اللي هتتكرر عليك أقل.</p>
{tpl("قطعة بسعر واضح",
     "[تيشيرت قطن] بـ [350] جنيه، ومقاسات من [L] لـ [3XL].",
     "قماش [تقيل ومش بيكش]، وفيه [6] ألوان.",
     "التوصيل لحد باب البيت، وعاين قبل ما تدفع.",
     "ابعتلنا المقاس واللون على الواتساب.")}
{tpl("تشكيلة جديدة",
     "تشكيلة [الشتا] نزلت، والأسعار من [250] جنيه.",
     "[جواكت وبلوفرات وجينز]، مقاسات من [S] لـ [XXL].",
     "تعالى شوفها في [العنوان]، أو اطلب ونوصّلك.",
     "كل صورة عليها رقم، ابعتلنا رقم القطعة اللي عجبتك.")}
{tpl("تصفية آخر الموسم",
     "أي [قطعتين] بـ [500] جنيه لحد يوم [الخميس].",
     "المقاسات الفاضلة: [M وL وXL].",
     "اللي يخلص مش بيرجع، لأن دي آخر كمية من الموسم ده.",
     "ابعتلنا على الواتساب نبعتلك صور اللي متاح في مقاسك.")}
<h2 id="opening">إعلان افتتاح محل جديد أو مطعم أو صيدلية</h2>
<p>في الافتتاح الأهم هو المكان والمعاد وسبب ييجي عشانه النهارده. واستهدف الناس القريبة من المحل بس.</p>
{tpl("دعوة للافتتاح",
     "[اسم المحل] بيفتح يوم [الخميس] الساعة [6] في [العنوان].",
     "أول [50] زبون ليهم [خصم 20%] على [أي حاجة في المحل].",
     "هتلاقي عندنا [ملابس حريمي وأطفال] من [150] جنيه.",
     "احفظ البوست عشان العنوان، وابعتلنا لو عايز اللوكيشن.")}
{tpl("افتتاح مطعم أو كافيه",
     "[اسم المكان] بيفتح يوم [الخميس] الساعة [5] في [العنوان].",
     "أول يوم: أي [قهوة] معاها [قطعة كيك] هدية لحد الساعة [9].",
     "المنيو من [45] جنيه، وفيه [قعدة للعائلات ومكان هادي للشغل].",
     "احفظ اللوكيشن، واحجز ترابيزتك على الواتساب.")}
{tpl("افتتاح صيدلية",
     "صيدلية [الاسم] فتحت في [العنوان]، جنب [مكان معروف في المنطقة].",
     "شغالين من [8 الصبح] لـ [2 بالليل]، والتوصيل للبيت في [المنطقة].",
     "أول أسبوع: خصم [10%] على [منتجات العناية بالبشرة والشعر].",
     "ابعتلنا على الواتساب نقولك المنتج اللي بتدوّر عليه موجود ولا لأ.")}
<p>في إعلان الصيدلية اتكلم عن المكان والمواعيد والتوصيل ومنتجات العناية، مش عن أدوية بروشتة، لأن ميتا مش بتسمح بإعلانها في مصر ({src("pharma")}).</p>
{tpl("افتتاح صالون حلاقة",
     "[اسم الصالون] فتح في [العنوان].",
     "قص الشعر والدقن بـ [100] جنيه، وأول أسبوع [تنضيف بشرة] هدية مع أي قصة.",
     "شغالين من [12 الضهر] لـ [12 بالليل]، والجمعة من [4] العصر.",
     "احجز معادك على الواتساب عشان ما تستناش.")}
<h2 id="delivery">إعلان توصيل طلبات ومشاوير</h2>
<p>اللي بيدوّر على توصيل عايز يعرف أربع حاجات: بتوصّلوا فين، والمشوار بكام، وبتشتغلوا لحد إمتى، والطلب بيوصل في قد إيه. اكتبهم في الإعلان، واستهدف المنطقة اللي بتغطيها بس.</p>
{tpl("توصيل طلبات ومشاوير في منطقتك",
     "توصيل طلبات ومشاوير جوه [المنصورة] من [9 الصبح] لـ [12 بالليل].",
     "المشوار جوه [المنطقة] بـ [30] جنيه، وبرّاها بنقولك السعر قبل ما نتحرك.",
     "بنجيبلك من [أي محل أو سوبر ماركت أو مطعم]، وبنوصّل [الورق والهدايا والطرود] كمان.",
     "ابعت على الواتساب: هنجيب منين، ونوصّل فين.")}
{tpl("توصيل للمنازل من محلك",
     "دلوقتي [اسم المحل] بيوصّل لحد البيت في [المعادي وحلوان].",
     "التوصيل بـ [20] جنيه، وببلاش للطلبات فوق [400] جنيه.",
     "اطلب قبل الساعة [10] بالليل، والطلب يوصلك في حوالي [ساعة].",
     "ابعت طلباتك على الواتساب، وادفع لما تستلم.")}
{tpl("شحن للمحافظات لأصحاب الصفحات",
     "بتبيع أونلاين ومحتاج حد يوصّل أوردراتك؟",
     "بنستلم الأوردر من عندك ونوصّله لـ [كل المحافظات] في [يومين لـ 4 أيام].",
     "الشحن من [60] جنيه حسب المحافظة، وبنحصّل تمن الأوردر ونحوّلهولك [كل أسبوع].",
     "ابعتلنا عدد أوردراتك في الأسبوع ومنين بتشحن، ونبعتلك الأسعار.")}
<p>بتبيع أونلاين وعايز تعرف التوصيل بياكل من مكسبك قد إيه؟ <a href="/sell-online/">حاسبة مكسب الأوردر بالدفع عند الاستلام</a></p>
<h2 id="perfumes">إعلان عن محل عطور</h2>
<p>محدش بيشم الريحة من الشاشة، فاوصفها بحاجة الناس عارفاها: فانيليا، قهوة، ورد، خشب.</p>
{tpl("عرض قطعتين",
     "أي عطرين [50 مللي] بـ [600] جنيه بدل [800].",
     "روايح [رجالي وحريمي]، وثباتها من [6 لـ 8] ساعات.",
     "مش عارف تختار؟ قولنا بتحب الهادي ولا التقيل ونرشحلك.",
     "اطلب على الواتساب، والدفع عند الاستلام.")}
{tpl("عينة الأول",
     "ريحة [فانيليا وخشب]، هادية في أولها وبتتقل بعد ساعة.",
     "خايف ما تعجبكش؟ خد عينة [5 مللي] بـ [90] جنيه قبل الإزازة الكبيرة.",
     "ولو عجبتك، تمن العينة بيتخصم من الأوردر.",
     "ابعت كلمة «عينة» على الواتساب.")}
<h2 id="flowers">إعلان عن محل ورد</h2>
<p>الورد بيتشرى لمناسبة، واللي بيطلبه غالبًا مستعجل. فابدأ بالمناسبة، وقول هتجهّزه في قد إيه، وبتوصّل لفين.</p>
{tpl("بوكيه بالطلب",
     "بوكيه [12 وردة حمرا] بـ [350] جنيه، ومعاه كارت بالاسم اللي تختاره.",
     "بنجهّزه في [ساعة]، وتختار لون الورق والشريطة.",
     "التوصيل [مدينة نصر ومصر الجديدة] بـ [40] جنيه، أو استلمه من [العنوان].",
     "ابعتلنا المناسبة والميزانية على الواتساب ونبعتلك صور.")}
{tpl("مناسبة قريبة",
     "[عيد الأم] قرّب، والطلبات بتتحجز بدري.",
     "بوكيهات من [200] لـ [900] جنيه، وعلب ورد وشوكولاتة من [450].",
     "احجز من دلوقتي وحدد معاد التوصيل اللي يناسبك.",
     "ابعت كلمة «ورد» على الواتساب نبعتلك الأشكال والأسعار.")}
<h2 id="accessories">إعلان محل إكسسوارات وفضة</h2>
<p>اللي بيشتري إكسسوار غالبًا بيشتري هدية، فقول السعر والتغليف والوقت اللي هتاخده القطعة.</p>
{tpl("هدية بالاسم",
     "[سلسلة فضة] بالاسم اللي تختاره بـ [450] جنيه.",
     "الحفر بياخد [يومين]، وعلبة الهدية معاها من غير زيادة.",
     "التوصيل [لكل المحافظات]، وشوف القطعة قبل ما تدفع.",
     "ابعتلنا الاسم وطريقة الكتابة على الواتساب.")}
<h2 id="food">إعلان مطعم أو حلويات</h2>
<p>اكتب الكمية تكفي كام فرد، ومناطق التوصيل، ومواعيد الطلب. دي أول تلات أسئلة بيتسألوا.</p>
{tpl("وجبة عائلية",
     "[فرختين مشويين] يكفوا [4] أفراد بـ [450] جنيه.",
     "معاهم [رز وسلطة وطحينة وعيش].",
     "بنوصّل [مدينة نصر ومصر الجديدة] في حوالي [45] دقيقة.",
     "الطلب على الواتساب من [12 الضهر] لـ [12 بالليل].")}
{tpl("تورتة بالطلب",
     "تورتة عيد ميلاد لـ [10] أفراد بـ [400] جنيه، بالاسم واللون اللي تختاره.",
     "الحشو: [شوكولاتة أو فواكه أو لوتس].",
     "احجز قبلها بـ [يومين]، والتوصيل جوه [المنصورة].",
     "ابعتلنا صورة الشكل اللي في دماغك ونقولك السعر.")}
{tpl("أكل بيتي",
     "محشي [كرنب وورق عنب] بـ [220] جنيه للكيلو، معمول في البيت.",
     "المنيو: [السبت محشي، والاتنين طواجن، والخميس رقاق].",
     "الحجز قبلها بيوم، والتوصيل [المعادي وحلوان].",
     "ابعتلنا الصنف والكمية على الواتساب.")}
<p>عندك مطعم؟ <a href="/restaurant-marketing/">أفكار عروض وخطة شهر وحاسبة مكسب للمطاعم والكافيهات</a></p>
<h2 id="supermarket">إعلان سوبر ماركت</h2>
{tpl("عروض آخر الأسبوع",
     "عروض [الجمعة والسبت] في [اسم المحل]، [العنوان]:",
     "[زيت لتر] بـ [75] بدل [85]. [رز 5 كيلو] بـ [140] بدل [155]. [جبنة بيضا] بـ [120] للكيلو.",
     "التوصيل ببلاش فوق [500] جنيه في [المنطقة].",
     "ابعتلنا الطلبات على الواتساب وتوصلك في [ساعة].")}
<p>عايز أفكار تجيب الزبون للمحل نفسه، مش للإعلان بس؟ <a href="/shop-marketing/">طرق جذب الزبائن للمحل والسوبر ماركت</a></p>
<h2 id="detergents">إعلان محل منظفات</h2>
{tpl("عرض المنظفات",
     "[مسحوق غسيل أوتوماتيك 4 كيلو] بـ [السعر] بدل [السعر القديم].",
     "و[سايل أطباق لتر + كلور لتر] بـ [السعر] مع بعض.",
     "التوصيل ببلاش في [المنطقة] للطلبات فوق [300] جنيه.",
     "ابعت طلباتك على الواتساب، والدفع عند الاستلام.")}
<h2 id="fish">إعلان محل سمك</h2>
{tpl("سمك طازة النهارده",
     "[بلطي] بـ [السعر] للكيلو، و[جمبري وسط] بـ [السعر] للكيلو.",
     "التنضيف علينا، والشوي أو القلي بـ [السعر] زيادة للكيلو.",
     "اطلب قبل الساعة [2] يوصلك على الغدا في [المنطقة].",
     "ابعتلنا النوع والكمية على الواتساب.")}
<h2 id="mobiles">إعلان محل موبايلات</h2>
<p>الزبون هنا بيقارن، فاكتب الموديل بالظبط والمساحة والضمان مين.</p>
{tpl("موبايل بضمان",
     "[موديل الموبايل، المساحة والرام] بـ [السعر] جنيه.",
     "جديد متبرشم، وضمان [سنة من الوكيل].",
     "معاه [جراب وسكرينة] لحد يوم [الجمعة]، وبنستبدل القديم بعد المعاينة.",
     "إحنا في [العنوان]. ابعتلنا اللون اللي عايزه نقولك متاح ولا لأ.")}
<h2 id="home-goods">إعلان أدوات منزلية ومفروشات</h2>
{tpl("طقم بضمان",
     "[طقم حلل 7 قطع] بـ [1,250] جنيه، وضمان [سنة].",
     "بينفع على [البوتاجاز والكهربا]، ومعاه [غطا إزاز لكل حلة].",
     "التوصيل [لكل المحافظات]، وافتح الكرتونة واتأكد قبل ما تدفع.",
     "ابعتلنا العنوان على الواتساب نأكد الأوردر.")}
{tpl("مشكلة وحلها",
     "الملاية بتطلع من على المرتبة كل ليلة؟",
     "دي [بأستك من كل الجوانب]، ومقاساتها [120 و160 و180].",
     "[قطن مخلوط]، وبـ [320] جنيه للطقم.",
     "ابعتلنا مقاس المرتبة واللون على الواتساب.")}
<h2 id="clinic">إعلان عيادة أو كوافير وصالون</h2>
<p>خلي الكلام عن الخدمة والمواعيد والسعر، من غير وعد بنتيجة علاج. وفي مصر فيه قانون بينظّم الإعلان عن الخدمات الصحية وبيطلب ترخيص ({src("health_law", "القانون 206 لسنة 2017")})، فراجع موقف عيادتك قبل ما تعلن. <a href="/clinic-marketing/#templates">نماذج أسنان وأطفال وافتتاح عيادة وعلاج طبيعي</a></p>
{tpl("حجز عيادة",
     "[تنضيف وتلميع الأسنان] بـ [400] جنيه لحد [آخر الشهر].",
     "العيادة في [العنوان]، والمواعيد من [2] لـ [10] مساءً.",
     "ابعتلنا اليوم اللي يناسبك على الواتساب ونأكدلك المعاد.")}
{tpl("عرض صالون",
     "[سشوار ومانيكير] بـ [250] جنيه من [الأحد] لـ [الأربع].",
     "الحجز قبلها بيوم عشان ما تستنيش.",
     "إحنا في [العنوان]، و[فيه مكان للعربيات].",
     "ابعتيلنا المعاد على الواتساب.")}
<h2 id="nursery">إعلان حضانة</h2>
<p>الأم عايزة تعرف السن والمواعيد والعدد في الفصل، وتشوف المكان قبل ما تقرر.</p>
{tpl("حضانة أطفال",
     "حضانة [الاسم] في [المنطقة] بتستقبل من سن [سنة ونص].",
     "من [8] الصبح لـ [4] العصر، والفصل [10] أطفال بس.",
     "الشهر بـ [1,200] جنيه شامل [الفطار والأنشطة].",
     "تعالي شوفي المكان بنفسك. احجزي معاد الزيارة على الواتساب.")}
<h2 id="course">إعلان كورس أو سنتر</h2>
{tpl("أول حصة تجربة",
     "كورس [إنجليزي للمبتدئين]: [8] حصص بـ [900] جنيه.",
     "المجموعة [10] طلاب بس، والمواعيد [الجمعة والسبت الساعة 5].",
     "أول حصة [ببلاش]، جرّب وبعدها قرر.",
     "ابعت كلمة «كورس» على الواتساب نبعتلك التفاصيل.")}
<h2 id="service">إعلان خدمة أو صيانة</h2>
{tpl("كشف في البيت",
     "[التكييف] بيسقّع بالعافية؟",
     "الكشف بـ [150] جنيه، وبيتخصم لو عملت الصيانة.",
     "بنغطي [الهرم وفيصل و6 أكتوبر]، والسعر بتعرفه قبل ما نبدأ.",
     "ابعتلنا العنوان ونوع الجهاز على الواتساب.")}
{tpl("شركة تنضيف",
     "تنضيف شقة [غرفتين وصالة] بـ [900] جنيه شامل [المواد والأدوات].",
     "فريق من [فردين]، والشغل بيخلص في حوالي [4] ساعات.",
     "بنغطي [التجمع ومدينة نصر]، وتدفع بعد ما تستلم.",
     "ابعتلنا المساحة والعنوان ونأكدلك المعاد.")}
<h2 id="travel">إعلان شركة سياحة أو رحلة</h2>
{tpl("رحلة بسعر واضح",
     "[دهب] 4 أيام و3 ليالي بـ [3,200] جنيه للفرد.",
     "شامل [الانتقالات والإقامة بالفطار ويوم سفاري].",
     "التحرك [الخميس 12 بالليل] من [المكان]، والأتوبيس [14] فرد.",
     "للحجز ابعت الاسم وعدد الأفراد على الواتساب.")}
<h2 id="realestate">إعلان عن شقة أو عقار</h2>
{tpl("شقة للبيع",
     "شقة [120] متر في [حدائق الأهرام]، الدور [الرابع] وفيه أسانسير.",
     "[3 غرف وريسبشن وحمامين]، التشطيب [سوبر لوكس].",
     "السعر [2.4] مليون، مقدم [30%] والباقي على [سنتين].",
     "ابعتلنا على الواتساب نبعتلك فيديو الشقة واللوكيشن.")}
<h2 id="product">إعلان عن منتج: نماذج قصيرة وسهلة</h2>
<p>أي منتج بيتكتب بنفس الترتيب: هو إيه وبيحل إيه، وبكام، وبيوصل إزاي، وطلب واحد في الآخر. ولو المنتج جديد على الناس، قول بيتستخدم إزاي قبل السعر.</p>
{tpl("منتج جديد",
     "[اسم المنتج] وصل. [بيعمل إيه في جملة واحدة].",
     "[ميزة تفرق مع الزبون] و[ميزة تانية]، وسعره [السعر] جنيه.",
     "متاح في [العنوان]، أو بالتوصيل لـ [المحافظات] في خلال [يومين].",
     "ابعت كلمة «[اسم المنتج]» على الواتساب نبعتلك فيديو ليه.")}
{tpl("إعلان قصير لستوري أو حالة واتساب",
     "[اسم المنتج] بـ [السعر] جنيه، والتوصيل لحد البيت في [المنطقة].",
     "ابعت «[اسم المنتج]» على الواتساب ونأكدلك الأوردر.")}
{tpl("منتج أكل أو منتج غذائي",
     "[عسل نحل] [نص كيلو] بـ [السعر] جنيه، من [منحل في الفيوم].",
     "تاريخ الإنتاج والصلاحية مكتوبين على كل [برطمان].",
     "التوصيل [القاهرة والجيزة] في [يومين]، والدفع عند الاستلام.",
     "ابعتلنا الكمية والعنوان على الواتساب.")}
{tpl("منتج عناية بالبشرة أو الشعر",
     "[كريم مرطب] للبشرة [الجافة]، [50] مللي بـ [السعر] جنيه.",
     "المكونات مكتوبة على العلبة: [المكونات الأساسية].",
     "التوصيل لكل المحافظات، وافتح الطرد قبل ما تدفع.",
     "عندك سؤال عن المنتج؟ ابعتلنا على الواتساب.")}
{tpl("منتج هاند ميد",
     "[شنطة كروشيه] معمولة بالإيد، والقطعة بتاخد [3] أيام.",
     "فيه [10] ألوان، والسعر [السعر] جنيه.",
     "بنعملها بالطلب، والتسليم في خلال [أسبوع].",
     "ابعتلنا صورة اللون اللي عاجبك على الواتساب.")}
{tpl("سكريبت فيديو منتج 15 ثانية",
     "أول 3 ثواني: [المشكلة] أو [المنتج وهو شغال]، من غير مقدمات.",
     "لحد الثانية 10: [المنتج وهو بيتستخدم] و[أهم ميزة فيه].",
     "آخر 5 ثواني: «[اسم المنتج] بـ [السعر]، ابعتلنا على الواتساب».",
     "اكتب السعر وطريقة الطلب على الشاشة كمان، لأن ناس كتير بتتفرج من غير صوت.")}
<h3>أفكار لإعلان منتج</h3>
<ul>
<li>المنتج وهو بيتستخدم، مش وهو في الكرتونة.</li>
<li>فتح الطرد زي ما الزبون هيستلمه بالظبط.</li>
<li>المنتج جنب حاجة معروفة زي الموبايل أو الإيد، عشان الحجم يبان.</li>
<li>سؤال بيتكرر عليك كل يوم، والرد عليه في الإعلان.</li>
<li>قبل وبعد لحاجة بتتشاف، زي بقعة اتشالت أو دولاب اتنظّم.</li>
<li>رسالة من زبون حقيقي، بعد ما تاخد إذنه وتخفي اسمه ورقمه.</li>
</ul>
<p>بتبيع منتجك أونلاين؟ <a href="/sell-online/">خطوات البيع من البيت وحاسبة مكسب الأوردر</a></p>
<h2 id="ai">إعلان لمنتج بالذكاء الاصطناعي: برومبت جاهز</h2>
<p>الذكاء الاصطناعي بيكتبلك مسودة في ثواني، بس على قد المعلومات اللي تديهاله. انسخ البرومبت ده، وغيّر اللي بين القوسين، وحطه في أي أداة كتابة بالذكاء الاصطناعي:</p>
{tpl("برومبت إعلان منتج",
     "اكتبلي 3 إعلانات قصيرة بالعامية المصرية لـ [اسم المنتج]، هتتنشر على [فيسبوك وإنستجرام].",
     "المنتج: [بيعمل إيه]. السعر: [السعر] جنيه. التوصيل: [لفين وفي قد إيه]. الدفع: [عند الاستلام].",
     "اللي بيشتريه: [مين وليه].",
     "كل إعلان من 3 لـ 5 سطور: أول سطر يشد، وبعدين الميزة والسعر والتوصيل، وفي الآخر طلب واحد إنه يبعت على الواتساب.",
     "ما تزوّدش أي ميزة أو وعد مش في كلامي، ومن غير إيموجي كتير.")}
<p>وبعد ما يكتب:</p>
<ul>
<li>راجع كل رقم ووعد بنفسك، لأنه ممكن يألّف ميزة مش في المنتج.</li>
<li>الصورة لازم تبقى المنتج الحقيقي. خلي الذكاء الاصطناعي يغيّر الخلفية بس، مش شكل المنتج أو حجمه، لأن القانون بيلزم المعلن يتجنب أي إيحاء غلط عن صفات المنتج أو حجمه أو النتيجة المتوقعة منه ({src("law181", "المادة 9 من قانون حماية المستهلك")}).</li>
<li>مدير إعلانات ميتا نفسه فيه أدوات ذكاء اصطناعي: بيعمل نسخ تانية من كلام إعلانك، وبيعمل خلفيات لصورة المنتج، وبيوسّع الصورة على مقاسات تانية زي الريلز ({src("meta_genai")}).</li>
</ul>
<h2 id="phrases">عبارات تسويقية لجذب الزبائن في أول سطر</h2>
<p>أول سطر هو اللي بيبان قبل «عرض المزيد». اختار واحدة تنفع نشاطك، وحط فيها رقم أو مكان أو يوم:</p>
<ul>
<li><b>السعر:</b> «[المنتج] بـ [السعر] جنيه بدل [السعر القديم]». «أي [3] قطع بـ [السعر]».</li>
<li><b>المشكلة:</b> «زهقت من [المشكلة]؟». «[المشكلة] كل يوم؟ جرّب [المنتج]».</li>
<li><b>المكان:</b> «لو ساكن في [المنطقة]، بنوصّلك في [ساعة]».</li>
<li><b>الاطمئنان:</b> «عاين الأوردر قبل ما تدفع». «المقاس مش مظبوط؟ بنبدّله».</li>
<li><b>الوقت:</b> «العرض لحد [الجمعة] الساعة [12] بالليل». وبلاش «لفترة محدودة» من غير تاريخ.</li>
<li><b>الاختيار:</b> «محتار بين [كذا] و[كذا]؟ قولنا هتستخدمه في إيه».</li>
</ul>
<h2>كلام ما تكتبهوش في الإعلان</h2>
<p>ميتا مش بتسمح بإعلان بيكلم حد عن صفة شخصية فيه: مرض، أو ظروفه المالية، أو سنه ({src("personal")}). اتكلم عن المنتج مش عن الشخص:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">بدل ما تكتب</th><th scope="col">اكتب</th></tr></thead>
<tbody>
<tr><td>«عندك سكر؟»</td><td>«جهاز قياس سكر بـ [السعر] ومعاه [50] شريط»</td></tr>
<tr><td>«عليك ديون ومش عارف تسدد؟»</td><td>«استشارة مالية لأصحاب المحلات الصغيرة»</td></tr>
<tr><td>«عديتي الأربعين وبشرتك تعبانة؟»</td><td>«كريم مرطب للبشرة الجافة»</td></tr>
<tr><td>«السعر على الخاص»</td><td>السعر نفسه، لأن إخفاءه <a href="/price-on-private/">مخالفة عليها غرامة</a></td></tr>
<tr><td>«مبيعات مضمونة»</td><td>اللي تقدر تنفذه: «استبدال في خلال [14] يوم»</td></tr>
</tbody></table></div>
<h2>راجع قبل ما تنشر</h2>
<ul>
<li>السعر مكتوب؟ ده إلزام بالقانون، وبيوفّر عليك اليوم كله رد على «بكام؟».</li>
<li>التوصيل لفين وبكام؟</li>
<li>طالب من الزبون حاجة واحدة بس؟</li>
<li>الصورة هي نفس المنتج اللي في الكلام، وعلى <a href="/ad-sizes/">المقاس الصح</a>؟</li>
<li>عملت نسختين بأول سطر مختلف؟ شغّلهم مع بعض، وسيب الأرقام تختار.</li>
</ul>
<p>كتبت الإعلان؟ الخطوة اللي بعدها: <a href="/how-to-make-ad/">طريقة عمل إعلان ممول خطوة بخطوة</a>، أو سيبنا <a href="/packages/">نصممه ونشغّله بدالك</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "ازاي أكتب بوست تسويقي للملابس؟", "a": "<p>ابدأ بالقطعة وسعرها، وبعدها المقاسات والخامة، وبعدها التوصيل والاستبدال، وفي الآخر طلب واحد: «ابعتلنا المقاس واللون». وحط صورة للقطعة وهي ملبوسة. النموذج جاهز فوق في <a href=\"#clothes\">إعلان محل ملابس</a>.</p>"},
        {"q": "ازاي أعلن عن منتج؟", "a": "<p>اكتب أربع حاجات بالترتيب: المنتج بيحل إيه، وسعره، وبيوصل إزاي، وطلب واحد زي «ابعت كلمة كذا على الواتساب». وصوّر المنتج وهو بيتستخدم مش وهو في الكرتونة. النماذج جاهزة فوق في <a href=\"#product\">إعلان عن منتج</a>، ومعاها إعلان قصير للستوري وسكريبت فيديو.</p>"},
        {"q": "ازاي أعمل إعلان من غير فلوس؟", "a": "<p>الإعلان الممول بفلوس، بس تقدر تبدأ ببلاش: انشر نفس الكلام على صفحتك وفي حالة الواتساب وجروبات منطقتك، وسجّل محلك على خرايط جوجل. ولما تحب توصل لناس ما يعرفوكش، موّل البوست اللي جاب أكتر رسايل. <a href=\"/shop-marketing/\">طرق جذب الزبائن ببلاش أو بمبلغ صغير</a></p>"},
        {"q": "ازاي أكتب إعلان توصيل طلبات؟", "a": "<p>اكتب المناطق اللي بتغطيها، وسعر المشوار أو التوصيل، ومواعيد الشغل، والطلب بيوصل في قد إيه. وفي الآخر قول للزبون يبعت إيه بالظبط، زي «هنجيب منين ونوصّل فين». النماذج جاهزة فوق في <a href=\"#delivery\">إعلان توصيل طلبات ومشاوير</a>، ولو هتعمله إعلان ممول استهدف المنطقة اللي بتغطيها بس.</p>"},
        {"q": "إيه أهم حاجة في إعلان افتتاح محل جديد؟", "a": "<p>العنوان بعلامة معروفة جنبه، ويوم وساعة الافتتاح، وسبب ييجي عشانه أول يوم أو أول أسبوع، زي خصم أو هدية لعدد محدد. واستهدف الناس اللي حوالين المحل بس. النماذج فوق في <a href=\"#opening\">إعلان افتتاح محل جديد</a>.</p>"},
        {"q": "الإعلان يبقى طويل ولا قصير؟", "a": "<p>من 3 لـ 5 سطور كفاية لأغلب المحلات. لو المنتج غالي أو محتاج شرح طوّل شوية، بس خلي أول سطرين يكفوا لوحدهم.</p>"},
        {"q": "أكتب بالعامية ولا بالفصحى؟", "a": "<p>لو زباينك في مصر، العامية أقرب لكلامهم. المهم تكتب زي ما بتشرح لزبون واقف قدامك، من غير كلام كبير زي «الأفضل على الإطلاق».</p>"},
        {"q": "ازاي أعمل إعلان لمنتج بالذكاء الاصطناعي؟", "a": "<p>اديله اسم المنتج وبيعمل إيه، والسعر، والتوصيل، ومين بيشتريه، واطلب 3 نسخ قصيرة بالعامية. بعدها صحّح بنفسك أي معلومة غلط، وشيل المبالغات، وخلي الصورة للمنتج الحقيقي. البرومبت جاهز فوق في <a href=\"#ai\">إعلان لمنتج بالذكاء الاصطناعي</a>.</p>"},
        {"q": "نفس الكلام ينفع لتيك توك؟", "a": "<p>في تيك توك الكلام بيتقال في الفيديو نفسه، فخد أول سطر وقوله في أول 3 ثواني، وسيب السعر وطريقة الطلب مكتوبين على الشاشة. <a href=\"/tiktok-ads/\">إعلان تيك توك المرتبط بالواتساب</a></p>"},
    ],
    "related": ["howto", "msg", "ind"],
    "cta_t": "الكلام جاهز؟ نصممه ونشغّله",
    "cta_d": "ابعتلنا بيانات نشاطك، ونعملك تصميم بسيط للإعلان ونشغّله على المنصة اللي تناسبك.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عندي كلام الإعلان وعايزكم تصمموه وتشغّلوه. نشاطي: ",
})

PAGES.append({
    "slug": "ad-account-restricted", "goal": "لسه مش عارف", "crumb": "الحساب الإعلاني المقيد", "article": True,
    "title": "الحساب الإعلاني مقيد أو معطل على فيسبوك: الأسباب والحل",
    "desc": "حل مشكلة تقييد الحساب الإعلاني على فيسبوك وإنستجرام: إزاي تعرف السبب، وخطوات طلب المراجعة من ميتا، وتعمل إيه لو الدفع اترفض، وغلطات بتزوّد المشكلة.",
    "h1": "الحساب الإعلاني مقيد أو معطل على فيسبوك؟ الأسباب والحل",
    "lead": "مش كل إعلان واقف معناه إن الحساب راح. اعرف الأول مشكلتك من أنهي نوع، وبعدها امشي على خطوات ميتا الرسمية اللي تحت، وابعد عن الحاجات اللي بتزوّد المشكلة.",
    "service": "إدارة إعلانات فيسبوك وإنستجرام على سياسات ميتا",
    "body": f"""
<h2>مشكلتك من أنهي نوع؟</h2>
<p>افتح مدير الإعلانات من الكمبيوتر واقرا الشريط اللي فوق. الرسالة اللي فيه بتقولك إنت في أنهي حالة:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">اللي ظاهرلك</th><th scope="col">معناه</th><th scope="col">الحل</th></tr></thead>
<tbody>
<tr><td>رسالة عن قيود الإعلان</td><td>الحساب <b>مقيد أو معطل</b>: مخالفة سياسات أو نشاط غريب</td><td><a href="#review">طلب مراجعة</a></td></tr>
<tr><td>دفعة فاشلة أو مبلغ مستحق</td><td>الكارت اترفض والإعلانات وقفت</td><td><a href="#payment">تدفع المستحق</a></td></tr>
<tr><td>زرار «إعادة تنشيط الحساب»</td><td>الحساب <b>مغلق</b>: حد قفله، أو اتقفل تلقائي للأمان</td><td>تنشّطه وتضيف طريقة دفع ({src("closed")})</td></tr>
<tr><td>إعلان واحد مرفوض والباقي شغال</td><td>المشكلة في الإعلان نفسه</td><td>تعدّله وتنشره تاني</td></tr>
</tbody></table></div>
<h2>أسباب تقييد الحساب الإعلاني</h2>
<p>دي الأسباب اللي ميتا كاتباها ({src("restrict")}):</p>
<ul>
<li>إعلان خالف السياسات مخالفة كبيرة، أو مخالفات صغيرة اتكررت.</li>
<li>شك إن الحساب أو الصفحة اتسرقوا.</li>
<li>المصادقة الثنائية مش متفعلة.</li>
<li>نشاط غير معتاد في الحساب، أو دفعات كتير فشلت، أو دفعة عليها اعتراض من البنك.</li>
<li>ارتباط الحساب بحسابات أو صفحات تانية مخالفة.</li>
</ul>
<p>والقيد ممكن يبقى على حافظة الأعمال (البيزنس مانجر)، أو الحساب الإعلاني، أو الصفحة، أو بروفايلك الشخصي. لو بروفايلك هو اللي متقيد، ممكن أدمن تاني في البيزنس يفضل يقدر يعلن.</p>
<h2 id="review">خطوات طلب مراجعة الحساب المقيد</h2>
<ol>
<li>من الكمبيوتر، افتح <a href="https://www.facebook.com/business-support-home" target="_blank" rel="noopener">الصفحة الرئيسية لدعم الأعمال من ميتا</a>.</li>
<li>من القايمة اختار «نظرة عامة على حالة الحساب»، ودوس على الحساب المتقيد.</li>
<li>شوف قسم «أمور يمكنك القيام بها». هتلاقي المطلوب منك: تأكيد هويتك، أو توثيق، أو تأمين الحساب، أو «طلب مراجعة».</li>
<li>كمّل الخطوات اللي بتظهرلك لحد الآخر.</li>
</ol>
<p>لازم تكون أدمن على الحساب عشان الزرار يظهرلك. والمراجعة بتخلص غالبًا في 48 ساعة، وأوقات بتاخد أكتر ({src("appeal")}). وخلي بالك من تلات حاجات:</p>
<ul>
<li>عدد مرات طلب المراجعة محدود. امسح الإعلان المخالف وصلّح السبب <b>قبل</b> ما تبعت، مش بعد.</li>
<li>لو الحساب رجع، الإعلانات القديمة مش بتشتغل لوحدها. شغّلها تاني من مدير الإعلانات.</li>
<li>ما تأجلش. لو الحساب اتعطل بسبب السياسات وعدّى 6 شهور من غير ما يتأهل للرجوع، مش هيرجع بعدها، والرصيد المدفوع مقدمًا ممكن يضيع ({src("fixacc")}).</li>
</ul>
<h2 id="payment">لو المشكلة في الدفع</h2>
<p>لما الكارت يترفض، ميتا بتوقف الإعلانات وبتعطّل الحساب لحد ما تدفع المستحق ({src("payfail")}). ودي أسهل حالة:</p>
<ol>
<li>افتح «الفوترة وعمليات الدفع»، واختار الحساب الإعلاني.</li>
<li>دوس «طرق الدفع»، وبعدها «دفع الآن».</li>
<li>اختار كارت شغال أو ضيف واحد جديد. لازم يكون متفعّل عليه الشراء أونلاين، ومش منتهي، وفيه رصيد يكفي.</li>
</ol>
<p>أول ما المبلغ يتدفع، الإعلانات الشغالة بترجع. وضيف كارت احتياطي عشان الموضوع ما يتكررش. مش معاك كارت بيقبل؟ <a href="/pay-without-visa/">ادفع إعلاناتك بفودافون كاش أو إنستاباي</a>.</p>
<h2>حاجات بلاش تعملها</h2>
<ul>
<li><b>تفتح حساب جديد وتنزّل نفس الإعلانات.</b> ميتا بتعتبره تهرّب من القرار، وممكن القيد يوصل للصفحة والبيزنس كمان ({src("evade")}).</li>
<li><b>تدي الباسورد أو فلوس لحد بيقول «بفك التقييد».</b> القرار عند ميتا بس، وإنت كده بتخاطر بالصفحة نفسها.</li>
<li><b>تبعت نفس الطلب كذا مرة</b> من غير ما تغيّر حاجة في الإعلان أو الحساب.</li>
</ul>
<h2>إزاي تقلل فرصة التقييد تاني؟</h2>
<ul>
<li>فعّل المصادقة الثنائية لكل الناس اللي على الحساب.</li>
<li>ضيف أدمن تاني تثق فيه، عشان الشغل ما يقفش لو بروفايلك اتقيد.</li>
<li>اتكلم في الإعلان عن المنتج، مش عن مرض أو ظروف اللي بيقرا. <a href="/ad-copy-examples/">أمثلة على الكلام المسموح والمرفوض</a></li>
<li>خلي لينك الإعلان يفتح على نفس المنتج والسعر اللي في الإعلان.</li>
<li>لو الإعلان اترفض مرة، اقرا السبب وعدّله. ما تنشروش زي ما هو تاني.</li>
</ul>
<h2>إحنا نقدر نساعدك في إيه؟</h2>
<p>مش هنقولك هنفكلك التقييد، لأن ده قرار ميتا لوحدها. اللي بنعمله إننا نكتب ونصمم إعلاناتك بشكل يمشي مع السياسات من الأول، وندير الحملة لما حسابك يبقى شغال. ولو مش عايز شغلك يقف لحد ما المراجعة تخلص، ممكن تبدأ على <a href="/tiktok-ads/">تيك توك</a> أو <a href="/google-ads/">جوجل</a>.</p>
""",
    "show_packages": False,
    "faqs": [
        {"q": "الحساب الإعلاني المقيد بيرجع بعد قد إيه؟", "a": "<p>ميتا بتقول إن المراجعة بتخلص غالبًا في 48 ساعة، وأوقات بتاخد أكتر. مفيش حد يقدر يحددلك معاد مضمون.</p>"},
        {"q": "إيه الفرق بين حساب معطل وحساب مغلق؟", "a": "<p>المعطل ميتا هي اللي وقّفته بسبب السياسات، ومحتاج طلب مراجعة. المغلق إنت أو حد معاه صلاحية قفله، أو اتقفل تلقائي للأمان، وبيرجع من زرار «إعادة تنشيط الحساب» في مدير الإعلانات.</p>"},
        {"q": "ينفع أفتح حساب إعلاني جديد؟", "a": "<p>لو الحساب اتقفل عشان غيّرت العملة أو التوقيت، أيوه، لازم حساب جديد. لو اتعطل بسبب مخالفة، لأ. ابدأ بطلب المراجعة، لأن فتح حساب جديد بنفس الإعلانات ممكن يتحسب تهرّب من القرار.</p>"},
        {"q": "الحساب اتقيد وأنا ما عملتش حاجة، أعمل إيه؟", "a": "<p>راجع مين معاه صلاحية على البيزنس والصفحة وشيل أي حد مش عارفه، وغيّر الباسورد، وفعّل المصادقة الثنائية، وبعدها اطلب المراجعة. ساعات السبب بيبقى دخول غريب على الحساب مش الإعلان.</p>"},
        {"q": "ليه ميتا محددالي صرف يومي قليل؟", "a": "<p>ميتا ممكن تحط حد مؤقت للصرف اليومي لحد ما تتأكد إنك ماشي على السياسات وبتدفع بانتظام. كمّل إعلاناتك عادي وادفع في معادها. ولو الحد مضايقك، راجع حالة الحساب من صفحة دعم الأعمال.</p>"},
    ],
    "related": ["howto", "copy", "pay"],
    "cta_t": "عايز إعلانات ماشية على السياسات؟",
    "cta_d": "ابعتلنا نشاطك ولينك صفحتك، وقولنا حصل إيه في الحساب، ونقولك تبدأ منين.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عندي مشكلة في الحساب الإعلاني وعايز أعرف أبدأ منين. نشاطي: ",
})

PAGES.append({
    "slug": "ad-sizes", "goal": "لسه مش عارف", "crumb": "مقاسات البوستات والإعلانات", "article": True,
    "title": "مقاس بوست فيسبوك وإنستجرام 2026: الجدول وأداة تظبّط الصورة",
    "desc": "مقاسات السوشيال ميديا 2026 من مصادرها الرسمية: بوست، ستوري، ريلز، غلاف فيسبوك، تيك توك ويوتيوب. ومعاها أداة مجانية تغيّر مقاس صورتك وتنزّلها من الموبايل.",
    "h1": "مقاس بوست فيسبوك وإنستجرام 2026، وكل مقاسات السوشيال ميديا",
    "lead": "المختصر: البوست 1080 × 1350، والستوري والريلز 1080 × 1920، وغلاف الصفحة 851 × 315 بكسل. تحت الجدول كامل، وأداة تظبّط صورتك على أي مقاس فيهم وتنزّلها.",
    "service": "تصميم إعلانات السوشيال ميديا",
    "ghost": {"href": "#table", "t": "الجدول كامل"},
    "body": f"""
<h2>ظبّط صورتك على المقاس من موبايلك</h2>
<p>اختار الصورة، واختار هتنزّلها فين، ونزّلها جاهزة للنشر. مجانًا ومن غير تسجيل.</p>
{resizer()}
<h2 id="table">جدول مقاسات السوشيال ميديا 2026</h2>
<p>الرقم اللي على الشمال هو العرض، واللي على اليمين هو الارتفاع.</p>
<div class="tbl-wrap"><table class="tbl tbl-cmp">
<thead><tr><th scope="col">المكان</th><th scope="col">المقاس بالبكسل</th><th scope="col">النسبة</th></tr></thead>
<tbody>
<tr><th scope="row">بوست فيسبوك بالطول</th><td>1080 × 1350</td><td>4:5</td></tr>
<tr><th scope="row">بوست إنستجرام بالطول</th><td>1080 × 1350 أو 1080 × 1440</td><td>4:5 أو 3:4</td></tr>
<tr><th scope="row">بوست مربع</th><td>1080 × 1080</td><td>1:1</td></tr>
<tr><th scope="row">ستوري فيسبوك وإنستجرام وواتساب</th><td>1080 × 1920</td><td>9:16</td></tr>
<tr><th scope="row">ريلز فيسبوك وإنستجرام</th><td>1080 × 1920</td><td>9:16</td></tr>
<tr><th scope="row">إعلان بكذا صورة (كاروسيل)</th><td>1080 × 1080 لكل صورة</td><td>1:1</td></tr>
<tr><th scope="row">غلاف صفحة فيسبوك</th><td>851 × 315</td><td>2.7:1</td></tr>
<tr><th scope="row">صورة بروفايل الصفحة</th><td>320 × 320</td><td>1:1 وبتتقص دايرة</td></tr>
<tr><th scope="row">فيديو تيك توك</th><td>1080 × 1920</td><td>9:16</td></tr>
<tr><th scope="row">فيديو يوتيوب</th><td>1920 × 1080</td><td>16:9</td></tr>
<tr><th scope="row">يوتيوب شورتس</th><td>1080 × 1920</td><td>9:16</td></tr>
<tr><th scope="row">الصورة المصغرة ليوتيوب</th><td>1280 × 720</td><td>16:9</td></tr>
</tbody></table></div>
<p>المصادر: ميتا ({src("size_feed", "الفيد")} و{src("size_story", "الستوري")} و{src("size_carousel", "الكاروسيل")})، و{src("size_ig", "مساعدة إنستجرام")}، و{src("size_cover", "مساعدة فيسبوك")} للغلاف والبروفايل، و{src("tt_specs", "تيك توك")}، و{src("size_yt", "جوجل")} ليوتيوب.</p>
<h2 id="sheet">نزّل جدول المقاسات صورة أو PDF</h2>
<p>احتفظ بيه على موبايلك أو ابعته للمصمم. والصورة نفسها معمولة بمقاس البوست 1080 × 1350.</p>
<figure class="sheet"><img src="/assets/img/guides/social-media-sizes-2026.jpg" width="1080" height="1350" alt="جدول مقاسات السوشيال ميديا 2026 بالبكسل: بوست فيسبوك وإنستجرام وستوري وريلز وغلاف الصفحة ويوتيوب" loading="lazy" decoding="async" data-save></figure>
<p class="more"><a href="/assets/img/guides/social-media-sizes-2026.jpg" download>نزّله صورة</a><a href="/assets/img/guides/social-media-sizes-2026.pdf" download>نزّله PDF</a></p>
<h2>مقاس بوست فيسبوك: ليه 1080 × 1350 بالذات؟</h2>
<p>لأن نسبته 4:5، ودي النسبة اللي ميتا بتوصي بيها لإعلان الصورة في الفيد. البوست الطويل بياخد مساحة من شاشة الموبايل أكبر بكتير من البوست العريض.</p>
<p>ميتا كاتبة في دليلها 1440 × 1800، وهي نفس النسبة بدقة أعلى. لو بتصمم على 1080 × 1350 كمّل عليه عادي، لأن أقل عرض مقبول لإعلان الفيد 600 بكسل. وخلي بالك من دول:</p>
<ul>
<li><b>نوع الملف:</b> JPG أو PNG. ولو التصميم فيه كلام كتير أو لوجو، PNG بيطلع أوضح.</li>
<li><b>حجم الملف:</b> لحد 30 ميجا في الإعلان.</li>
<li><b>الكلام فوق الصورة:</b> من 50 لـ 150 حرف، والعنوان 27 حرف، عشان ما يتقصش على الموبايل.</li>
</ul>
<h2 id="story">مقاس الستوري والريلز، والمساحة اللي تسيبها فاضية</h2>
<p>المقاس سهل: 1080 × 1920. الغلطة المشهورة إن السعر أو اللوجو بيستخبى ورا اسم الصفحة أو زرار الإعلان. ميتا بتنصح تسيب 14% من فوق و35% من تحت و6% من كل جنب من غير أي كلام ({src("size_story", "المصدر: ميتا")}).</p>
{safe_area()}
<h2 id="cover">مقاس غلاف فيسبوك للموبايل والكمبيوتر</h2>
<p>صمّمه 851 × 315 بكسل واحفظه JPG أقل من 100 كيلو، لأن ده المقاس اللي بيفتح أسرع. بس نفس الصورة بتتعرض بشكلين: على الكمبيوتر بنسبة 16:9، وعلى الموبايل 2.4:1. وصورة البروفايل بتغطي جزء من الناحية الشمال ({src("size_cover", "المصدر: فيسبوك")}).</p>
<p>عشان كده حط اسم النشاط والعرض في النص، وسيب الأطراف للخلفية بس. وبعد ما ترفعه، افتح الصفحة من موبايلك ومن كمبيوتر واتأكد إن مفيش كلام اتقص.</p>
<h2 id="cm">المقاس بالسنتيمتر وعلى الفوتوشوب</h2>
<p>الشاشات بتشتغل بالبكسل. في فوتوشوب اعمل ملف جديد، واختار الوحدة Pixels، واكتب 1080 في العرض و1350 في الارتفاع، والدقة 72، والألوان RGB.</p>
<p>لو حد طلبه منك بالسنتيمتر، دي الأرقام على دقة 72:</p>
<ul>
<li>بوست 1080 × 1350 يعني 38.1 × 47.6 سم.</li>
<li>بوست مربع 1080 × 1080 يعني 38.1 × 38.1 سم.</li>
<li>ستوري أو ريلز 1080 × 1920 يعني 38.1 × 67.7 سم.</li>
<li>غلاف فيسبوك 851 × 315 يعني 30 × 11.1 سم.</li>
</ul>
<p>الأرقام دي للشاشة. لو هتطبع التصميم فلاير أو بانر، اعمله من الأول بمقاس الورق ودقة 300.</p>
<h2>الصورة بتطلع مغبّشة بعد النشر؟</h2>
<ul>
<li><b>الصورة صغيرة من الأصل.</b> أي حاجة عرضها أقل من 1080 بكسل بتتمط. صوّرها تاني أو هات النسخة الأصلية من المصمم.</li>
<li><b>اتبعتت على الواتساب كصورة.</b> الواتساب بيضغطها. خلي المصمم يبعتها «مستند».</li>
<li><b>أكبر من اللازم على إنستجرام.</b> إنستجرام بيصغّر أي صورة عرضها فوق 1080 بكسل، فصمّمها 1080 من الأول ({src("size_ig", "المصدر: إنستجرام")}).</li>
<li><b>كلام صغير أوي.</b> اقرا التصميم وهو في حجم صورة الكف. لو مش مقروء، كبّر الكلام وقلّله.</li>
</ul>
<h2>نسختين يكفوا أغلب الأماكن</h2>
<p>مش محتاج تصميم لكل مكان. اعمل نسخة 1080 × 1350 للبوست والفيد، ونسخة 1080 × 1920 للستوري والريلز وتيك توك. ومن مدير الإعلانات تقدر تحط لكل مكان النسخة بتاعته في نفس الإعلان. <a href="/how-to-make-ad/">طريقة عمل الإعلان خطوة بخطوة</a></p>
<p>والكلام اللي على التصميم؟ خد واحد من <a href="/ad-copy-examples/">نماذج الإعلانات الجاهزة</a> وعدّل عليه. وفي <a href="/packages/">باقات الإعلانات</a> التصميم البسيط داخل السعر.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "مقاس بوست فيسبوك 2026 كام؟", "a": "<p>1080 × 1350 بكسل للبوست الطويل (نسبة 4:5)، أو 1080 × 1080 للمربع. وميتا في دليل الإعلانات بتوصي بـ 1440 × 1800، ودي نفس نسبة 4:5 بدقة أعلى.</p>"},
        {"q": "مقاس بوست إنستجرام 2026 كام؟", "a": "<p>العرض 1080 بكسل، والارتفاع من 566 لحد 1440. يعني 1080 × 1080 و1080 × 1350 و1080 × 1440 كلهم بينزلوا من غير ما يتقص منهم حاجة.</p>"},
        {"q": "مقاس ستوري الواتساب والإنستجرام نفس بعض؟", "a": "<p>أيوه، الاتنين بالطول الكامل للشاشة: 1080 × 1920 بكسل (9:16). وسيب الكلام بعيد عن أعلى الشاشة وآخرها.</p>"},
        {"q": "إزاي أغيّر مقاس الصورة من غير ما تتقص؟", "a": "<p>في <a href=\"#tool\">الأداة اللي فوق</a> اختار «الصورة كاملة من غير قص». الصورة بتتحط في النص، والمساحة الفاضية بتتملي بخلفية هادية من ألوان الصورة نفسها.</p>"},
        {"q": "مقاس فيديو الريلز وتيك توك كام؟", "a": "<p>الاتنين بالطول 9:16، يعني 1080 × 1920 بكسل. وتيك توك بيقبل الإعلان الطولي من 540 × 960 وطالع، لحد 10 دقايق و500 ميجا (" + src("tt_specs", "المصدر: تيك توك") + ").</p>"},
        {"q": "بتعملوا التصميم بالمقاسات دي؟", "a": "<p>أيوه. كل باقة فيها تصميم بسيط للإعلان (بوست أو ستوري) بالمقاس المناسب. الفيديو والتصوير الاحترافي بنعملهم بسعر لوحده. <a href=\"/packages/\">تفاصيل الباقات</a></p>"},
    ],
    "related": ["copy", "howto", "pkg"],
    "cta_t": "عايز التصميم والإعلان يتعملوا بدالك؟",
    "cta_d": "ابعتلنا نشاطك ولينك الصفحة، ونعمل تصميم بسيط للإعلان ونشغّله على المنصة اللي تناسبك.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز تصميم إعلان وتشغيله. نشاطي: ",
})

PAGES.append({
    "slug": "restaurant-marketing", "goal": "رسايل على الواتساب", "crumb": "تسويق المطاعم", "article": True,
    "title": "تسويق مطعم أو كافيه: أفكار وعروض وخطة تزوّد المبيعات",
    "desc": "أفكار تسويقية للمطاعم والكافيهات في مصر: عروض بتكسّب، وإعلان للناس القريبة منك، وطلبات على الواتساب، وخطة شهر. ومعاها حاسبة تقولك العرض بيكسّبك ولا بيخسّرك.",
    "h1": "تسويق مطعم أو كافيه في مصر: أفكار وعروض وخطة شهر",
    "lead": "أفكار مكتوبة لمطعم في مصر، بالتوصيل والواتساب والمواسم بتاعتنا. ومعاها حاسبة تحسب أي عرض قبل ما تنزّله، عشان ما تزوّدش الأوردرات وتنقّص مكسبك.",
    "service": "تسويق وإعلانات المطاعم والكافيهات",
    "ghost": {"href": "#offer", "t": "احسب عرضك الأول"},
    "body": f"""
<h2>ابدأ بالحاجات اللي ببلاش</h2>
<p>قبل ما تدفع في إعلان، خلي اللي بيدوّر عليك يلاقيك ويعرف يطلب منك:</p>
<ul>
<li><b>خرايط جوجل:</b> سجّل المطعم في «الملف التجاري على جوجل»، وحط المنيو بالأسعار والصور ومواعيد العمل ومواعيد التوصيل، ورد على التقييمات. التسجيل مجاني، وجوجل عاملة {src("gbp_rest", "دليل للمطاعم خطوة بخطوة")}.</li>
<li><b>المنيو بالأسعار:</b> ثبّته أول بوست في الصفحة وحطه على الواتساب. بلاش «ابعتلنا للأسعار»، لأن إعلان السعر <a href="/price-on-private/">إلزام بالقانون</a>، وبيوفّر عليك رسايل كتير.</li>
<li><b>رقم واتساب واحد للطلبات</b> وعليه ردود جاهزة: المنيو، ومناطق التوصيل، والوقت، وطريقة الدفع.</li>
<li><b>صور من عندك:</b> صوّر الطبق اللي بيطلع للزبون فعلًا، في نور النهار جنب شباك. صورة من النت بتبيع مرة واحدة بس.</li>
</ul>
<h2>العرض ده بيكسّبك ولا بيخسّرك؟</h2>
<p>خصم 20% شكله صغير، بس ممكن ياخد نص مكسبك. اكتب أرقام الطبق اللي هتعمل عليه العرض:</p>
{offer_calc()}
<p>لو الرقم الأخير كبير على مطبخك، غيّر شكل العرض بدل ما تكبّر الخصم. الأفكار اللي تحت بتزوّد الفاتورة من غير ما تنزّل السعر.</p>
<h2>أفكار عروض للمطاعم والكافيهات</h2>
<ul>
<li><b>وجبة بعدد الأفراد:</b> «تكفي 2» أو «تكفي 4» بسعر واحد. الفاتورة بتكبر، والزبون بيرتاح من الحيرة.</li>
<li><b>إضافة بمبلغ صغير:</b> بطاطس ومشروب بـ [35] جنيه زيادة على أي ساندويتش.</li>
<li><b>عرض الساعات الهادية:</b> من 3 لـ 6 العصر بس. بتشغّل المطبخ وهو فاضي من غير ما تخصم على زباين الزحمة.</li>
<li><b>يوم ثابت في الأسبوع:</b> «الحد برجر» أو «الأربع حواوشي»، لحد ما الناس تحفظه.</li>
<li><b>توصيل ببلاش فوق مبلغ معين:</b> حط الحد أعلى من متوسط فاتورتك بشوية، فالزبون يزوّد صنف عشان يوصله.</li>
<li><b>العاشر علينا:</b> للكافيهات بالذات. القهوة رقم 10 ببلاش بترجّع الزبون 9 مرات قبلها.</li>
<li><b>طبق لفترة:</b> صنف جديد بتاريخ بداية ونهاية مكتوبين. بتجرّبه قبل ما تثبّته في المنيو.</li>
<li><b>المواسم:</b> عزومات رمضان بالحجز، والسحور، وتورت النجاح وأعياد الميلاد، وليالي الماتشات.</li>
</ul>
<h2>إعلان ممول لمطعم: تظبّطه إزاي؟</h2>
<ol>
<li><b>المكان قبل أي حاجة.</b> حدد مسافة حوالين المطعم أو مناطق التوصيل بس. اللي يشوف الإعلان ومش هتعرف توصّله، فلوسه ضاعت.</li>
<li><b>الهدف حسب شغلك.</b> توصيل؟ <a href="/messages-ads/">إعلان رسايل على الواتساب</a>. أكل في المكان؟ إعلان يوصل لأكبر عدد من الناس القريبة ومعاه اللوكيشن.</li>
<li><b>فيديو من 10 لـ 15 ثانية.</b> الأكل وهو بيتحضر: التقطيع، والجبنة وهي بتسيح، والدخان طالع. والسعر مكتوب على الشاشة.</li>
<li><b>طبق واحد في الإعلان.</b> المنيو كله في إعلان واحد بيتوّه. اختار الطبق اللي الزباين بترجع تطلبه.</li>
<li><b>شغّله وحد فاضي يرد.</b> الجعان مش هيستنى نص ساعة، هيطلب من غيرك.</li>
</ol>
<p>والكلام جاهز في <a href="/ad-copy-examples/#food">نماذج إعلانات المطاعم والحلويات</a>: وجبة عائلية، وتورتة بالطلب، وأكل بيتي، و<a href="/ad-copy-examples/#opening">افتتاح مطعم أو كافيه</a>.</p>
<h2 id="plan">خطة تسويق مطعم لمدة شهر</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">الأسبوع</th><th scope="col">تعمل إيه</th><th scope="col">تقيس إيه</th></tr></thead>
<tbody>
<tr><td><b>الأول</b></td><td>خرايط جوجل والمنيو والردود الجاهزة. صوّر 10 أطباق، واحسب تكلفة أهم 5.</td><td>مكسبك في كل طبق</td></tr>
<tr><td><b>التاني</b></td><td>إعلانين لطبقين مختلفين بنفس الميزانية، في مناطق التوصيل بس.</td><td>الأوردر وقف عليك بكام في كل إعلان</td></tr>
<tr><td><b>التالت</b></td><td>وقّف الأضعف وكبّر الأقوى، وجرّب عرض الساعات الهادية.</td><td>أوردرات الساعات الهادية قبل العرض وبعده</td></tr>
<tr><td><b>الرابع</b></td><td>ابعت للي طلبوا الشهر ده صنف جديد أو عرض يوم الأسبوع.</td><td>كام واحد طلب مرة تانية</td></tr>
</tbody></table></div>
<h2>إزاي تعرف إن الإعلان جاب أوردرات؟</h2>
<p>حط كلمة سر في الإعلان: «قول كلمة شتا وخد مشروب». كل ما حد يقولها علّم عليها، وآخر الأسبوع اقسم اللي اتصرف على عدد الأوردرات اللي جت بالكلمة.</p>
<div class="callout"><p><b>مثال للتوضيح:</b> صرفت 2,000 جنيه وجالك 50 أوردر بالكلمة، يبقى الأوردر واقف عليك بـ 40 جنيه إعلان. لو مكسبك في الأوردر بعد الخامات والتوصيل 90 جنيه، فاضلك 50. ولما نفس الزبون يطلب المرة الجاية، المكسب كله ليك.</p></div>
<h2>عبارات تسويقية للمطاعم</h2>
<p>الجملة الحلوة تخلي اللي بيقرا يحس بالطعم، أو يعرف هياكل إيه وبكام:</p>
<ul>
<li>«الفراخ على الفحم قدامك، والعيش طالع من الفرن.»</li>
<li>«طبق يكفي اتنين بـ [180] جنيه.»</li>
<li>«جعان دلوقتي؟ الطلب بيوصل [مدينة نصر] في [45] دقيقة.»</li>
<li>«طبيخ بيتي، والحلة بتتحط على النار كل يوم الصبح.»</li>
<li>«أول مرة عندنا؟ ابدأ بـ [الكريب المشكل].»</li>
<li>«[20] طبق بس من [الفتة] كل يوم جمعة، واللي يحجز يلحق.»</li>
<li>«قهوة مظبوطة، ومكان هادي تعرف تشتغل فيه.»</li>
</ul>
<p>واكتب اللي بيحصل فعلًا. لو مفيش فحم ما تقولش فحم، لأن الزبون بيعرف من أول لقمة.</p>
<h2>شركة تسويق مطاعم ولا تعمله بنفسك؟</h2>
<p>لو عندك وقت وحد بيعرف يصوّر ويرد، الخطة اللي فوق تمشي بيها لوحدك. ولو الإعلان محتاج حد يتابعه كل يوم وإنت في المطبخ، ده شغلنا: بنصمم الإعلان ونشغّله على فيسبوك وإنستجرام وتيك توك وجوجل، ونعدّل عليه، وتستلم تقرير بالصرف والنتايج، بـ <a href="/packages/">باقات من 5,000 جنيه في الأسبوع</a>. وFreshii Egypt واحد من <a href="/work/">البراندات اللي اشتغلنا معاها</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "إزاي أزوّد مبيعات المطعم من غير ما أنزّل الأسعار؟", "a": "<p>كبّر الفاتورة بدل ما تخصم: وجبة بعدد الأفراد، وإضافة بمبلغ صغير، وتوصيل ببلاش فوق حد معين. وشغّل الساعات الهادية بعرض ليها لوحدها. و<a href=\"#offer\">احسب أي عرض</a> قبل ما تنزّله.</p>"},
        {"q": "إعلان المطعم يبدأ بميزانية كام؟", "a": "<p>باقاتنا من 5,000 جنيه في الأسبوع، منهم 4,167 بتتصرف على الإعلان نفسه. لو ميزانيتك أقل، روّج فيديو لطبق واحد بنفسك في منطقتك بس. <a href=\"/how-to-make-ad/\">الشرح خطوة بخطوة</a></p>"},
        {"q": "أنهي أحسن للمطعم: فيسبوك ولا تيك توك ولا جوجل؟", "a": "<p>فيسبوك وإنستجرام لطلبات التوصيل على الواتساب. تيك توك لو بتعرف تطلّع فيديو يجوّع. وجوجل للي بيكتب «مطعم قريب مني». في أول شهر ابدأ بمنصة واحدة عشان الميزانية ما تتفرقش.</p>"},
        {"q": "إيه أحسن جملة تسويقية لمطعم؟", "a": "<p>اللي فيها الطبق والسعر والمكان: «[فرخة مشوية ورز] بـ [220] جنيه، والتوصيل [فيصل والهرم]». دي بتبيع أكتر من «أشهى المأكولات».</p>"},
        {"q": "أشتغل مع تطبيقات التوصيل ولا على الواتساب؟", "a": "<p>التطبيق بيوصّلك لناس جديدة، بس بياخد نسبة من كل أوردر. الواتساب مكسبه ليك كله، بس محتاج إعلان وحد يرد. لو شغال بالاتنين، احسب عرض التطبيق بعد النسبة بتاعته مش قبلها.</p>"},
        {"q": "إعلان افتتاح مطعم أكتب فيه إيه؟", "a": "<p>العنوان، ويوم وساعة الافتتاح، وسبب حد ييجي عشانه في اليوم ده. ووجّهه للناس القريبة بس. <a href=\"/ad-copy-examples/#opening\">نموذج إعلان افتتاح جاهز</a></p>"},
    ],
    "related": ["copy", "msg", "pkg"],
    "cta_t": "عايز أوردرات أكتر لمطعمك؟",
    "cta_d": "ابعتلنا اسم المطعم ومناطق التوصيل ولينك الصفحة، ونقولك نبدأ بأنهي طبق وأنهي باقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلانات لمطعم / كافيه. الاسم ومناطق التوصيل: ",
})

PAGES.append({
    "slug": "price-on-private", "goal": "رسايل على الواتساب", "crumb": "السعر على الخاص", "article": True,
    "title": "السعر على الخاص: الغرامة كام، وتكتب السعر إزاي؟",
    "desc": "جهاز حماية المستهلك بيعتبر «السعر على الخاص» مخالفة، والغرامة من 10 آلاف لـ 500 ألف جنيه. القانون بيقول إيه، و5 صيغ جاهزة تكتب بيها السعر في البوست والإعلان.",
    "h1": "«السعر على الخاص» مخالفة: الغرامة كام، وتكتب السعر إزاي؟",
    "lead": "لو بتبيع على فيسبوك أو إنستجرام، السعر لازم يبقى مكتوب قدام الناس. هنا القانون بيقول إيه، والغرامة كام، وصيغ جاهزة لو عندك مقاسات كتير أو أسعار بتتغير.",
    "service": "كتابة وتشغيل الإعلانات الممولة",
    "ghost": {"href": "#templates", "t": "صيغ جاهزة للسعر"},
    "body": f"""
<h2>القانون بيقول إيه؟</h2>
<p>المادة 7 من قانون حماية المستهلك رقم 181 لسنة 2018 بتلزم اللي بيبيع يعلن أسعار السلع أو الخدمات اللي بيعرضها بشكل واضح، والسعر يبقى شامل الضرايب وأي مبالغ بيفرضها القانون ({src("law181", "نص القانون")}).</p>
<p>ورئيس جهاز حماية المستهلك قالها في ديسمبر 2026: إعلان السعر ضروري سواء بتبيع في محل أو على صفحة، وعبارة «السعر على الخاص» مخالفة. وقال كمان إن فيه إدارة بترصد الصفحات وتتحرى عن أصحابها ({src("cpa_price", "المصدر: مصراوي")}).</p>
<h2>غرامة السعر على الخاص كام؟</h2>
<p>المادة 64 من نفس القانون: من 10,000 لـ 500,000 جنيه، أو قد قيمة المنتج، أيهما أكبر. ولو اتكررت المخالفة الغرامة بتتضاعف (المادة 69).</p>
<div class="callout"><p>دي معلومات عامة مش استشارة قانونية. لو اتعملك محضر أو حالتك فيها تفاصيل، اسأل محامي.</p></div>
<h2 id="templates">تكتب السعر إزاي؟ 5 صيغ جاهزة</h2>
<p>غيّر اللي بين القوسين [ ] ببياناتك وانسخ.</p>
{tpl("منتج بسعر واحد",
     "[تيشيرت قطن] بـ [350] جنيه.",
     "التوصيل [القاهرة والجيزة 60] جنيه، و[باقي المحافظات 85].",
     "المقاسات من [M] لـ [3XL]، وعاين قبل ما تدفع.",
     "ابعتلنا المقاس واللون على الواتساب.")}
{tpl("مقاسات بأسعار مختلفة",
     "[سجاد مودرن]، والسعر حسب المقاس:",
     "[120 × 170] بـ [900] جنيه. [160 × 230] بـ [1,500]. [200 × 300] بـ [2,400].",
     "الأسعار شاملة [التوصيل جوه القاهرة].",
     "ابعتلنا المقاس ورقم الصورة.")}
{tpl("شغل تفصيل أو بالمتر",
     "[ستاير تفصيل] المتر بـ [250] جنيه شامل [القماش والتفصيل والتركيب].",
     "مثال: شباك [مترين] بيطلع [500] جنيه.",
     "المعاينة [ببلاش] في [6 أكتوبر والشيخ زايد].",
     "ابعتلنا مقاس الشباك ونقولك الإجمالي.")}
{tpl("عرض بسعر قبل وبعد",
     "[طقم حلل 7 قطع] بـ [1,250] جنيه بدل [1,600].",
     "العرض لحد يوم [الخميس]، وبعدها السعر بيرجع.",
     "ضمان [سنة]، والدفع عند الاستلام.",
     "ابعتلنا العنوان نأكد الأوردر.")}
{tpl("منتجات كتير في بوست واحد",
     "كل صورة عليها رقمها:",
     "1 بـ [200] جنيه. 2 بـ [250]. 3 بـ [320].",
     "اللي يعجبك ابعتلنا رقمه.",
     "التوصيل [50] جنيه لأي عدد قطع.")}
<p>لو السعر بيفرق من طلب للتاني، اكتب سعر الوحدة ومثال محسوب زي صيغة الستاير. «الأسعار تبدأ من» لوحدها بتسيب الزبون محتار، ومش واضحة زي ما القانون بيطلب. وفي العروض اكتب السعر القديم الحقيقي، لأن الجهاز بيراجع إن الخصم مش شكلي.</p>
<h2>خايف المنافس يعرف سعرك؟</h2>
<p>هيعرفه برسالة واحدة من حساب تاني. اللي بيتعطّل فعلًا هو الزبون: بيسأل وهو متحمس، ويستنى، وفي الوقت ده بيلاقي صفحة كاتبة السعر ويطلب منها.</p>
<h2>السعر جوه الإعلان الممول بيفرق في إيه؟</h2>
<p>لما السعر يبقى مكتوب، اللي بيبعتلك بيبقى عارف هيدفع كام. ممكن عدد الرسايل يقل، بس الوقت اللي بتضيعه على «بكام؟» و«غالي» بيقل معاه، وفلوس الإعلان بتروح لناس سعرك مناسبها.</p>
<p>عايز إعلان كامل لنشاطك، مش السعر بس؟ <a href="/ad-copy-examples/">نماذج إعلانات جاهزة</a> لملابس وعطور ومطاعم وعيادات وخدمات.</p>
<h2>بيانات تانية لازم الزبون يعرفها قبل ما يشتري</h2>
<p>في البيع عن بُعد، المادة 37 بتطلب توضّح للزبون حاجات كتير، أهمها:</p>
<ul>
<li>اسمك وعنوانك ورقمك، ورقم السجل التجاري والبطاقة الضريبية.</li>
<li>مواصفات المنتج ومصدره، والضمان لو فيه.</li>
<li>السعر وكل حاجة بتتزاد عليه، زي الشحن والضريبة.</li>
<li>هيستلم إمتى وفين، ويقدر يرجّع في خلال قد إيه.</li>
</ul>
<p>وللزبون حق يرجع في الشراء خلال 14 يوم من الاستلام (المادة 40). التفاصيل في <a href="/sell-online/#rights">دليل البيع أونلاين</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "القانون ده على صفحات الفيسبوك الصغيرة كمان؟", "a": "<p>أيوه. المورّد في القانون هو أي شخص بيمارس نشاط تجاري أو مهني أو حرفي وبيبيع أو بيقدم خدمة بأي طريقة، ومنها الوسائل الإلكترونية. والتعريف مفيهوش استثناء حسب حجم الصفحة.</p>"},
        {"q": "لو كتبت السعر في الرد على الكومنتات يكفي؟", "a": "<p>الأأمن إنه يبقى مكتوب في البوست نفسه أو على الصورة، لأن القانون بيطلب إعلان واضح. وبعدها رد على الكومنتات بالسعر برضه عشان اللي بيقرا.</p>"},
        {"q": "الخدمات كمان لازم سعرها يتكتب؟", "a": "<p>أيوه، المادة 7 بتقول «السلع أو الخدمات». لو خدمتك بتتسعّر بعد المعاينة، اكتب سعر المعاينة وسعر الوحدة (الساعة أو المتر أو الزيارة) ومثال محسوب.</p>"},
        {"q": "السعر لازم يبقى شامل الشحن؟", "a": "<p>مش شرط تجمعهم على بعض، بس مصاريف الشحن وأي مبلغ زيادة لازم تبقى مكتوبة قبل ما الزبون يطلب. الأسهل تكتب سعر المنتج، وجنبه سعر التوصيل لكل منطقة.</p>"},
        {"q": "أبلّغ إزاي عن صفحة مخبية السعر؟", "a": "<p>من الخط الساخن لجهاز حماية المستهلك: 19588. وخد سكرين شوت للبوست ولاسم الصفحة قبل ما تتصل.</p>"},
    ],
    "related": ["copy", "sell", "howto"],
    "cta_t": "عايز إعلان مكتوب ومتظبط؟",
    "cta_d": "ابعتلنا المنتج وسعره ولينك الصفحة، ونعمل تصميم بسيط للإعلان ونشغّله ونتابعه.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلان لمنتجاتي بالأسعار. نشاطي: ",
})

PAGES.append({
    "slug": "sell-online", "goal": "رسايل على الواتساب", "crumb": "إزاي تبيع أونلاين", "article": True,
    "title": "إزاي تبيع أونلاين من البيت في مصر: من الصفر لأول أوردر",
    "desc": "خطوات البيع أونلاين من البيت: تختار المنتج وتحسب مكسبك، وتعمل صفحة بيع على فيسبوك، وتصوّر بالموبايل، والشحن والمرتجع، وأول إعلان. ومعاها حاسبة مكسب الأوردر.",
    "h1": "إزاي تبيع أونلاين في مصر: من أول صفحة لأول أوردر",
    "lead": "9 خطوات بالترتيب لو هتبدأ من البيت: ملابس، أو إكسسوارات، أو أكل بيتي، أو أي منتج بيتشحن. ومعاها حاسبة بتخصم المرتجع والإعلان، عشان تعرف هتكسب كام بجد.",
    "service": "إعلانات ومواقع البيع أونلاين",
    "ghost": {"href": "#profit", "t": "احسب مكسبك"},
    "body": f"""
<nav class="jump" aria-label="الخطوات">
<a href="#product">المنتج</a><a href="#profit">المكسب</a><a href="#page">الصفحة</a><a href="#photos">التصوير</a><a href="#price">السعر</a><a href="#first">أول 10 أوردرات</a><a href="#shipping">الشحن</a><a href="#rights">الاسترجاع</a><a href="#ad">أول إعلان</a>
</nav>
<h2 id="product">1. اختار منتج يستحمل البيع أونلاين</h2>
<p>مش أي حاجة بتتباع بتكسّب بعد التوصيل والمرتجع. دوّر على منتج:</p>
<ul>
<li>الفرق بين تكلفته وسعره كبير كفاية يشيل مرتجع وإعلان.</li>
<li>خفيف وما بيتكسرش في الطريق.</li>
<li>بيتفهم من صورة أو فيديو قصير.</li>
<li>تقدر تجيب منه تاني بسرعة وبنفس السعر لو مشي.</li>
</ul>
<p>وابدأ بكمية قليلة. لو أول 10 قطع وقفوا، تبقى عرفت بأقل خسارة.</p>
<h2 id="profit">2. احسب مكسبك قبل ما تشتري البضاعة</h2>
<p>في الدفع عند الاستلام فيه أوردرات بترجع، وتمنها بيتخصم من مكسب الأوردرات اللي اتسلّمت. اكتب أرقامك:</p>
{cod_calc()}
<p>الرقم الأخير هو الأهم. لو الأوردر بيجيلك من الإعلان بأكتر منه، إنت بتخسر حتى لو الأوردرات كتير.</p>
<h2 id="page">3. اعمل صفحة للبيع على فيسبوك</h2>
<ol>
<li>من فيسبوك افتح «الصفحات»، وبعدها «إنشاء صفحة»، واختار صفحة عامة ({src("fb_page", "الخطوات من فيسبوك")}).</li>
<li>اكتب اسم قصير وفيه نوع الشغل: «[نور] للعبايات». واختار الفئة الصح.</li>
<li>كمّل البيانات: الرقم، والعنوان أو «أونلاين بس»، ومواعيد الرد.</li>
<li>حط لوجو واضح، وغلاف مكتوب عليه بتبيع إيه وبتوصّل فين. <a href="/ad-sizes/">المقاسات وأداة تظبّط الصورة</a></li>
<li>اربط رقم الواتساب بالصفحة، وخلي الزرار اللي فوق يفتح عليه.</li>
<li>نزّل 9 بوستات قبل ما تعزم حد: المنتج من كذا زاوية، والأسعار، والتوصيل، والاستبدال. الصفحة الفاضية بتقلق.</li>
</ol>
<h2 id="photos">4. صوّر المنتج بالموبايل</h2>
<ul>
<li>نور النهار جنب شباك، ومن غير فلاش.</li>
<li>خلفية واحدة لكل الصور: ملاية سادة أو فرخ ورق أبيض.</li>
<li>صورة للمنتج كله، وصورة قريبة للخامة، وصورة وهو ملبوس أو مستخدم.</li>
<li>فيديو 10 ثواني وإنت بتقلّبه في إيدك، عشان الزبون يشوف شكله الحقيقي.</li>
</ul>
<p>وبلاش صور من النت لمنتج شكله هيفرق. الزبون بيعاين ويرجّع، وإنت اللي بتدفع الشحن.</p>
<h2 id="price">5. اكتب السعر</h2>
<p>«السعر على الخاص» مخالفة لقانون حماية المستهلك وغرامتها من 10 آلاف جنيه، وبتضيّع زباين كمان. اكتب سعر المنتج وسعر التوصيل في كل بوست. <a href="/price-on-private/">القانون والغرامة وصيغ جاهزة للسعر</a></p>
<h2 id="first">6. هات أول 10 أوردرات من غير إعلان</h2>
<ul>
<li><b>معارفك:</b> ابعت لكل واحد لوحده، برسالة فيها المنتج وسعره. رسالة الجروب محدش بيرد عليها.</li>
<li><b>حالات الواتساب:</b> منتج واحد كل يوم، ومعاه السعر وكلمة «متاح».</li>
<li><b>جروبات منطقتك:</b> اقرا قواعد الجروب الأول، ونزّل في اليوم المسموح فيه بالبيع.</li>
<li><b>كل زبون استلم:</b> اطلب منه صورة أو رأيه، واستأذنه تنشره.</li>
</ul>
<p>الأوردرات دي بتعلّمك أكتر من أي كورس: الناس بتسأل عن إيه، والسعر بيتقبل ولا لأ، وأنهي صورة هي اللي بتبيع.</p>
<h2 id="shipping">7. الشحن والدفع عند الاستلام</h2>
<p>قبل ما تتفق مع شركة شحن، اسأل عن دول:</p>
<ul>
<li>الشحنة بكام لكل محافظة، ولحد كام كيلو؟</li>
<li>المرتجع بكام، ولو الزبون ما ردش على التليفون؟</li>
<li>الفلوس بتتحوّل كل كام يوم، وبيتخصم منها إيه؟</li>
<li>بيسمحوا بالمعاينة قبل الدفع؟</li>
<li>لو الشحنة ضاعت أو اتكسرت، التعويض كام؟</li>
</ul>
<p>وما تطلّعش أوردر من غير تأكيد. رسالة زي دي بتقلل المرتجع:</p>
{tpl("رسالة تأكيد الأوردر",
     "أهلاً [أستاذة منى]، أوردرك: [عباية سودا مقاس L].",
     "السعر [650] والتوصيل [60]، يعني [710] جنيه عند الاستلام.",
     "العنوان: [الشارع، رقم العمارة، الدور، وعلامة مميزة].",
     "هيوصلك [الأربع أو الخميس]. ابعتيلي «تمام» عشان أطلّعه.")}
<h2 id="rights">8. اعرف حق الزبون في الاسترجاع</h2>
<p>في البيع عن بُعد، من حق الزبون يرجع في الشراء خلال 14 يوم من الاستلام، وإنت بترجّعله الفلوس خلال 7 أيام من رجوع المنتج، وهو اللي بيتحمّل شحن الرجوع إلا لو اتفقتوا على غير كده. وفيه حالات الحق ده بيسقط فيها، زي المنتج المعمول مخصوص على طلبه (المادتين 40 و41 من {src("law181", "قانون حماية المستهلك")}).</p>
<p>لو بتبيع مستعمل، لازم تقول للزبون على حالته وعيوبه (المادة 35). واكتب سياسة الاستبدال في الصفحة من أول يوم، عشان تطمّن الزبون وتقلّل الخناق.</p>
<h2 id="ad">9. شغّل أول إعلان ممول</h2>
<p>الإعلان بيكبّر منتج ماشي، ومش بيمشّي منتج محدش عايزه. ابدأه لما يبقى عندك تلات حاجات: بيع من غير إعلان، وبضاعة تكفي أسبوع، وحد فاضي يرد.</p>
<ul>
<li>اختار منتج واحد، اللي طلع منه أوردرات أكتر.</li>
<li>اعمل <a href="/messages-ads/">إعلان رسايل على الواتساب</a> طول ما لسه معندكش موقع.</li>
<li>خد <a href="/ad-copy-examples/">نموذج كلام جاهز</a> وعدّله على منتجك.</li>
<li>اعمله بنفسك من <a href="/how-to-make-ad/">الشرح خطوة بخطوة</a>، أو سيبه علينا بـ <a href="/packages/">باقة أسبوعية</a>.</li>
</ul>
<h2>إمتى تحتاج ويب سايت؟</h2>
<p>لما الرسايل تبقى أكتر من اللي تقدر ترد عليه، أو المنتجات تكتر والزبون يتوه بينهم. ساعتها الموقع بياخد الأوردر لوحده، والبيكسل بيخلي الإعلان يتعلم مين بيشتري. <a href="/websites-apps/">المواقع والمتاجر اللي بنعملها</a></p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "إزاي أبيع ملابس أونلاين؟", "a": "<p>جدول مقاسات بالسنتيمتر على كل صورة، وصور للقطعة وهي ملبوسة، وسياسة استبدال مكتوبة. المقاس الغلط من أشهر أسباب المرتجع، فاسأل الزبون على الطول والوزن قبل ما تطلّع الأوردر. <a href=\"/ad-copy-examples/#clothes\">نماذج إعلانات ملابس</a></p>"},
        {"q": "إزاي أسوّق منتج جديد محدش يعرفه؟", "a": "<p>ابدأ من المشكلة اللي بيحلها، ووريه وهو شغال في فيديو قصير، واكتب السعر. وبيع أول كمية لناس تعرفها عشان تاخد صور وآراء حقيقية، وبعدها شغّل الإعلان.</p>"},
        {"q": "ينفع أبدأ بيع أونلاين من غير رأس مال؟", "a": "<p>ينفع تبدأ بمبلغ صغير: اتفق مع تاجر جملة تاخد منه القطعة لما تتطلب، أو اعمل شغل يدوي أو أكل بيتي بالحجز المسبق. بس احسب تكلفة المرتجع والتوصيل من الأول، لأنها بتتدفع من جيبك.</p>"},
        {"q": "أبيع على أمازون ولا على صفحتي؟", "a": "<p>أمازون فيه زباين جاهزة، بس بعمولة وشروط ومنافسين جنبك في نفس الصفحة. صفحتك مكسبها ليك والزبون بيبقى عارفك إنت، بس محتاجة محتوى وإعلان. ناس كتير بتبدأ بصفحتها وتجرب التانية بعدها.</p>"},
        {"q": "محتاج سجل تجاري عشان أبيع أونلاين؟", "a": "<p>قانون حماية المستهلك بيطلب من اللي بيبيع عن بُعد يوضّح بياناته، ومنها رقم السجل التجاري والبطاقة الضريبية (المادة 37). اسأل محاسب عن وقت وطريقة التسجيل المناسبة لحجم شغلك.</p>"},
        {"q": "إزاي أسوّق مشروع أكل بيتي؟", "a": "<p>حدد منطقة توصيل صغيرة، واعمل منيو ثابت بأيام محددة، وخد الطلبات بالحجز قبلها بيوم. صوّر الأكل وهو بيتعمل، وابدأ بجيرانك وجروبات منطقتك. <a href=\"/restaurant-marketing/\">أفكار عروض وحاسبة مكسب الطبق</a></p>"},
    ],
    "related": ["howto", "copy", "dev"],
    "cta_t": "جاهز لأول إعلان؟",
    "cta_d": "ابعتلنا لينك الصفحة والمنتج اللي بيتباع أكتر، ونقولك نبدأ إزاي وبأنهي باقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 ببيع أونلاين وعايز أعمل إعلان. لينك الصفحة: ",
})

PAGES.append({
    "slug": "clinic-marketing", "goal": "رسايل على الواتساب", "crumb": "إعلانات العيادات", "article": True,
    "title": "تسويق عيادات الأسنان والجلدية: إعلانات تجيب حجوزات",
    "desc": "تسويق عيادات الأسنان والجلدية والأطفال والعلاج الطبيعي في مصر: ترخيص الإعلان الطبي، والكلام اللي ميتا بترفضه، وخطوات إعلان الحجوزات، و4 نماذج إعلانات جاهزة.",
    "h1": "تسويق العيادات: إعلانات تجيب حجوزات من غير مخالفات",
    "lead": "إعلان العيادة ليه حساب مختلف عن إعلان المحل: ترخيص، وكلام ممنوع، ومريض بيختار على أساس الثقة. هنا الخطوات بالترتيب، ونماذج جاهزة تعدّل عليها.",
    "service": "إعلانات العيادات والمراكز الطبية",
    "ghost": {"href": "#templates", "t": "نماذج إعلانات جاهزة"},
    "body": f"""
<h2>قبل أي إعلان: الترخيص</h2>
<p>القانون 206 لسنة 2017 بيمنع الإعلان عن أي خدمة صحية بأي وسيلة، ومنها الإلكترونية، من غير ترخيص من لجنة بيرأسها وزير الصحة ({src("health_law", "نص القانون")}). وأهم اللي فيه:</p>
<ul>
<li>اللجنة بتراجع كلام الإعلان، وبترد عليك خلال أسبوعين بالكتير من تقديم الطلب.</li>
<li>الرسم بحد أقصى 10,000 جنيه عن كل إعلان.</li>
<li>الإعلان من غير ترخيص عقوبته حبس شهر على الأقل وغرامة من 50 لـ 100 ألف جنيه، أو واحدة منهم.</li>
</ul>
<p>إجراءات التقديم بتتحدّث، فاسأل نقابتك أو محامي العيادة قبل ما تبدأ. وخلي الدكتور نفسه يراجع أي كلام طبي قبل النشر.</p>
<h2>كلام ميتا بترفضه في إعلانات العيادات</h2>
<p>سياسة الصحة عند ميتا ({src("meta_health", "المصدر: ميتا")}) فيها حاجات بتوقّع عيادات كتير:</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">بدل ما تكتب</th><th scope="col">ليه بيترفض</th><th scope="col">اكتب</th></tr></thead>
<tbody>
<tr><td>«مكسوف من شكل سنانك؟»</td><td>كلام سلبي عن شكل الشخص</td><td>«تبييض الأسنان في جلسة [45] دقيقة»</td></tr>
<tr><td>«علاج نهائي للصدفية»</td><td>وعد بشفاء مرض مزمن</td><td>«متابعة مرضى الصدفية وخطة علاج لكل حالة»</td></tr>
<tr><td>«نتيجة مضمونة في أسبوع»</td><td>وعد بنتيجة في وقت محدد</td><td>«الدكتور بيحدد عدد الجلسات بعد الكشف»</td></tr>
<tr><td>«عندك تساقط شعر؟»</td><td>سؤال عن حالة شخصية</td><td>«عيادة [الاسم] لعلاج تساقط الشعر»</td></tr>
</tbody></table></div>
<p>وإعلانات التجميل زي الفيلر والليزر والتقشير لازم تستهدف 18 سنة وفوق. صور «قبل وبعد» مسموحة عند ميتا لإجراءات التجميل للسن ده، بس خد موافقة المريض مكتوبة، واسأل نقابتك الأول.</p>
<h2>المريض بيدوّر عليك فين؟</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">الحالة</th><th scope="col">المنصة الأنسب</th></tr></thead>
<tbody>
<tr><td>وجع دلوقتي: ضرس، حرارة طفل، إصابة</td><td><a href="/google-ads/">بحث جوجل وخرايط جوجل</a>، لأنه بيكتب «دكتور أسنان قريب مني»</td></tr>
<tr><td>حاجة بيفكر فيها: تبييض، تقويم، ليزر، بشرة</td><td><a href="/facebook-instagram-ads/">فيسبوك وإنستجرام</a>، فيديو قصير وحجز على الواتساب</td></tr>
<tr><td>بيقارن بين دكاترة</td><td>ريلز بيشرح فيها الدكتور بنفسه، وتقييمات خرايط جوجل</td></tr>
</tbody></table></div>
<p>سجّل العيادة على خرايط جوجل الأول حتى لو مش هتعلن: العنوان، والمواعيد، وصور المدخل والاستقبال. ده ببلاش.</p>
<h2>إعلان حجوزات خطوة بخطوة</h2>
<ol>
<li><b>خدمة واحدة في الإعلان.</b> «تقويم شفاف» لوحده أقوى من قايمة فيها 12 خدمة.</li>
<li><b>استهدف بالمسافة.</b> المريض غالبًا بيختار عيادة قريبة من بيته أو شغله.</li>
<li><b>اكتب العنوان والمواعيد وسعر الكشف</b> أو الخدمة، عشان اللي يبعت يبقى جاي يحجز.</li>
<li><b>خلي الزرار يفتح الواتساب</b> برسالة جاهزة: الاسم، والخدمة، واليوم المناسب. <a href="/messages-ads/">إعلان الرسايل بالتفصيل</a></li>
<li><b>حد يرد في دقايق</b> طول ما الإعلان شغال، ويأكد المعاد قبلها بيوم ومعاه اللوكيشن.</li>
</ol>
<div class="callout"><p><b>احسبها لحد المريض، مش لحد الرسالة.</b> مثال للتوضيح: صرفت 2,000 جنيه، جالك 50 رسالة، حجز منهم 16، وحضر 10. يبقى المريض اللي دخل العيادة كلفك 200 جنيه. لو اللي بيحجزوا كتير واللي بيحضروا قليل، المشكلة في التأكيد مش في الإعلان.</p></div>
<h2 id="templates">نماذج إعلانات عيادات جاهزة</h2>
<p>غيّر اللي بين القوسين [ ]، وابعت النص للترخيص قبل ما تنشره.</p>
{tpl("إعلان عيادة أسنان",
     "[تنضيف وتلميع الأسنان] بـ [400] جنيه في عيادة د. [الاسم].",
     "العيادة في [العنوان]، والمواعيد من [2] لـ [10] مساءً.",
     "الكشف والأشعة [في نفس الزيارة].",
     "ابعتلنا اليوم اللي يناسبك على الواتساب ونأكدلك المعاد.")}
{tpl("إعلان افتتاح عيادة",
     "د. [الاسم]، [أخصائي جلدية]، بدأ يستقبل الحالات في [العنوان].",
     "المواعيد: [السبت والاتنين والأربع] من [5] لـ [9] مساءً.",
     "الكشف [350] جنيه، والاستشارة خلال [أسبوع] من غير رسوم.",
     "للحجز ابعتلنا على الواتساب أو اتصل على [الرقم].")}
{tpl("إعلان عيادة أطفال",
     "عيادة د. [الاسم] للأطفال في [العنوان].",
     "متابعة النمو والتطعيمات، وكشف [مسائي] كل يوم ما عدا [الجمعة].",
     "الحجز بمعاد عشان الطفل ما يستناش.",
     "ابعتلنا اسم الطفل وسنه واليوم المناسب.")}
{tpl("إعلان مركز علاج طبيعي",
     "جلسات علاج طبيعي [بعد العمليات والإصابات] في [المنطقة].",
     "أول زيارة تقييم للحالة، وبعدها خطة جلسات مكتوبة.",
     "الجلسة [45] دقيقة بـ [300] جنيه، وفيه [زيارات منزلية].",
     "ابعتلنا نوع الحالة ونقولك أقرب معاد.")}
<h2>أفكار فيديوهات من غير ما تبيع</h2>
<ul>
<li>سؤال بيتكرر في العيادة، والدكتور بيجاوب عليه في 30 ثانية.</li>
<li>جولة في المكان والتعقيم قبل أول مريض.</li>
<li>«بيحصل إيه في جلسة [الليزر]» من أول ما تدخل لحد ما تمشي.</li>
<li>إمتى ما تحتاجش تيجي العيادة أصلًا. ده أكتر فيديو بيبني ثقة.</li>
</ul>
<h2>شركة تسويق عيادات بتعمل إيه، وإحنا بنعمل إيه؟</h2>
<p>شغلنا الإعلان نفسه: تصميم بسيط، واستهداف، وتشغيل ومتابعة على فيسبوك وإنستجرام وجوجل وتيك توك، وتقرير بالصرف والنتايج، بـ <a href="/packages/">باقات من 5,000 جنيه في الأسبوع</a>. الترخيص والكلام الطبي مسؤولية العيادة، وبنستلم منك النص بعد ما الدكتور يوافق عليه.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "إعلان العيادة يبقى على جوجل ولا فيسبوك؟", "a": "<p>لو المريض بيدوّر وهو تعبان، جوجل. لو خدمة بيفكر فيها زي التبييض والليزر، فيسبوك وإنستجرام. ولو هتبدأ بواحدة بس، اختار حسب الخدمة اللي عايز تملى بيها المواعيد.</p>"},
        {"q": "إعلان عيادة الأسنان بيتكلف كام؟", "a": "<p>مفيش سعر ثابت، لأنك بتحدد الميزانية. باقاتنا من 5,000 جنيه في الأسبوع: 4,167 بتتصرف على الإعلان و833 أتعابنا. والأهم من سعر الرسالة هو المريض اللي حضر كلفك كام.</p>"},
        {"q": "ينفع أنشر صور المرضى قبل وبعد؟", "a": "<p>ميتا بتسمح بيها لإجراءات التجميل لو الإعلان موجّه لـ 18 سنة وفوق. بس لازم موافقة المريض مكتوبة، ومراجعة قواعد النقابة، وتبقى جزء من النص اللي بتاخد عليه الترخيص.</p>"},
        {"q": "العيادة محتاجة ويب سايت؟", "a": "<p>لإعلان فيسبوك على الواتساب، لأ. لإعلان بحث جوجل محتاج صفحة يودّي عليها فيها الخدمة والعنوان والمواعيد. بنعملها بسعر لوحده لو مش عندك. <a href=\"/websites-apps/\">المواقع اللي بنعملها</a></p>"},
        {"q": "بتشتغلوا مع عيادات برا القاهرة؟", "a": "<p>أيوه. التواصل كله على الواتساب، والإعلان بيستهدف المنطقة اللي حوالين العيادة في أي محافظة.</p>"},
    ],
    "related": ["gg", "msg", "pkg"],
    "cta_t": "عايز حجوزات أكتر لعيادتك؟",
    "cta_d": "ابعتلنا التخصص والمنطقة والخدمة اللي عايز تزوّدها، ونقولك نبدأ بأنهي منصة وباقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلانات لعيادة. التخصص والمنطقة: ",
})

PAGES.append({
    "slug": "shop-marketing", "goal": "رسايل على الواتساب", "crumb": "جذب الزبائن للمحل", "article": True,
    "title": "طرق جذب الزبائن للمحل والسوبر ماركت: 12 فكرة تزوّد البيع",
    "desc": "طرق جذب الزبائن للمحل والسوبر ماركت والصيدلية: يافطة وفاترينة وسعر واضح، وخرايط جوجل وواتساب، وعروض محسوبة، وإعلان للناس اللي حوالين المحل بس.",
    "h1": "جذب الزبائن للمحل وزيادة المبيعات: 12 طريقة تنفع في مصر",
    "lead": "أفكار مكتوبة لمحل في شارع في مصر: سوبر ماركت، صيدلية، ملابس، موبايلات، أدوات منزلية. أول عشر أفكار من غير إعلانات، وآخر اتنين إعلان للناس اللي حوالين المحل بس. ومعاها حاسبة تقولك العرض بيكسّبك ولا بيخسّرك.",
    "service": "إعلانات ممولة للمحلات",
    "ghost": {"href": "#offer", "t": "احسب عرضك"},
    "body": f"""
<h2 id="free">من غير ما تدفع جنيه: 5 حاجات في المحل نفسه</h2>
<p>قبل أي إعلان، اتأكد إن اللي بيعدّي قدامك، واللي بيدوّر عليك من الموبايل، يعرف إنت بتبيع إيه وبكام.</p>
<ol>
<li><b>يافطة تتقري من الرصيف التاني.</b> اسم المحل وبتبيع إيه في كلمتين، بخط كبير ونور بالليل. «[الاسم] للأدوات المنزلية» أوضح من الاسم لوحده.</li>
<li><b>فاترينة بتتغير.</b> غيّر اللي في الواجهة كل أسبوع أو اتنين، وحط قدام كل منتج سعره بخط كبير. اللي بيعدّي كل يوم بياخد باله من الجديد، والسعر بيدخّل اللي متردد.</li>
<li><b>السعر على كل حاجة جوه.</b> فيه زبون بيتكسف يسأل «بكام؟» فبيمشي. وكتابة السعر <a href="/price-on-private/">إلزام بقانون حماية المستهلك</a> كمان، مش اختيار.</li>
<li><b>المحل على خرايط جوجل.</b> سجّله في «الملف التجاري على جوجل» بالعنوان الصح ومواعيد الفتح ورقم الواتساب وصور حقيقية من جوه وبرا. الإضافة من غير أي رسوم ({src("gbp_add", "المصدر: جوجل")}). واطلب من الزبون المبسوط يكتب تقييم، ورد على كل تقييم حتى الوحش.</li>
<li><b>واتساب بيزنس على رقم المحل.</b> التطبيق مجاني، وفيه كتالوج تحط فيه المنتجات بأسعارها، وردود جاهزة لـ «بكام؟» و«بتوصّلوا فين؟»، ورسالة بترد لوحدها وإنت قافل.</li>
</ol>
<h2 id="offers">عروض تجيب زبون من غير ما تخسر</h2>
<p>الخصم أسهل عرض تعمله، وأسهل عرض يخسّرك. قبل ما تكتب «خصم 10%» على الباب، اكتب أرقام القطعة هنا:</p>
{offer_calc(200, 140, 10, PIECE)}
<p>مثال للتوضيح: قطعة مكسبها 60 جنيه، لو عملت عليها خصم 10% مكسبها بينزل لـ 40، فلازم تبيع 15 قطعة بدل كل 10 عشان تطلع بنفس الفلوس. لو الرقم ده صعب، غيّر شكل العرض بدل ما تكبّر الخصم:</p>
<ol start="6">
<li><b>صنف بيجيب الزبون.</b> حاجة الناس بتشتريها كل يوم أو كل أسبوع، بسعر حلو ومكتوب على الباب. الزبون بييجي عشانها وبيشتري معاها حاجات تانية. اختار صنف يستحمل، مش أكتر حاجة بتكسب منها.</li>
<li><b>كومبو بدل الخصم.</b> «[شامبو وبلسم] بـ [السعر]» أو «التانية بنص التمن». الزبون بيدفع أكتر في المرة الواحدة، وإنت بتخصم على قطعة واحدة بس.</li>
<li><b>توصيل ببلاش في الشوارع اللي حواليك.</b> فوق مبلغ أعلى شوية من متوسط الفاتورة عندك، والمسافة قريبة كفاية إن حد من المحل يوصّل الطلب في دقايق.</li>
</ol>
<h2 id="repeat">رجّع الزبون اللي اشترى منك قبل كده</h2>
<ol start="9">
<li><b>كارت أختام.</b> كارت صغير بيتختم مع كل شرا، و«العاشرة علينا» أو خصم على المرة العاشرة. حاجة بسيطة بتخلي الزبون يختارك بدل المحل اللي جنبك.</li>
<li><b>قايمة برودكاست على الواتساب.</b> وإنت بتحاسب، اسأل الزبون لو يحب توصله عروض الأسبوع، واطلب منه يسيّف رقم المحل، لأن رسالة البرودكاست مش بتوصل غير للي مسيّف رقمك. وابعت رسالة واحدة في الأسبوع بالكتير، فيها عرض وسعر، مش «صباح الخير».</li>
</ol>
<h2 id="ads">إعلان ممول للناس اللي حوالين المحل بس</h2>
<ol start="11">
<li><b>إعلان بدايرة حوالين المحل.</b> في مدير إعلانات ميتا، من «الجمهور» وبعدها «المواقع»، تقدر تختار دايرة حوالين عنوان المحل ({src("meta_loc")}). كده الإعلان يروح للي يقدر ييجي أو تقدر توصّله. وميتا بتقول إن تحديد المكان مش دقيق بالكامل، فخلي الدايرة على قد المنطقة اللي بتخدمها فعلًا. بتوصّل طلبات؟ الأنسب <a href="/messages-ads/">إعلان رسايل على الواتساب</a>. عايز الناس تيجي المحل؟ إعلان يوصل لأكبر عدد من الناس القريبة، ومعاه العنوان.</li>
<li><b>جوجل للي بيدوّر دلوقتي.</b> اللي بيكتب «[سوبر ماركت] قريب مني» عايز يشتري النهارده. ملفك على خرايط جوجل بيظهرله ببلاش، و<a href="/google-ads/">إعلان جوجل المربوط بملفك على الخرايط</a> ممكن يطلّع عنوانك مع الإعلان للي بيدوّر قريب منك.</li>
</ol>
<p>والإعلان نفسه: صورة أو فيديو من المحل الحقيقي، والسعر، والعنوان، وطلب واحد. والكلام جاهز في نماذج <a href="/ad-copy-examples/#supermarket">السوبر ماركت</a> و<a href="/ad-copy-examples/#mobiles">الموبايلات</a> و<a href="/ad-copy-examples/#home-goods">الأدوات المنزلية</a> و<a href="/ad-copy-examples/#opening">افتتاح محل</a>.</p>
{proof_fig("pages")}
<h2 id="supermarket">أفكار لجذب الزبائن للسوبر ماركت</h2>
<ul>
<li><b>عروض الأسبوع بالأسعار:</b> ورقة على الباب، ونفس العروض في بوست مثبّت وعلى البرودكاست. «[زيت لتر] بـ [السعر]» بتبيع أكتر من «عروض قوية».</li>
<li><b>الطلب على الواتساب:</b> رقم ثابت للطلبات، ومعاد توصيل واضح، وطريقة الدفع مكتوبة. اللي ساكن في الدور الخامس مش هينزل عشان علبة لبن، بس هيطلبها لو عارف إنها هتوصل.</li>
<li><b>الحاجات الصغيرة جنب الكاشير:</b> بطاريات ولبان ومناديل وشواحن. حاجات بتتشال وإنت بتحاسب.</li>
<li><b>رتّب المحل بطريقة الزبون:</b> الحاجات اللي بتتشرى مع بعض جنب بعض، زي المكرونة والصلصة والجبنة.</li>
</ul>
<p><a href="/ad-copy-examples/#supermarket">نموذج إعلان جاهز لعروض السوبر ماركت</a></p>
<h2 id="pharmacy">زيادة مبيعات الصيدلية</h2>
<ul>
<li><b>التوصيل:</b> رقم واتساب للطلبات ومعاد توصيل واضح، ومكتوبين على الباب وعلى خرايط جوجل.</li>
<li><b>منتجات العناية والأطفال:</b> دي اللي تعمل عليها عروض وتعلن عنها، مع رف واضح جنب الباب.</li>
<li><b>الإعلان:</b> الأدوية اللي بروشتة ميتا مش بتسمح بإعلانها في مصر ({src("pharma")}). خلي الإعلان عن التوصيل ومواعيد الصيدلية ومنتجات العناية.</li>
<li><b>المواعيد:</b> لو فاتح لوقت متأخر بالليل، اكتبها بوضوح على الباب وعلى خرايط جوجل. ده لوحده سبب يخلي الناس تختارك.</li>
</ul>
<h2>محلك نوعه إيه؟</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th scope="col">النشاط</th><th scope="col">تبدأ بإيه</th><th scope="col">الإعلان الأنسب</th></tr></thead>
<tbody>
<tr><td><b>ملابس وأحذية</b></td><td>فاترينة بتتغير كل أسبوع، وصور القطع وهي ملبوسة</td><td>ريلز للجديد، ورسايل للمقاسات. <a href="/ad-copy-examples/#clothes">نماذج جاهزة</a></td></tr>
<tr><td><b>موبايلات وإكسسوارات</b></td><td>الموديل والسعر والضمان مكتوبين على كل جهاز</td><td>رسايل للي بيقارن قبل ما ييجي. <a href="/ad-copy-examples/#mobiles">نموذج جاهز</a></td></tr>
<tr><td><b>أدوات منزلية ومفروشات</b></td><td>المنتج وهو شغال في فيديو قصير</td><td>فيديو للمشكلة وحلها، ورسايل للطلب. <a href="/ad-copy-examples/#home-goods">نماذج جاهزة</a></td></tr>
<tr><td><b>عطور</b></td><td>عينة صغيرة قبل الإزازة الكبيرة</td><td>عرض قطعتين، ووصف الريحة بحاجة الناس عارفاها. <a href="/ad-copy-examples/#perfumes">نماذج جاهزة</a></td></tr>
</tbody></table></div>
<p>عندك مطعم أو كافيه؟ <a href="/restaurant-marketing/">تسويق المطاعم والكافيهات</a>. عيادة؟ <a href="/clinic-marketing/">إعلانات العيادات</a>. بتبيع من البيت؟ <a href="/sell-online/">إزاي تبيع أونلاين</a>.</p>
<h2 id="measure">تعرف إزاي إن الفكرة نجحت؟</h2>
<p>غيّر حاجة واحدة في المرة، وعدّ قبلها وبعدها: عدد الفواتير في اليوم، ومتوسط الفاتورة. ولو الإعلان بيقول «قول كلمة [شتا] وخد [هدية]»، علّم على كل زبون يقولها، وآخر الأسبوع اقسم اللي اتصرف على الإعلان على عدد اللي جم بالكلمة.</p>
<h2>شركة تسويق محلات ولا تعمله بنفسك؟</h2>
<p>أول عشر أفكار بتعملها إنت وفريق المحل. الإعلان الممول محتاج حد يتابعه كل يوم ويعدّل عليه، وده شغلنا: بنصمم الإعلان ونشغّله على فيسبوك وإنستجرام وتيك توك وجوجل للمنطقة اللي بتخدمها، وتستلم تقرير بالصرف والنتايج، بـ <a href="/packages/">باقات من 5,000 جنيه في الأسبوع</a>. ولو ميزانيتك أقل من كده، ابدأ بنفسك: <a href="/how-to-make-ad/">طريقة عمل إعلان ممول خطوة بخطوة</a>.</p>
""",
    "show_packages": True,
    "faqs": [
        {"q": "إزاي أجيب زباين لمحل جديد؟", "a": "<p>الأول خلي الناس تعرف إنك موجود: يافطة واضحة، والمحل على خرايط جوجل، وإعلان افتتاح للناس اللي ساكنة حواليك، فيه اليوم والمعاد وسبب ييجوا عشانه. <a href=\"/ad-copy-examples/#opening\">نموذج إعلان افتتاح محل</a></p>"},
        {"q": "إيه طرق جذب الزبائن من غير إعلانات؟", "a": "<p>أول عشر أفكار في الصفحة: اليافطة، والفاترينة، والسعر المكتوب، وخرايط جوجل، وواتساب بيزنس، وعروض محسوبة، وكارت الأختام، وقايمة البرودكاست لزباينك. الإعلان بييجي بعدهم، عشان يجيب ناس لمحل جاهز يستقبلهم.</p>"},
        {"q": "ينفع الإعلان الممول يظهر للناس اللي حوالين المحل بس؟", "a": "<p>أيوه. في مدير إعلانات ميتا، من «الجمهور» وبعدها «المواقع»، تختار دايرة حوالين عنوان المحل (" + src("meta_loc") + "). وخلي الدايرة على قد المنطقة اللي بتوصّلها أو اللي الناس بتيجي منها.</p>"},
        {"q": "إعلان ممول لمحل بيتكلف كام؟", "a": "<p>إنت اللي بتحدد الميزانية، والمنصة بتحاسبك على قد ما صرفت. ولو عايزنا نعمله ونتابعه، باقاتنا 5,000 أو 10,000 أو 20,000 جنيه في الأسبوع، شاملة الإعلان والإدارة والتصميم البسيط. <a href=\"/prices/\">تفاصيل الأسعار</a></p>"},
        {"q": "ينفع أعلن عن أدوية الصيدلية؟", "a": "<p>الأدوية اللي بروشتة ميتا مش بتسمح بإعلانها في مصر (" + src("pharma") + "). أعلن عن التوصيل ومواعيد الصيدلية ومنتجات العناية والأطفال.</p>"},
        {"q": "إيه أحسن عبارات لجذب الزبائن؟", "a": "<p>اللي فيها رقم أو مكان أو يوم: السعر، ولحد إمتى العرض، وبتوصّل لفين. «[زيت لتر] بـ [السعر] لحد الجمعة» أحسن من «أقوى العروض». <a href=\"/ad-copy-examples/#phrases\">عبارات تسويقية جاهزة لأول سطر</a></p>"},
    ],
    "related": ["copy", "msg", "pkg"],
    "cta_t": "عايز زباين أكتر لمحلك؟",
    "cta_d": "ابعتلنا نوع المحل والمنطقة ولينك الصفحة، ونقولك تبدأ بأنهي إعلان وأنهي باقة.",
    "wa_msg": "أهلاً CTRL Solutions 👋 عايز إعلانات لمحل. نوع المحل والمنطقة: ",
})
