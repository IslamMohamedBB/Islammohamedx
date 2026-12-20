/* CTRL Solutions service sites: web. / apps. / publish.ctrlsolutions-eg.com */
(function () {
  "use strict";
  var digits = function (s) { return s.replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); }); };

  function track(label, kind, value) {
    try {
      if (typeof fbq === "function") {
        var d = { content_name: label || "", content_category: location.hostname + location.pathname };
        if (value > 0) { d.value = value; d.currency = "EGP"; }
        fbq("track", kind === "form" ? "Lead" : "Contact", d);
      }
    } catch (e) {}
    try {
      if (typeof gtag === "function") {
        gtag("event", "generate_lead", { method: kind === "form" ? "whatsapp_form" : "whatsapp", label: label || "", page_path: location.pathname });
      }
    } catch (e) {}
  }

  /* lead form: every field with data-label goes into a ready WhatsApp message */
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
      var lines = [f.getAttribute("data-intro"), ""];
      var els = f.querySelectorAll("[data-label]"), first = "";
      for (var i = 0; i < els.length; i++) {
        var el = els[i], v = el.value.trim(), kind = el.getAttribute("data-kind");
        if (kind === "phone") {
          v = digits(v).replace(/[\s\-()]/g, "");
          if (!/^(\+?20|0020)?0?1[0125]\d{8}$/.test(v)) return fail(el, "اكتب رقم موبايل مصري صحيح، زي 01012345678.");
        } else if (el.required && !v) {
          return fail(el, el.getAttribute("data-err") || "الخانة دي مطلوبة.");
        }
        if (kind === "url" && v && !/^https?:\/\//i.test(v)) v = "https://" + v;
        if (el.tagName === "SELECT" && !first) first = v;
        lines.push(el.getAttribute("data-label") + ": " + (v || el.getAttribute("data-empty") || "-"));
      }
      var src = f.getAttribute("data-src");
      if (src) lines.push("شفت صفحة: " + src);
      track(first || "form", "form", parseInt(f.getAttribute("data-value"), 10) || 0);
      var url = "https://wa.me/" + f.getAttribute("data-wa") + "?text=" + encodeURIComponent(lines.join("\n"));
      var w = window.open(url, "_blank");
      if (!w) location.href = url;
    });
  });

  /* tabs (publish tracker): switch the store, and the WhatsApp button follows */
  document.querySelectorAll("[data-tabs]").forEach(function (box) {
    var tabs = box.querySelectorAll("[role=tab]"), go = box.querySelector("[data-go]");
    var pick = function (btn) {
      tabs.forEach(function (b) {
        var on = b === btn;
        b.setAttribute("aria-selected", on ? "true" : "false");
        b.tabIndex = on ? 0 : -1;
        document.getElementById(b.getAttribute("aria-controls")).hidden = !on;
      });
      if (go && btn.getAttribute("data-msg")) {
        go.href = "https://wa.me/islammohamedx?text=" + encodeURIComponent(btn.getAttribute("data-msg"));
      }
    };
    tabs.forEach(function (b, i) {
      b.addEventListener("click", function () { pick(b); });
      b.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowLeft") n = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowRight") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (n) { e.preventDefault(); n.focus(); pick(n); }
      });
    });
  });

  /* WhatsApp click tracking */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href^='https://wa.me/']");
    if (a) track(a.getAttribute("data-pkg"), "click", 0);
  });

  /* portfolio images are watermarked; keep casual saving off */
  document.addEventListener("contextmenu", function (e) {
    if (e.target && e.target.tagName === "IMG") e.preventDefault();
  });
  document.addEventListener("dragstart", function (e) {
    if (e.target && e.target.tagName === "IMG") e.preventDefault();
  });
})();
