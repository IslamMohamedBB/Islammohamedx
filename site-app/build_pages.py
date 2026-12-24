"""Builds the app's support and privacy pages for ctrlsolutions-eg.com from the site's own copyright page
(same header, footer, fonts and styles). Output goes into the site mirror folder given as argv[1]."""
import json, os, re, sys

SITE = sys.argv[1]
BASE = "https://ctrlsolutions-eg.com"
WA = "islammohamedx"
DATE_EN, DATE_AR = "22 December 2026", "22 ديسمبر 2026"            # privacy pages
APP_DATE_EN, APP_DATE_AR = "24 December 2026", "24 ديسمبر 2026"    # support pages (App Store link added)
APP_ID = "6850758513"
APP_STORE = f"https://apps.apple.com/app/id{APP_ID}"
WA_ICON = ('<svg aria-hidden="true" fill="currentColor" viewbox="0 0 24 24"><path d="M12 2.6a9.4 9.4 0 0 0-8.1 14.2L2.6 21.4l4.7-1.2A9.4 9.4 0 1 0 12 2.6Zm5.4 13.3c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 .9-2.3c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.6 2.1 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.4.1.1.1.7-.1 1.3Z"></path></svg>')

PAGES = {
    "app": {
        "en": {
            "path": "/app/", "title": "The CTRL Solutions app", "seo": "iPhone app: our work, results and profit calculator",
            "desc": "Our work, our results, a COD profit calculator and a quick way to start a project on WhatsApp, in one iPhone app.",
            "lede": "Every website, app, system and campaign we built, our results with screenshots from Ads Manager, a COD profit calculator and a quick way to start a project on WhatsApp. In Arabic and English.",
            "body": """<h2>What's inside</h2>
<ul><li><b>Our work:</b> websites and online stores, iPhone and Android apps, systems and our own products, with screenshots and links.</li><li><b>Results:</b> the numbers from Meta Ads Manager and Business Suite, case studies and full-size screenshots.</li><li><b>COD profit calculator:</b> your real profit for every 100 orders after confirmation, delivery and returns.</li><li><b>Start a project:</b> pick what you need and your message opens ready in WhatsApp.</li></ul>
<h2>Download</h2>
<p>Free on the App Store for iPhone.</p>
<p><a class="btn" data-ev="click_outbound" data-label="app-store" href="https://apps.apple.com/app/id6850758513" rel="noopener" target="_blank">Download on the App Store</a></p>
<h2>Support</h2>
<p>A question about the app, or something not working? Message us on WhatsApp or email <a href="mailto:ctrlsolutions.eg@gmail.com">ctrlsolutions.eg@gmail.com</a> and we'll reply.</p>
<p>The app collects no personal data. Read the <a href="/app/privacy/">privacy policy</a>.</p>""",
            "cta": "Message us on WhatsApp",
            "wa": "Hi CTRL Solutions 👋 I have a question about your app.",
        },
        "ar": {
            "path": "/ar/app/", "title": "أبلكيشن CTRL Solutions", "seo": "أبلكيشن الآيفون: شغلنا ونتايجنا وحاسبة الربح",
            "desc": "شغلنا ونتايجنا وحاسبة ربح الأوردر وطريقة سريعة تبدأ بيها مشروعك على واتساب، في أبلكيشن واحد للآيفون.",
            "lede": "كل المواقع والتطبيقات والأنظمة والحملات اللي عملناها، ونتايجنا بسكرين شوتس من Ads Manager، وحاسبة ربح الأوردر، وطريقة سريعة تبدأ بيها مشروعك على واتساب. بالعربي والإنجليزي.",
            "body": """<h2>فيه إيه؟</h2>
<ul><li><b>شغلنا:</b> مواقع ومتاجر، تطبيقات آيفون وأندرويد، أنظمة، ومنتجاتنا، بالصور واللينكات.</li><li><b>النتايج:</b> الأرقام من Meta Ads Manager وBusiness Suite، وقصص نجاح، وسكرين شوتس بالحجم الكامل.</li><li><b>حاسبة ربح الأوردر:</b> مكسبك الحقيقي لكل ١٠٠ أوردر بعد التأكيد والتسليم والمرتجع.</li><li><b>ابدأ مشروعك:</b> اختار اللي محتاجه والرسالة هتفتح جاهزة على واتساب.</li></ul>
<h2>التحميل</h2>
<p>مجاني على App Store للآيفون.</p>
<p><a class="btn" data-ev="click_outbound" data-label="app-store" href="https://apps.apple.com/app/id6850758513" rel="noopener" target="_blank">حمّله من App Store</a></p>
<h2>الدعم</h2>
<p>عندك سؤال عن الأبلكيشن أو فيه حاجة مش شغالة؟ كلمنا على واتساب أو ابعت إيميل على <a href="mailto:ctrlsolutions.eg@gmail.com">ctrlsolutions.eg@gmail.com</a> وهنرد عليك.</p>
<p>الأبلكيشن مش بيجمع أي بيانات شخصية. اقرا <a href="/ar/app/privacy/">سياسة الخصوصية</a>.</p>""",
            "cta": "كلمنا على واتساب",
            "wa": "أهلًا CTRL Solutions 👋 عندي سؤال عن الأبلكيشن.",
        },
    },
    "privacy": {
        "en": {
            "path": "/app/privacy/", "title": "CTRL Solutions app: privacy policy",
            "desc": "The CTRL Solutions iPhone app collects no personal data: no accounts, no tracking, no ads.",
            "lede": "The short version: the app collects no personal data. No accounts, no tracking, no ads.",
            "body": f"""<h2>Who we are</h2>
<p>The CTRL Solutions app is published by CTRL Solutions, a digital marketing agency in Egypt (ctrlsolutions-eg.com). Contact: <a href="mailto:ctrlsolutions.eg@gmail.com">ctrlsolutions.eg@gmail.com</a> or WhatsApp <a href="https://wa.me/{WA}">wa.me/{WA}</a>.</p>
<h2>What the app collects</h2>
<p>Nothing. The app has no sign-in, no analytics, no advertising and no tracking, and it contains no third-party SDKs.</p>
<h2>What stays on your phone</h2>
<p>The works you save, the language you pick, the numbers you type into the profit calculator and the name and brand you type into the project form are stored only on your device, so the app remembers them. They are never sent to us. Deleting the app deletes them.</p>
<h2>What the app downloads</h2>
<p>The app downloads the public list of our work and its images from ctrlsolutions-eg.com. As with any website visit, our hosting provider may keep standard server logs, such as the IP address and time of a request, for security. We don't use them to identify anyone.</p>
<h2>WhatsApp and links</h2>
<p>“Send on WhatsApp” and “I want one like this” open WhatsApp with a message ready for you. Nothing is sent until you press send in WhatsApp; after that it reaches us like any WhatsApp chat, under WhatsApp's own privacy policy. Client websites, Google Play and Instagram open in their own apps or in your browser, under their policies.</p>
<h2>Children</h2>
<p>The app is made for business owners and isn't directed at children. It collects no personal data from anyone.</p>
<h2>Changes</h2>
<p>If this policy changes, we'll update this page and the date below.</p>""",
            "cta": "Ask us on WhatsApp",
            "wa": "Hi CTRL Solutions 👋 I have a question about your app's privacy policy.",
        },
        "ar": {
            "path": "/ar/app/privacy/", "title": "سياسة الخصوصية لأبلكيشن CTRL Solutions",
            "desc": "أبلكيشن CTRL Solutions للآيفون مش بيجمع أي بيانات شخصية: من غير حسابات ولا تتبّع ولا إعلانات.",
            "lede": "باختصار: الأبلكيشن مش بيجمع أي بيانات شخصية. من غير حسابات، ولا تتبّع، ولا إعلانات.",
            "body": f"""<h2>إحنا مين</h2>
<p>أبلكيشن CTRL Solutions بتنشره CTRL Solutions، شركة تسويق إلكتروني في مصر (ctrlsolutions-eg.com). للتواصل: <a href="mailto:ctrlsolutions.eg@gmail.com">ctrlsolutions.eg@gmail.com</a> أو واتساب <a href="https://wa.me/{WA}">wa.me/{WA}</a>.</p>
<h2>الأبلكيشن بيجمع إيه؟</h2>
<p>ولا حاجة. الأبلكيشن مفيهوش تسجيل دخول، ولا أدوات تحليل، ولا إعلانات، ولا تتبّع، ومفيهوش أي SDK من طرف تالت.</p>
<h2>إيه اللي بيفضل على موبايلك؟</h2>
<p>الشغل اللي بتحفظه، واللغة اللي بتختارها، والأرقام اللي بتكتبها في حاسبة الربح، والاسم واسم البراند اللي بتكتبهم في فورم المشروع، كلهم بيتخزنوا على جهازك بس عشان الأبلكيشن يفتكرهم. مش بيتبعتولنا خالص، ولو مسحت الأبلكيشن بيتمسحوا.</p>
<h2>الأبلكيشن بيحمّل إيه؟</h2>
<p>الأبلكيشن بيحمّل قائمة شغلنا المنشورة وصورها من ctrlsolutions-eg.com. وزي أي زيارة لموقع، شركة الاستضافة ممكن تحتفظ بسجلات السيرفر العادية، زي عنوان الـ IP ووقت الطلب، لأغراض الأمان. إحنا مش بنستخدمها عشان نعرف حد.</p>
<h2>واتساب واللينكات</h2>
<p>زرار «ابعت على واتساب» و«عايز حاجة زي دي» بيفتحوا واتساب والرسالة جاهزة. مفيش حاجة بتتبعت غير لما تدوس إرسال في واتساب، وبعدها الرسالة بتوصلنا زي أي شات واتساب، وبتطبق عليها سياسة خصوصية واتساب. لينكات مواقع العملاء وجوجل بلاي وإنستجرام بتفتح في التطبيقات بتاعتها أو في المتصفح، وبتطبق عليها سياساتهم.</p>
<h2>الأطفال</h2>
<p>الأبلكيشن معمول لأصحاب البيزنس ومش موجّه للأطفال، ومش بيجمع بيانات شخصية من أي حد.</p>
<h2>التعديلات</h2>
<p>لو السياسة دي اتغيرت، هنحدّث الصفحة والتاريخ اللي تحت.</p>""",
            "cta": "اسألنا على واتساب",
            "wa": "أهلًا CTRL Solutions 👋 عندي سؤال عن سياسة الخصوصية بتاعة الأبلكيشن.",
        },
    },
}

