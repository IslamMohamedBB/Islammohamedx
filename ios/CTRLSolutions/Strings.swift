import Foundation

/// UI copy. Everything about the works themselves comes from the feed; these are the app's own labels.
enum K {
    // tabs
    case tabWork, tabResults, tabCalc, tabContact
    // work
    case all, saved, searchPrompt, savedEmptyTitle, savedEmptyBody, noMatches, startProject, ourNumbers, countWorks
    // detail
    case visitSite, openStore, viewPost, wantSimilar, share, save, savedState, moreLike, availableOn, builtWith
    case similarMessage, shareMessage, tapToZoom, close
    // results
    case casesTitle, proofTitle, whatWeDid
    // calculator
    case calcTitle, calcSub, inputsTitle, price, productCost, shipping, shippingNote, cpa, cpaNote, confirmRate, deliveryRate
    case otherCosts, otherNote, per100, delivered, returned, netProfit, profitPerOrder, adPerDelivered, breakEvenCPA
    case roas, breakEvenROAS, profitable, losing, losingHint, estimates, calcCTA, calcCTAMessage, egp, reset, done
    // contact
    case contactTitle, contactLede, yourName, brandName, whatNeed, anythingElse, placeholderMsg, sendWA, sendHint
    case errNameBrand, servicesSub, servicePage, founderRead, website, whatsapp, privacy, version, updated, fromApp
    case language, offline, briefHello, briefIntro, briefNeeds, needsSeparator, helloMessage, funnelTitle, ordersPlaced, confirmed
}

enum Strings {
    static func get(_ k: K, _ lang: Lang) -> String {
        let pair = table(k)
        return lang == .ar ? pair.1 : pair.0
    }

