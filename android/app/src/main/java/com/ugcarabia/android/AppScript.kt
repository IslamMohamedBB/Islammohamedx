package com.ugcarabia.android

/** Script injected into every ugc-arabia.com page the app opens. */
object AppScript {
    const val JS = """
(function () {
  if (window.__ugcaApp) return; window.__ugcaApp = true;
  try { Object.defineProperty(navigator, 'standalone', { get: function () { return true; } }); } catch (e) {}
  try {
    navigator.share = function (data) {
      data = data || {};
      try { UGCANative.share(data.title || '', data.text || '', data.url || ''); } catch (e) {}
      return Promise.resolve();
    };
    navigator.canShare = function () { return true; };
  } catch (e) {}
  window.UGCAApp = { platform: 'android', share: function (d) { navigator.share(d); } };
  var css = [
    'html.in-android-app .mdock-launcher{display:none!important}',
    'html.in-android-app .social-auth,html.in-android-app .social-auth + .divider-text{display:none!important}',
    'html.in-android-app a[href^="/auth/google"],html.in-android-app a[href^="/auth/facebook"]{display:none!important}',
    'html.in-android-app a[href="/install-app"],html.in-android-app a[href^="/install-app?"],html.in-android-app .pwa-sheet{display:none!important}',
    'html.in-android-app a[href="/pro"],html.in-android-app a[href^="/pro?"],html.in-android-app a[href^="/pro#"],html.in-android-app a[href^="/pro/checkout"],html.in-android-app a[href="/business/pro"],html.in-android-app a[href^="/business/pro?"],html.in-android-app a[href^="/business/pro#"],html.in-android-app a[href^="/business/pro/checkout"],html.in-android-app a[href^="/blackfriday"],html.in-android-app a[href^="https://ugc-arabia.com/pro"],html.in-android-app a[href^="https://ugc-arabia.com/business/pro"],html.in-android-app a[href*="ipn.eg"]{display:none!important}',
    'html.in-android-app body{-webkit-tap-highlight-color:transparent}'
  ].join('\n');
  var add = function () {
    var root = document.documentElement;
    if (!root) return false;
    root.classList.add('in-android-app', 'is-standalone');
    if (!document.getElementById('ugca-app-css')) {
      var st = document.createElement('style'); st.id = 'ugca-app-css'; st.textContent = css;
      (document.head || root).appendChild(st);
    }
    return true;
  };
  if (!add()) document.addEventListener('readystatechange', add, { once: true });
  document.addEventListener('DOMContentLoaded', function () {
    var st = document.getElementById('ugca-app-css');
    if (st && document.head && st.parentNode !== document.head) document.head.appendChild(st);
  });
})();
"""
}
