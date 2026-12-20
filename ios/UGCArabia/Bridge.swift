import Foundation

/// Scripts the app injects into ugc-arabia.com pages.
enum Bridge {
    static let handlers = ["ugcaShare", "ugcaState", "ugcaHaptic"]

    /// Runs before the page's own scripts.
    static let documentStart = #"""
    (function () {
      if (window.__ugcaApp) return; window.__ugcaApp = true;
      var post = function (name, body) {
        try { window.webkit.messageHandlers[name].postMessage(body || {}); } catch (e) {}
      };
      // the site treats the app like an installed app: no "install the app" prompts
      try { Object.defineProperty(navigator, 'standalone', { get: function () { return true; } }); } catch (e) {}
      // Web Share API -> the native iOS share sheet
      try {
        navigator.share = function (data) {
          data = data || {};
          post('ugcaShare', { title: data.title || '', text: data.text || '', url: data.url || '' });
          return Promise.resolve();
        };
        navigator.canShare = function () { return true; };
      } catch (e) {}
      window.UGCAApp = { platform: 'ios', share: function (d) { navigator.share(d); }, haptic: function () { post('ugcaHaptic'); } };
      var css = [
        'html.in-ios-app .bottom-nav{display:none!important}',
        'html.in-ios-app .mdock-launcher{display:none!important}',
        'html.in-ios-app .social-auth,html.in-ios-app .social-auth + .divider-text{display:none!important}',
        'html.in-ios-app a[href^="/auth/google"],html.in-ios-app a[href^="/auth/facebook"]{display:none!important}',
        'html.in-ios-app a[href="/install-app"],html.in-ios-app a[href^="/install-app?"],html.in-ios-app .pwa-sheet{display:none!important}',
        'html.in-ios-app a[href="/pro"],html.in-ios-app a[href^="/pro?"],html.in-ios-app a[href^="/pro#"],html.in-ios-app a[href^="/pro/checkout"],html.in-ios-app a[href="/business/pro"],html.in-ios-app a[href^="/business/pro?"],html.in-ios-app a[href^="/business/pro#"],html.in-ios-app a[href^="/business/pro/checkout"],html.in-ios-app a[href^="/blackfriday"],html.in-ios-app a[href^="https://ugc-arabia.com/pro"],html.in-ios-app a[href^="https://ugc-arabia.com/business/pro"],html.in-ios-app a[href*="ipn.eg"]{display:none!important}',
        'html.in-ios-app body{padding-bottom:0!important;-webkit-tap-highlight-color:transparent}'
      ].join('\n');
      var add = function () {
        var root = document.documentElement;
        if (!root) return false;
        root.classList.add('in-ios-app', 'is-standalone');
        if (!document.getElementById('ugca-app-css')) {
          var st = document.createElement('style'); st.id = 'ugca-app-css'; st.textContent = css;
          (document.head || root).appendChild(st);
        }
        return true;
      };
      if (!add()) document.addEventListener('readystatechange', add, { once: true });
    })();
    """#

    /// Runs when the page's HTML is parsed: reports sign-in state and unread messages to the native tab bar.
    static let documentEnd = #"""
    (function () {
      var post = function (body) { try { window.webkit.messageHandlers.ugcaState.postMessage(body); } catch (e) {} };
      var st = document.getElementById('ugca-app-css');
      if (st && st.parentNode !== document.head && document.head) document.head.appendChild(st);
      var read = function () {
        var nav = document.querySelector('.bottom-nav');
        var b = document.querySelector('.bottom-nav [data-unread="messages"], [data-unread="messages"]');
        var n = 0;
        if (b && !b.hidden) { n = parseInt((b.textContent || '').replace(/\D+/g, ''), 10) || 0; }
        var loggedIn = !!nav || !!document.querySelector('a[href="/logout"], form[action="/logout"]');
        post({ loggedIn: loggedIn, unread: n });
      };
      read();
      try {
        var t = null;
        new MutationObserver(function () { clearTimeout(t); t = setTimeout(read, 400); })
          .observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['hidden'] });
      } catch (e) {}
    })();
    """#
}