    // (English, Arabic)
    private static func table(_ k: K) -> (String, String) {
        switch k {
        case .tabWork: return ("Work", "أعمالنا")
        case .tabResults: return ("Results", "النتائج")
        case .tabCalc: return ("Calculator", "الحاسبة")
        case .tabContact: return ("Contact", "تواصل")

        case .all: return ("All", "الكل")
        case .saved: return ("Saved", "المحفوظ")
        case .searchPrompt: return ("Search our work", "دوّر في شغلنا")
        case .savedEmptyTitle: return ("Nothing saved yet", "مفيش حاجة محفوظة لسه")
        case .savedEmptyBody: return ("Tap the heart on any work and it stays here, even offline.", "دوس على القلب في أي شغل وهيفضل هنا، حتى من غير نت.")
        case .noMatches: return ("Nothing matches “%@”.", "مفيش نتايج لـ «%@».")
        case .startProject: return ("Start a project", "ابدأ مشروعك")
        case .ourNumbers: return ("Our numbers", "أرقامنا")
        case .countWorks: return ("%d works", "%d شغلانة")

        case .visitSite: return ("Open the website", "افتح الموقع")
        case .openStore: return ("Get it on Google Play", "حمّله من جوجل بلاي")
        case .viewPost: return ("View on Instagram", "شوفه على إنستجرام")
        case .wantSimilar: return ("I want one like this", "عايز حاجة زي دي")
        case .share: return ("Share", "شارك")
        case .save: return ("Save", "احفظ")
        case .savedState: return ("Saved", "محفوظ")
        case .moreLike: return ("More like this", "شغل شبهه")
        case .availableOn: return ("Available on", "متاح على")
        case .builtWith: return ("Built with", "اتعمل بـ")
        case .similarMessage:
            return ("Hi CTRL Solutions,\nI saw your work on %@ (%@) in your app and I want something like it for my brand.",
                    "أهلًا CTRL Solutions،\nشفت شغلكم على %@ (%@) في الأبلكيشن وعايز حاجة زي دي للبراند بتاعي.")
        case .shareMessage: return ("%@ by CTRL Solutions", "%@ — من شغل CTRL Solutions")
        case .tapToZoom: return ("Tap to zoom", "دوس للتكبير")
        case .close: return ("Close", "إغلاق")

        case .casesTitle: return ("Case studies", "قصص نجاح")
        case .proofTitle: return ("The full numbers", "الأرقام بالتفصيل")
        case .whatWeDid: return ("What we did", "عملنا إيه")

        case .calcTitle: return ("COD profit calculator", "حاسبة ربح الأوردر")
        case .calcSub: return ("See your real profit after confirmation, delivery and returns, before you raise the budget.",
                               "اعرف مكسبك الحقيقي بعد التأكيد والتسليم والمرتجع، قبل ما تزوّد الميزانية.")
        case .inputsTitle: return ("Your numbers", "أرقامك")
        case .price: return ("Selling price", "سعر البيع")
        case .productCost: return ("Product cost", "تكلفة المنتج")
        case .shipping: return ("Shipping per order", "الشحن للأوردر")
        case .shippingNote: return ("Counted on every shipped order, even if it comes back.", "بيتحسب على كل أوردر اتشحن، حتى لو رجع.")
        case .cpa: return ("Ad cost per order (CPA)", "تكلفة الإعلان للأوردر (CPA)")
        case .cpaNote: return ("Per order placed, from Ads Manager.", "لكل أوردر اتعمل، من Ads Manager.")
        case .confirmRate: return ("Confirmation rate", "نسبة التأكيد")
        case .deliveryRate: return ("Delivery rate", "نسبة التسليم")
        case .otherCosts: return ("Other costs per order", "مصاريف تانية للأوردر")
        case .otherNote: return ("Packaging, COD fees, call center…", "تغليف، عمولة التحصيل، كول سنتر…")
        case .per100: return ("For every 100 orders from ads", "لكل ١٠٠ أوردر من الإعلانات")
        case .delivered: return ("Delivered", "اتسلّم")
        case .returned: return ("Returned", "رجع")
        case .netProfit: return ("Net profit", "صافي الربح")
        case .profitPerOrder: return ("Profit per delivered order", "ربح الأوردر المتسلّم")
        case .adPerDelivered: return ("Ad cost per delivered order", "تكلفة الإعلان للأوردر المتسلّم")
        case .breakEvenCPA: return ("Highest CPA you can pay", "أعلى CPA تقدر تدفعه")
        case .roas: return ("Your ROAS", "العائد (ROAS)")
        case .breakEvenROAS: return ("Break-even ROAS", "أقل ROAS عشان متخسرش")
        case .profitable: return ("Profitable", "كسبان")
        case .losing: return ("Losing money", "خسران")
        case .losingHint: return ("Lower the CPA or raise the delivery rate before you scale.", "قلّل الـ CPA أو زوّد نسبة التسليم قبل ما تكبّر الميزانية.")
        case .estimates: return ("Estimates from the numbers you entered.", "أرقام تقديرية من القيم اللي إنت كتبتها.")
        case .calcCTA: return ("Want us to improve these numbers?", "عايزنا نحسّن الأرقام دي؟")
        case .calcCTAMessage:
            return ("Hi CTRL Solutions,\nI used your profit calculator: price %@ EGP, CPA %@ EGP, delivery rate %@%%. Can you help me improve my numbers?",
                    "أهلًا CTRL Solutions،\nجرّبت حاسبة الربح عندكم: سعر البيع %@ جنيه، الـ CPA %@ جنيه، ونسبة التسليم %@%%. ممكن تساعدوني أحسّن الأرقام؟")
        case .egp: return ("EGP", "ج.م")
        case .reset: return ("Reset", "رجّع الأرقام")
        case .done: return ("Done", "تم")

        case .contactTitle: return ("Tell us your brand and what you need.", "قولنا اسم البراند واللي محتاجه.")
        case .contactLede: return ("WhatsApp is the fastest way. Fill this in and your message is ready.", "واتساب أسرع طريقة. املا البيانات دي والرسالة هتبقى جاهزة.")
        case .yourName: return ("Your name", "اسمك")
        case .brandName: return ("Brand name", "اسم البراند")
        case .whatNeed: return ("What do you need?", "محتاج إيه؟")
        case .anythingElse: return ("Anything else? (optional)", "حاجة تانية؟ (اختياري)")
        case .placeholderMsg: return ("Your goal, budget, timeline…", "هدفك، الميزانية، الوقت…")
        case .sendWA: return ("Send on WhatsApp", "ابعت على واتساب")
        case .sendHint: return ("Opens WhatsApp with your message ready to send.", "هيفتحلك واتساب والرسالة جاهزة.")
        case .errNameBrand: return ("Add your name and your brand name.", "اكتب اسمك واسم البراند.")
        case .servicesSub: return ("Pick the one you need, or let us run all five together.", "اختار اللي محتاجه، أو خلّينا نشغّل الخمسة مع بعض.")
        case .servicePage: return ("Read more", "اعرف أكتر")
        case .founderRead: return ("Read Islam's story", "اقرا قصة إسلام")
        case .website: return ("ctrlsolutions-eg.com", "ctrlsolutions-eg.com")
        case .whatsapp: return ("Chat with us on WhatsApp", "كلمنا على واتساب")
        case .privacy: return ("Privacy policy", "سياسة الخصوصية")
        case .version: return ("Version", "الإصدار")
        case .updated: return ("Work list updated", "آخر تحديث للأعمال")
        case .fromApp: return ("(Sent from the CTRL Solutions app)", "(من أبلكيشن CTRL Solutions)")
        case .language: return ("العربية", "English")
        case .offline: return ("You're offline. Showing the work saved on your phone.", "مفيش نت. بنعرض الشغل المتخزن على موبايلك.")
        case .briefHello: return ("Hi CTRL Solutions,", "أهلًا CTRL Solutions،")
        case .briefIntro: return ("I'm %@ from %@.", "أنا %@ من براند %@.")
        case .briefNeeds: return ("I need: %@", "محتاج: %@")
        case .needsSeparator: return (", ", "، ")
        case .helloMessage: return ("Hi CTRL Solutions 👋 I found you through your app and I want to grow my brand with you. Can we talk?",
                                    "أهلًا CTRL Solutions 👋 وصلتلكم من الأبلكيشن وعايز أكبّر البراند بتاعي معاكم. ممكن نتكلم؟")
        case .funnelTitle: return ("From 100 orders to money in the bank", "من ١٠٠ أوردر لحد الفلوس اللي في إيدك")
        case .ordersPlaced: return ("Orders placed", "أوردرات اتعملت")
        case .confirmed: return ("Confirmed", "اتأكد")
        }
    }
}
