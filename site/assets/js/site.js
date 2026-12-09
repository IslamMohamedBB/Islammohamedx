/* CTRL Solutions — site.js */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement, body = doc.body;
  var CFG = window.CTRL || {};
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isAr = root.lang === "ar";

  function track(name, params) {
    try { if (typeof window.gtag === "function") window.gtag("event", name, params || {}); } catch (e) {}
  }

  /* header state */
  var hdr = doc.querySelector(".hdr");
  function onScroll() { if (hdr) hdr.classList.toggle("is-solid", window.scrollY > 12); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* mobile menu */
  var menuBtn = doc.querySelector(".menu-btn"), nav = doc.getElementById("nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); }
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.focus(); }
    });
  }

  /* services keyboard (tabs) */
  var tabs = [].slice.call(doc.querySelectorAll(".kbd [role=tab]"));
  function selectTab(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      t.classList.toggle("is-lit", on);
      var p = doc.getElementById(t.getAttribute("aria-controls"));
      if (p) p.hidden = !on;
    });
    if (focus) tab.focus();
  }
  function press(el) {
    if (!el || reduce) return;
    el.classList.add("is-down");
    setTimeout(function () { el.classList.remove("is-down"); }, 140);
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { press(t); selectTab(t); track("select_service", { service: t.dataset.id }); });
    t.addEventListener("keydown", function (e) {
      var k = e.key, n = tabs.length, j = -1;
      if (k === "ArrowRight") j = (i + 1) % n;
      else if (k === "ArrowLeft") j = (i - 1 + n) % n;
      else if (k === "Home") j = 0;
      else if (k === "End") j = n - 1;
      if (j > -1) { e.preventDefault(); selectTab(tabs[j], true); }
    });
  });
  var kbd = doc.querySelector(".kbd");
  if (kbd) {
    // plain letter keys (no modifiers) choose a service while focus is inside the keyboard
    kbd.addEventListener("keydown", function (e) {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      var L = (e.key || "").toUpperCase();
      var t = tabs.filter(function (x) { return x.dataset.key === L; })[0];
      if (t) { e.preventDefault(); press(t); selectTab(t, true); }
    });
  }
  // links like #services?s=video or [data-svc]
  doc.addEventListener("click", function (e) {
    var a = e.target.closest("[data-svc]");
    if (!a) return;
    var t = tabs.filter(function (x) { return x.dataset.id === a.dataset.svc; })[0];
    if (t) selectTab(t);
  });

  /* hero combo cycle */
  var combo = doc.querySelector(".combo");
  if (combo && CFG.combo && CFG.combo.length) {
    var ctrlKey = combo.querySelector("[data-ctrl]"), letterKey = combo.querySelector("[data-letter]");
    var title = combo.querySelector("[data-combo-title]"), desc = combo.querySelector("[data-combo-desc]");
    var dots = [].slice.call(combo.querySelectorAll(".combo-dots i"));
    var idx = 0, timer = null, paused = false;
    var label = combo.querySelector(".combo-label");
    function show(i) {
      var c = CFG.combo[i];
      letterKey.textContent = c.k; title.textContent = c.t; desc.textContent = c.d;
      dots.forEach(function (d, j) { d.classList.toggle("on", j === i); });
    }
    function step() {
      if (paused || doc.hidden) return;
      idx = (idx + 1) % CFG.combo.length;
      ctrlKey.classList.add("is-down");
      if (label) label.classList.add("is-swap");
      setTimeout(function () { letterKey.classList.add("is-down"); show(idx); if (label) label.classList.remove("is-swap"); }, 220);
      setTimeout(function () { letterKey.classList.remove("is-down"); ctrlKey.classList.remove("is-down"); }, 560);
    }
    show(0);
    if (!reduce) setTimeout(function () { timer = setInterval(step, 2900); }, 1600);
    combo.addEventListener("mouseenter", function () { paused = true; });
    combo.addEventListener("mouseleave", function () { paused = false; });
    combo.addEventListener("click", function () {
      var c = CFG.combo[idx];
      var t = tabs.filter(function (x) { return x.dataset.key === c.k; })[0];
      if (t) { selectTab(t); var s = doc.getElementById("services"); if (s) s.scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); }
    });
  }


  /* segmented tabs: proof board and work types */
  [].slice.call(doc.querySelectorAll(".seg")).forEach(function (seg) {
    var btns = [].slice.call(seg.querySelectorAll("[role=tab]")), ink = seg.querySelector(".seg-ink");
    if (!btns.length) return;
    var place = function (b) {
      if (!ink || !b) return;
      ink.style.width = b.offsetWidth + "px";
      ink.style.transform = "translateX(" + b.offsetLeft + "px)";
    };
    var pick = function (b, focus) {
      btns.forEach(function (x) {
        var on = x === b, p = doc.getElementById(x.getAttribute("aria-controls"));
        x.setAttribute("aria-selected", on ? "true" : "false");
        x.tabIndex = on ? 0 : -1;
        if (p) {
          var was = p.hidden;
          p.hidden = !on;
          if (on && was) {
            p.classList.remove("is-enter"); void p.offsetWidth; p.classList.add("is-enter");
            [].slice.call(p.querySelectorAll("[data-rv]")).forEach(function (el) { el.classList.add("rv-in"); });
          }
        }
      });
      place(b);
      if (focus) b.focus();
    };
    btns.forEach(function (b, i) {
      b.addEventListener("click", function () { pick(b); track("select_tab", { tab: b.id }); });
      b.addEventListener("keydown", function (e) {
        var n = btns.length, k = e.key, j = -1, fwd = isAr ? "ArrowLeft" : "ArrowRight", back = isAr ? "ArrowRight" : "ArrowLeft";
        if (k === fwd) j = (i + 1) % n; else if (k === back) j = (i - 1 + n) % n; else if (k === "Home") j = 0; else if (k === "End") j = n - 1;
        if (j > -1) { e.preventDefault(); pick(btns[j], true); }
      });
    });
    pick(btns[0]);
    window.addEventListener("resize", function () { place(seg.querySelector("[aria-selected=true]")); });
    if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(function () { place(seg.querySelector("[aria-selected=true]")); });
  });

  /* reveal on scroll */
  var rv = [].slice.call(doc.querySelectorAll("[data-rv]"));
  if (rv.length) {
    if (reduce || !("IntersectionObserver" in window)) {
      rv.forEach(function (el) { el.classList.add("rv-in"); });
    } else {
      var rio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          rio.unobserve(en.target);
          en.target.classList.add("rv-in");
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
      rv.forEach(function (el) { rio.observe(el); });
    }
  }

  /* active section in the nav */
  var navLinks = [].slice.call(doc.querySelectorAll('.nav a[href^="#"]'));
  if (navLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    navLinks.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var secs = Object.keys(byId).map(function (id) { return doc.getElementById(id); }).filter(Boolean);
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var a = byId[en.target.id];
        if (!a) return;
        if (en.isIntersecting) {
          navLinks.forEach(function (x) { x.removeAttribute("aria-current"); });
          a.setAttribute("aria-current", "true");
        } else if (a.getAttribute("aria-current")) {
          a.removeAttribute("aria-current");
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    secs.forEach(function (el) { sio.observe(el); });
  }

  /* cursor spotlight on cards */
  if (!reduce && window.matchMedia && window.matchMedia("(hover: hover)").matches) {
    doc.addEventListener("pointermove", function (e) {
      var c = e.target.closest && e.target.closest(".spot");
      if (!c) return;
      var r = c.getBoundingClientRect();
      c.style.setProperty("--mx", (e.clientX - r.left) + "px");
      c.style.setProperty("--my", (e.clientY - r.top) + "px");
    }, { passive: true });
  }

  /* studio strip arrows */
  var strip = doc.querySelector(".strip");
  if (strip) {
    var sb = [].slice.call(doc.querySelectorAll(".strip-btn"));
    var upd = function () {
      var max = strip.scrollWidth - strip.clientWidth, x = Math.abs(strip.scrollLeft);
      sb.forEach(function (b) {
        var d = +b.getAttribute("data-strip");
        b.disabled = d < 0 ? x < 4 : x > max - 4;
      });
    };
    sb.forEach(function (b) {
      b.addEventListener("click", function () {
        var d = +b.getAttribute("data-strip"), card = strip.querySelector("a");
        var w = card ? card.getBoundingClientRect().width + 18 : 300;
        strip.scrollBy({ left: d * w * (isAr ? -1 : 1), behavior: reduce ? "auto" : "smooth" });
      });
    });
    strip.addEventListener("scroll", upd, { passive: true });
    window.addEventListener("resize", upd);
    upd();
  }

  /* portfolio images: block the right-click / drag "save image" shortcut */
  doc.addEventListener("contextmenu", function (e) { if (e.target && e.target.tagName === "IMG") e.preventDefault(); });
  doc.addEventListener("dragstart", function (e) { if (e.target && e.target.tagName === "IMG") e.preventDefault(); });

  /* holiday season: red bar, snow and santa hats — on until 10 Jan 2027 (Cairo time), then switches itself off */
  (function () {
    var now = Date.now(), end = Date.parse("2027-01-10T00:00:00+02:00");
    if (now >= end || /[?&]noxmas\b/.test(location.search)) return;
    root.classList.add("xmas");
    var msgs = isAr
      ? ["كل سنة وانتم طيبين من CTRL Solutions", "بتخطط لـ 2027؟ ابدأ مشروعك دلوقتي", "إعلانات، محتوى، فيديو ومتاجر في مكان واحد", "كلمنا على واتساب"]
      : ["Happy holidays from CTRL Solutions", "Planning 2027? Start your project now", "Ads, content, video and stores in one place", "Chat with us on WhatsApp"];
    var bar = doc.createElement("a");
    bar.className = "xmas-bar"; var wl = doc.querySelector('a[href*="wa.me/"]'); bar.href = wl ? wl.href : "https://wa.me/islammohamedx"; bar.target = "_blank"; bar.rel = "noopener";
    bar.setAttribute("data-ev", "click_whatsapp"); bar.setAttribute("data-label", "holiday-bar");
    var row = msgs.concat(msgs).map(function (m) { return "<span>" + m + "</span>"; }).join("");
    bar.innerHTML = '<div class="xmas-track">' + row + '</div><div class="xmas-track" aria-hidden="true">' + row + "</div>";
    doc.body.insertBefore(bar, doc.body.firstChild);

    var hat = '<svg class="xmas-hat" viewBox="0 0 64 52" aria-hidden="true"><path d="M8 38C14 18 30 4 50 8c6 1 9 6 8 12-1 5-5 6-8 4-5-4-14-3-20 4-5 6-7 12-7 14z" fill="#d42a35"/><path d="M50 8c6 1 9 6 8 12" fill="none" stroke="#a51d27" stroke-width="2"/><rect x="2" y="36" width="34" height="11" rx="5.5" fill="#fff"/><circle cx="55" cy="25" r="6.5" fill="#fff"/></svg>';
    [].slice.call(doc.querySelectorAll(".combo, .site, .papp, .sys")).forEach(function (el) { el.insertAdjacentHTML("beforeend", hat); });

    if (reduce) return;
    var c = doc.createElement("canvas"); c.className = "xmas-snow"; c.setAttribute("aria-hidden", "true"); doc.body.appendChild(c);
    var ctx = c.getContext("2d"), W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), flakes = [];
    function size() { W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); addEventListener("resize", size);
    var n = W < 700 ? 45 : 90;
    for (var i = 0; i < n; i++) flakes.push({ x: Math.random() * W, y: Math.random() * H, r: 1 + Math.random() * 2.6, s: 0.35 + Math.random() * 0.9, d: Math.random() * 6.28, o: 0.35 + Math.random() * 0.5 });
    var last = 0;
    (function tick(t) {
      requestAnimationFrame(tick);
      if (doc.hidden || t - last < 30) return; last = t;
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < flakes.length; i++) {
        var f = flakes[i]; f.y += f.s; f.d += 0.01; f.x += Math.sin(f.d) * 0.4;
        if (f.y > H + 5) { f.y = -5; f.x = Math.random() * W; }
        ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fillStyle = "rgba(255,255,255," + f.o + ")"; ctx.fill();
      }
    })(0);
  })();

  /* contact form */
  var form = doc.getElementById("brief");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = form.querySelector(".err");
      var name = form.elements.name.value.trim(), brand = form.elements.brand.value.trim(), msg = form.elements.message.value.trim();
      var needs = [].slice.call(form.querySelectorAll("input[name=need]:checked")).map(function (x) { return x.value; });
      if (!name || !brand) { err.textContent = isAr ? "اكتب اسمك واسم البراند." : "Add your name and your brand name."; (name ? form.elements.brand : form.elements.name).focus(); return; }
      err.textContent = "";
      var lines = isAr
        ? ["أهلًا CTRL Solutions،", "أنا " + name + " من براند " + brand + ".", needs.length ? "محتاج: " + needs.join("، ") : "", msg ? "\n" + msg : ""]
        : ["Hi CTRL Solutions,", "I'm " + name + " from " + brand + ".", needs.length ? "I need: " + needs.join(", ") : "", msg ? "\n" + msg : ""];
      var text = lines.filter(Boolean).join("\n");
      track("generate_lead", { method: CFG.wa ? "whatsapp" : "email", services: needs.join(",") });
      if (CFG.wa) {
        window.open("https://wa.me/" + CFG.wa + "?text=" + encodeURIComponent(text), "_blank", "noopener");
      } else {
        var subj = (isAr ? "مشروع جديد: " : "New project: ") + brand;
        window.location.href = "mailto:" + CFG.email + "?subject=" + encodeURIComponent(subj) + "&body=" + encodeURIComponent(text);
      }
    });
  }

  /* results: charts draw in and numbers count up once, when they scroll into view.
     Reduced motion or no IntersectionObserver: nothing changes, final values stay. */
  var boxes = [].slice.call(doc.querySelectorAll("[data-anim]"));
  if (boxes.length && !reduce && "IntersectionObserver" in window && window.requestAnimationFrame) {
    var fmt = function (c, v) {
      var s = v.toFixed(c.dec);
      if (c.comma) s = s.replace(/^\d+/, function (d) { return d.replace(/\B(?=(\d{3})+(?!\d))/g, ","); });
      return c.pre + s + c.suf;
    };
    // split "EGP 10.9M+" style text into prefix / number / suffix; keep the real value for screen readers
    var prep = function (el) {
      var final = el.textContent.trim(), m = final.match(/\d[\d,]*(?:\.\d+)?/);
      if (!m) return null;
      var num = m[0], c = {
        pre: final.slice(0, m.index), suf: final.slice(m.index + num.length), final: final,
        to: parseFloat(num.replace(/,/g, "")), dec: (num.split(".")[1] || "").length, comma: num.indexOf(",") > -1,
        delay: +el.getAttribute("data-delay") || 0, dur: +el.getAttribute("data-dur") || 1400,
        lin: el.getAttribute("data-ease") === "linear"
      };
      var out = doc.createElement("span"), sr = doc.createElement("span");
      out.setAttribute("aria-hidden", "true");
      sr.className = "vh"; sr.textContent = final;
      el.textContent = "";
      el.appendChild(out); el.appendChild(sr);
      c.out = out; out.textContent = fmt(c, 0);
      return c;
    };
    var run = function (c) {
      var t0 = null;
      var tick = function (now) {
        if (t0 === null) t0 = now;
        var p = (now - t0 - c.delay) / c.dur;
        if (p >= 1) { c.out.textContent = c.final; return; }
        if (p > 0) c.out.textContent = fmt(c, c.to * (c.lin ? p : 1 - Math.pow(1 - p, 4)));
        requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };
    root.classList.add("anim-on");
    boxes.forEach(function (box) {
      box._counts = [].slice.call(box.querySelectorAll("[data-count]")).map(prep).filter(Boolean);
      // the meter squares light up one after another: spend first, then sales
      [].slice.call(box.querySelectorAll(".tiles")).forEach(function (row, r) {
        var on = row.querySelectorAll("i.on"), base = r ? 150 : 0, step = r ? 11 : 18;
        for (var k = 0; k < on.length; k++) on[k].style.setProperty("--d", (base + k * step) + "ms");
      });
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        en.target.classList.add("is-in");
        en.target._counts.forEach(run);
      });
    }, { threshold: 0.2, rootMargin: "0px 0px -6% 0px" });
    boxes.forEach(function (b) { io.observe(b); });
  }

  /* proof screenshots lightbox */
  var lb = doc.getElementById("lightbox");
  var lbImg = doc.getElementById("lightbox-img"), lbCap = doc.getElementById("lightbox-cap");
  doc.addEventListener("click", function (e) {
    var b = e.target.closest("[data-shot]");
    if (!b) return;
    var file = b.getAttribute("data-shot"), src = "/assets/proof/" + file + ".w.webp";
    var thumb = doc.querySelector('.shot[data-shot="' + file + '"] img');
    var cap = thumb ? thumb.alt : "";
    track("view_proof", { shot: file });
    if (lb && typeof lb.showModal === "function") {
      lbImg.src = src; lbImg.alt = cap; lbCap.textContent = cap;
      lb.showModal();
    } else {
      window.open(src, "_blank", "noopener");
    }
  });
  if (lb) lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });

  /* outbound + channel tracking */
  doc.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-ev]");
    if (a) track(a.dataset.ev, { link_url: a.href, label: a.dataset.label || "" });
  });

  /* language hint */
  var hint = doc.getElementById("lang-hint");
  if (hint) {
    var key = "ctrl_lang_hint";
    var nav0 = (navigator.languages && navigator.languages[0]) || navigator.language || "";
    var wantsAr = /^ar/i.test(nav0);
    var dismissed = false;
    try { dismissed = localStorage.getItem(key) === "1"; } catch (e) {}
    if (!dismissed && ((isAr && !wantsAr) || (!isAr && wantsAr))) hint.hidden = false;
    hint.querySelector("button").addEventListener("click", function () {
      hint.hidden = true;
      try { localStorage.setItem(key, "1"); } catch (e) {}
    });
  }
})();
