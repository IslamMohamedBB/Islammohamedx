/* e3lan.ctrlsolutions-eg.com */
(function () {
  "use strict";
  var WA = "https://wa.me/islammohamedx?text=";
  var fmt = function (n) { return n.toLocaleString("en-US"); };
  /* a number typed in Arabic or English digits */
  var num = function (s) {
    return parseFloat(s.replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); }).replace(/٫/g, ".").replace(/[^\d.]/g, ""));
  };
  var egp = function (n) { n = Math.round(n); return n < 0 ? "خسارة " + fmt(-n) + "ج" : fmt(n) + "ج"; };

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

  /* restaurants and shops pages: what a discount does to the profit of one dish (or piece: data-u1.. words) */
  var offer = document.querySelector("[data-offer]");
  if (offer) {
    var oin = offer.querySelectorAll("input"), oout = offer.querySelectorAll("dd"), ow = offer.dataset;
    var dish = function (n) {
      return n === 1 ? (ow.u1 || "طبق واحد") : n === 2 ? (ow.u2 || "طبقين") : fmt(n) + " " + (n < 11 ? (ow.u3 || "أطباق") : (ow.u11 || "طبق"));
    };
    offer.addEventListener("input", function () {
      var p = num(oin[0].value), c = num(oin[1].value), d = num(oin[2].value);
      var ok = p > 0 && c >= 0 && d >= 0 && d < 100, a = p - c, b = p * (1 - d / 100) - c;
      oout[0].textContent = ok ? egp(a) : "اكتب أرقامك";
      oout[1].textContent = ok ? egp(b) : "";
      oout[2].textContent = !ok ? "" : a <= 0 ? "السعر أقل من التكلفة أصلًا" : b <= 0 ? (ow.loss || "بتخسر في كل طبق") : dish(Math.ceil(a * 10 / b - 1e-9));
    });
  }

  /* selling online page: profit of cash-on-delivery orders after returns and ads (per 10 orders shipped) */
  var cod = document.querySelector("[data-cod]");
  if (cod) {
    var cin = cod.querySelectorAll("input"), cout = cod.querySelectorAll("dd");
    cod.addEventListener("input", function () {
      var v = [].map.call(cin, function (x) { return num(x.value) || 0; });
      var ok = v[0] > 0 && v[3] < 10;
      var got = 10 - v[3], before = got * (v[0] - v[1] - v[2]) - v[3] * v[4], net = before - 10 * v[5];
      cout[0].textContent = ok ? egp(net) : "اكتب أرقامك";
      cout[1].textContent = ok ? egp(net / got) : "";
      cout[2].textContent = !ok ? "" : before > 0 ? egp(Math.floor(before / 10)) : "بتخسر حتى من غير إعلان";
    });
  }

  /* sizes page: fit a picture to a size on the visitor's own device (nothing is uploaded) */
  var rz = document.querySelector("[data-resize]");
  if (rz && window.URL && HTMLCanvasElement.prototype.toBlob) {
    var rsel = rz.querySelectorAll("select"), rmsg = rz.querySelector("[role=status]"), rout = rz.querySelector("[data-out]");
    var rimg = new Image(), rlink = rout.querySelector("a"), pic = null, made = "";
    rimg.alt = "صورتك بعد ما اتظبطت على المقاس";
    rimg.setAttribute("data-save", "");
    rout.insertBefore(rimg, rlink);
    var draw = function () {
      if (!pic) return;
      var wh = rsel[0].value.split("x"), W = +wh[0], H = +wh[1], w = pic.naturalWidth, h = pic.naturalHeight;
      var fill = rsel[1].value === "fill", cv = document.createElement("canvas"), cx = cv.getContext("2d");
      var put = function (src, sw, sh, k) { cx.drawImage(src, (W - sw * k) / 2, (H - sh * k) / 2, sw * k, sh * k); };
      cv.width = W; cv.height = H;
      cx.imageSmoothingQuality = "high";
      cx.fillStyle = "#fff";
      cx.fillRect(0, 0, W, H);
      if (!fill) {
        /* soft background: a tiny copy of the picture scaled up, works in every browser */
        var t = document.createElement("canvas"), k = 24 / Math.max(w, h);
        t.width = Math.max(1, Math.round(w * k)); t.height = Math.max(1, Math.round(h * k));
        t.getContext("2d").drawImage(pic, 0, 0, t.width, t.height);
        put(t, t.width, t.height, Math.max(W / t.width, H / t.height) * 1.2);
      }
      var cover = Math.max(W / w, H / h), s = fill ? cover : Math.min(W / w, H / h);
      put(pic, w, h, s);
      var cut = Math.round((1 - Math.min(W / (w * cover), H / (h * cover))) * 100);
      var msg = "صورتك الأصلية \u2066" + w + " × " + h + "\u2069 بكسل. ";
      if (fill) msg += cut > 1 ? "اتقص منها " + cut + "% من " + (W / w > H / h ? "فوق وتحت" : "الجناب") + ". " : "مناسبة للمقاس ومتقصش منها حاجة. ";
      if (s > 1.4) msg += "الصورة أصغر من المقاس، فممكن تطلع مغبّشة. لو عندك نسخة أكبر استخدمها.";
      rmsg.textContent = msg;
      cv.toBlob(function (b) {
        if (!b) return;
        if (made) URL.revokeObjectURL(made);
        made = URL.createObjectURL(b);
        rimg.src = made; rimg.width = W; rimg.height = H;
        rlink.href = made; rlink.download = "photo-" + W + "x" + H + ".jpg";
        rout.hidden = false;
      }, "image/jpeg", 0.92);
    };
    rz.hidden = false;
    rz.querySelector("input").addEventListener("change", function (e) {
      var f = e.target.files && e.target.files[0];
      if (!f) return;
      var im = new Image(), u = URL.createObjectURL(f);
      im.onload = function () { pic = im; draw(); };
      im.onerror = function () { pic = null; rout.hidden = true; rmsg.textContent = "الصورة دي مش بتفتح في المتصفح. جرّب صورة JPG أو PNG."; };
      im.src = u;
    });
    rsel[0].addEventListener("change", draw);
    rsel[1].addEventListener("change", draw);
    rlink.addEventListener("click", function () {
      try { if (typeof gtag === "function") gtag("event", "resize_image", { size: rsel[0].value }); } catch (e) {}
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
    if (e.target && e.target.tagName === "IMG" && !e.target.hasAttribute("data-save")) e.preventDefault();
  });
  document.addEventListener("dragstart", function (e) {
    if (e.target && e.target.tagName === "IMG") e.preventDefault();
  });
})();
