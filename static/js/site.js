/* e3lan.ctrlsolutions-eg.com */
(function () {
  "use strict";
  var WA = "https://wa.me/islammohamedx?text=";
  var fmt = function (n) { return n.toLocaleString("en-US"); };

  function track(label, kind) {
    try {
      if (typeof fbq === "function") {
        var v = parseInt(String(label || "").replace(/,/g, ""), 10);
        var d = { content_name: label || "", content_category: location.pathname };
        if (v > 0) { d.value = v; d.currency = "EGP"; }
        fbq("track", kind === "form" ? "Lead" : "Contact", d);
      }
    } catch (e) {}
    try {
      if (typeof gtag === "function") {
        gtag("event", "generate_lead", { method: "whatsapp", package: label || "", page_path: location.pathname });
      }
    } catch (e) {}
  }

  /* receipt tabs: total is all-inclusive, our fee is 20% of the ad spend */
  var rc = document.querySelector("[data-receipt]");
  if (rc) {
    var tabs = rc.querySelectorAll("[role=tab]");
    var ad = rc.querySelector("[data-ad]");
    var fee = rc.querySelector("[data-fee]");
    var tot = rc.querySelector("[data-sum]");
    var go = rc.querySelector("[data-go]");
    var pick = function (btn) {
      var t = parseInt(btn.getAttribute("data-total"), 10);
      var a = Math.round(t / 1.2);
      tabs.forEach(function (b) {
        var on = b === btn;
        b.setAttribute("aria-selected", on ? "true" : "false");
        b.tabIndex = on ? 0 : -1;
      });
      ad.textContent = fmt(a) + "ج";
      fee.textContent = fmt(t - a) + "ج";
      tot.textContent = fmt(t) + "ج";
      go.setAttribute("data-pkg", String(t));
      go.href = WA + encodeURIComponent("أهلاً CTRL Solutions 👋 عايز باقة الـ " + fmt(t) + " جنيه في الأسبوع. نشاطي: ");
      go.querySelector("span").textContent = "ابدأ باقة الـ " + fmt(t);
    };
    tabs.forEach(function (b, i) {
      b.addEventListener("click", function () { pick(b); });
      b.addEventListener("keydown", function (e) {
        var k = e.key, n = null;
        if (k === "ArrowLeft") n = tabs[(i + 1) % tabs.length];
        if (k === "ArrowRight") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (n) { e.preventDefault(); n.focus(); pick(n); }
      });
    });
  }

  /* lead form: collect the business details and open WhatsApp with a ready message */
  document.querySelectorAll("[data-lead]").forEach(function (f) {
    var err = f.querySelector(".lerr");
    var fail = function (el, msg) {
      el.setAttribute("aria-invalid", "true");
      err.textContent = msg;
      err.hidden = false;
      el.focus();
    };
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      f.querySelectorAll("[aria-invalid]").forEach(function (x) { x.removeAttribute("aria-invalid"); });
      err.hidden = true;
      var brand = f.brand.value.trim();
      var page = f.page.value.trim();
      var phone = f.phone.value.replace(/[\s\-()]/g, "")
        .replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); });
      if (!brand) return fail(f.brand, "اكتب اسم البراند أو النشاط.");
      if (!/^(\+?20|0020)?0?1[0125]\d{8}$/.test(phone)) return fail(f.phone, "اكتب رقم موبايل مصري صحيح، زي 01012345678.");
      if (page && !/^https?:\/\//i.test(page)) page = "https://" + page;
      var pkg = f.pkg.value;
      var lines = [
        "أهلاً CTRL Solutions 👋 عايز أعمل إعلان ممول.",
        "",
        "اسم البراند: " + brand,
        "لينك الصفحة: " + (page || "لسه مفيش"),
        "رقم التواصل: " + phone,
        "الباقة: " + (pkg ? pkg + " جنيه في الأسبوع" : "لسه مش عارف"),
        "عايز: " + f.goal.value
      ];
      /* tells us which page brought the lead */
      var src = f.getAttribute("data-src");
      if (src) lines.push("شفت صفحة: " + src);
      track(pkg || "form", "form");
      var url = WA + encodeURIComponent(lines.join("\n"));
      var w = window.open(url, "_blank");
      if (!w) location.href = url;
    });
  });

  /* package buttons fill the form instead of opening WhatsApp empty */
  var form = document.querySelector("[data-lead]");
  if (form) {
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest(".pk .btn, [data-go]");
      if (!b) return;
      var v = (b.getAttribute("data-pkg") || "").replace(/\B(?=(\d{3})+(?!\d))/g, ",");
      if (form.pkg.querySelector('option[value="' + v + '"]')) {
        e.preventDefault();
        e.stopImmediatePropagation();
        form.pkg.value = v;
        document.getElementById("contact").scrollIntoView({ behavior: "smooth", block: "start" });
        setTimeout(function () { form.brand.focus({ preventScroll: true }); }, 450);
      }
    }, true);
  }

  /* packages page: orders needed to cover each package */
  var cal = document.querySelector("[data-calc]");
  if (cal) {
    var pin = cal.querySelector("input");
    var num = function (s) {
      return parseFloat(s.replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); }).replace(/٫/g, ".").replace(/[^\d.]/g, ""));
    };
    var ord = function (n) {
      return n === 1 ? "أوردر واحد" : n === 2 ? "أوردرين" : fmt(n) + (n < 11 ? " أوردرات" : " أوردر");
    };
    pin.addEventListener("input", function () {
      var p = num(pin.value);
      cal.querySelectorAll("tr[data-total]").forEach(function (r) {
        var n = p > 0 ? Math.ceil(+r.getAttribute("data-total") / p) : 0;
        r.querySelector("[data-n]").textContent = n ? ord(n) : "اكتب مكسبك";
        r.querySelector("[data-d]").textContent = n ? ord(Math.ceil(n / 7)) : "";
      });
    });
  }

  /* ready ad texts: copy button */
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    var q = b.closest("figure").querySelector("blockquote"), back;
    b.hidden = false;
    var done = function () {
      b.textContent = "اتنسخ";
      b.classList.add("ok");
      clearTimeout(back);
      back = setTimeout(function () { b.textContent = "نسخ"; b.classList.remove("ok"); }, 1800);
      try { if (typeof gtag === "function") gtag("event", "copy_ad_text", { template: b.getAttribute("data-copy") }); } catch (e) {}
    };
    var old = function () {
      var r = document.createRange(), s = getSelection();
      r.selectNodeContents(q); s.removeAllRanges(); s.addRange(r);
      try { if (document.execCommand("copy")) { s.removeAllRanges(); done(); } } catch (e) {}
    };
    b.addEventListener("click", function () {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(q.innerText.trim()).then(done, old);
      else old();
    });
  });

  /* WhatsApp click tracking */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href^='https://wa.me/']");
    if (a) track(a.getAttribute("data-pkg"));
  });

  /* portfolio images are watermarked; keep casual saving off */
  document.addEventListener("contextmenu", function (e) {
    if (e.target && e.target.tagName === "IMG") e.preventDefault();
  });
  document.addEventListener("dragstart", function (e) {
    if (e.target && e.target.tagName === "IMG") e.preventDefault();
  });
})();