def q(s):
    from urllib.parse import quote
    return quote(s, safe="")

def build(kind, lang):
    page = PAGES[kind][lang]
    other = PAGES[kind]["ar" if lang == "en" else "en"]
    en_url, ar_url = BASE + PAGES[kind]["en"]["path"], BASE + PAGES[kind]["ar"]["path"]
    tpl = open(os.path.join(SITE, "copyright/index.html" if lang == "en" else "ar/copyright/index.html"), encoding="utf-8").read()
    full_title = f"{page.get('seo', page['title'])} | CTRL Solutions"
    old_title = re.search(r"<title>(.*?)</title>", tpl).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', tpl).group(1)
    h = tpl.replace(f"<title>{old_title}</title>", f"<title>{full_title}</title>")
    h = h.replace(f'content="{old_title}"', f'content="{full_title}"')
    h = h.replace(f'content="{old_desc}"', f'content="{page["desc"]}"')
    h = h.replace(BASE + "/ar/copyright/", ar_url).replace(BASE + "/copyright/", en_url)
    if lang == "en":
        h = h.replace('href="/ar/copyright/"', f'href="{PAGES[kind]["ar"]["path"]}"')
    else:
        h = h.replace('href="/copyright/" hreflang="en"', f'href="{PAGES[kind]["en"]["path"]}" hreflang="en"')
    ld = {"@type": "WebPage", "name": page["title"], "url": en_url if lang == "en" else ar_url, "inLanguage": lang,
          "publisher": {"@id": BASE + "/#organization"}}
    if kind == "app":
        # Smart App Banner for iPhone visitors of the support page only, plus the app itself as structured data
        h = re.sub(r'(<meta name="description"[^>]*>)', lambda m: m.group(1) + f'\n<meta name="apple-itunes-app" content="app-id={APP_ID}">', h, count=1)
        ld = {"@graph": [ld, {"@type": "MobileApplication", "name": "CTRL Solutions", "operatingSystem": "iOS",
              "applicationCategory": "BusinessApplication", "inLanguage": ["ar", "en"], "url": APP_STORE, "downloadUrl": APP_STORE,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": BASE + "/#organization"}}]}
    ld = {"@context": "https://schema.org", **ld}
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', h, count=1, flags=re.S)
    d_en, d_ar = (APP_DATE_EN, APP_DATE_AR) if kind == "app" else (DATE_EN, DATE_AR)
    date = f'{"Last updated" if lang == "en" else "آخر تحديث"}: {d_en if lang == "en" else d_ar}'
    main = f'''<main id="main">
<section aria-labelledby="legal-title" class="sec legal">
<div class="wrap legal-wrap">
<h1 class="h2" id="legal-title">{page["title"]}</h1>
<p class="lede">{page["lede"]}</p>
{page["body"]}
<p class="legal-cta"><a class="btn btn--hot" data-ev="click_whatsapp" data-label="app-{kind}" href="https://wa.me/{WA}?text={q(page["wa"])}" rel="noopener" target="_blank">{WA_ICON}{page["cta"]}</a></p>
<p class="legal-date">{date}</p>
</div>
</section>
</main>'''
    h = re.sub(r"<main id=\"main\">.*?</main>", main, h, flags=re.S)
    out = os.path.join(SITE, page["path"].strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(h)
    print("wrote", out, len(h))

for kind in PAGES:
    for lang in ("en", "ar"):
        build(kind, lang)
