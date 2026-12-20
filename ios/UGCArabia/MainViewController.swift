import UIKit
import WebKit
import SafariServices
import Network

/// The app: the UGC ARABIA platform in a WKWebView with a native tab bar, pull-to-refresh,
/// an offline screen, the native share sheet, camera/photo access for uploads and verification,
/// and unread-message badges mirrored from the site.
final class MainViewController: UIViewController {

    private struct Tab {
        let title: String
        let symbol: String
        let path: String          // where the tab goes
        let prefixes: [String]    // paths that light this tab up
    }

    private let tabs: [Tab] = [
        Tab(title: "الرئيسية", symbol: "house", path: "/", prefixes: ["/dashboard"]),
        Tab(title: "Creators", symbol: "magnifyingglass", path: "/creators", prefixes: ["/creators", "/c/", "/ugc-creators"]),
        Tab(title: "الحملات", symbol: "briefcase", path: "/jobs", prefixes: ["/jobs"]),
        Tab(title: "المجتمع", symbol: "person.3", path: "/community", prefixes: ["/community"]),
        Tab(title: "الرسائل", symbol: "bubble.left.and.bubble.right", path: "/messages", prefixes: ["/messages"]),
    ]

    private var webView: WKWebView!
    private let tabBar = UITabBar()
    private let progress = UIProgressView(progressViewStyle: .bar)
    private let refresh = UIRefreshControl()
    private let offline = OfflineView()
    private let splash = UIView()
    private let monitor = NWPathMonitor()
    private var isOnline = true
    private var loggedIn = false
    private var observations: [NSKeyValueObservation] = []
    private var pendingURL: URL?
    private let haptic = UISelectionFeedbackGenerator()

    // MARK: - Lifecycle

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .white
        buildWebView()
        buildTabBar()
        buildChrome()
        startMonitor()
        // ad / analytics pixels on the site don't run inside the app (no cross-app tracking)
        Blocker.install(on: webView.configuration.userContentController) { [weak self] in
            guard let self else { return }
            if let p = self.pendingURL { self.pendingURL = nil; self.open(p) } else { self.load(AppConfig.url("/")) }
        }
    }

    override var preferredStatusBarStyle: UIStatusBarStyle { .darkContent }

    func open(_ url: URL) {
        guard isViewLoaded, webView != nil, Blocker.ready else { pendingURL = url; return }
        if AppConfig.isInternal(url) { load(url) } else { openExternal(url) }
    }

    private func load(_ url: URL) {
        offline.isHidden = true
        webView.load(URLRequest(url: url))
    }

    // MARK: - Web view

    private func buildWebView() {
        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.applicationNameForUserAgent = "UGCArabiaApp-iOS/\(Bundle.main.shortVersion) Mobile/15E148 Safari/604.1"
        config.websiteDataStore = .default()
        config.preferences.javaScriptCanOpenWindowsAutomatically = true
        if #available(iOS 14.0, *) { config.defaultWebpagePreferences.allowsContentJavaScript = true }

        let ucc = WKUserContentController()
        ucc.addUserScript(WKUserScript(source: Bridge.documentStart, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        ucc.addUserScript(WKUserScript(source: Bridge.documentEnd, injectionTime: .atDocumentEnd, forMainFrameOnly: true))
        let proxy = WeakScriptHandler(self)
        for name in Bridge.handlers { ucc.add(proxy, name: name) }
        config.userContentController = ucc

        webView = WKWebView(frame: .zero, configuration: config)
        webView.navigationDelegate = self
        webView.uiDelegate = self
        webView.allowsBackForwardNavigationGestures = true
        webView.allowsLinkPreview = false
        webView.scrollView.contentInsetAdjustmentBehavior = .automatic
        webView.isOpaque = false
        webView.backgroundColor = .white
        if #available(iOS 16.4, *) { webView.isInspectable = false }

        refresh.tintColor = Brand.gold
        refresh.addTarget(self, action: #selector(pullToRefresh), for: .valueChanged)
        webView.scrollView.refreshControl = refresh

        observations.append(webView.observe(\.estimatedProgress, options: [.new]) { [weak self] wv, _ in
            guard let self else { return }
            let p = Float(wv.estimatedProgress)
            self.progress.setProgress(p, animated: p > self.progress.progress)
            UIView.animate(withDuration: 0.25, delay: p >= 1 ? 0.3 : 0) { self.progress.alpha = p >= 1 ? 0 : 1 }
        })
        observations.append(webView.observe(\.url, options: [.new]) { [weak self] wv, _ in
            self?.syncTab(with: wv.url)
        })
    }

    private func buildTabBar() {
        let appearance = UITabBarAppearance()
        appearance.configureWithDefaultBackground()
        appearance.backgroundColor = UIColor.white.withAlphaComponent(0.96)
        let normal = appearance.stackedLayoutAppearance.normal
        normal.iconColor = UIColor(white: 0.42, alpha: 1)
        normal.titleTextAttributes = [.foregroundColor: UIColor(white: 0.42, alpha: 1), .font: UIFont.systemFont(ofSize: 10, weight: .semibold)]
        let selected = appearance.stackedLayoutAppearance.selected
        selected.iconColor = Brand.gold
        selected.titleTextAttributes = [.foregroundColor: Brand.ink, .font: UIFont.systemFont(ofSize: 10, weight: .bold)]
        normal.badgeBackgroundColor = UIColor(red: 0.86, green: 0.2, blue: 0.2, alpha: 1)
        tabBar.standardAppearance = appearance
        if #available(iOS 15.0, *) { tabBar.scrollEdgeAppearance = appearance }
        tabBar.semanticContentAttribute = .forceRightToLeft
        tabBar.items = tabs.enumerated().map { i, t in
            UITabBarItem(title: t.title,
                         image: UIImage(systemName: t.symbol),
                         selectedImage: UIImage(systemName: t.symbol + ".fill") ?? UIImage(systemName: t.symbol))
                .with(tag: i)
        }
        tabBar.selectedItem = tabBar.items?.first
        tabBar.delegate = self
    }

    private func buildChrome() {
        [webView, tabBar, progress, offline, splash].forEach {
            $0.translatesAutoresizingMaskIntoConstraints = false
            view.addSubview($0)
        }
        progress.progressTintColor = Brand.gold
        progress.trackTintColor = .clear
        offline.isHidden = true
        offline.onRetry = { [weak self] in self?.retry() }

        // launch hand-off: same look as LaunchScreen, faded out after the first page paints
        splash.backgroundColor = Brand.ink
        let logo = UIImageView(image: UIImage(named: "LaunchLogo"))
        logo.translatesAutoresizingMaskIntoConstraints = false
        splash.addSubview(logo)

        NSLayoutConstraint.activate([
            tabBar.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            tabBar.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            tabBar.bottomAnchor.constraint(equalTo: view.bottomAnchor),

            webView.topAnchor.constraint(equalTo: view.topAnchor),
            webView.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            webView.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            webView.bottomAnchor.constraint(equalTo: tabBar.topAnchor),

            progress.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor),
            progress.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            progress.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            progress.heightAnchor.constraint(equalToConstant: 2.5),

            offline.topAnchor.constraint(equalTo: view.topAnchor),
            offline.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            offline.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            offline.bottomAnchor.constraint(equalTo: tabBar.topAnchor),

            splash.topAnchor.constraint(equalTo: view.topAnchor),
            splash.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            splash.trailingAnchor.constraint(equalTo: view.trailingAnchor),
            splash.bottomAnchor.constraint(equalTo: view.bottomAnchor),
            logo.centerXAnchor.constraint(equalTo: splash.centerXAnchor),
            logo.centerYAnchor.constraint(equalTo: splash.centerYAnchor),
            logo.widthAnchor.constraint(equalToConstant: 160),
            logo.heightAnchor.constraint(equalToConstant: 160),
        ])
        // never keep the splash longer than a few seconds, even on a slow network
        DispatchQueue.main.asyncAfter(deadline: .now() + 6) { [weak self] in self?.hideSplash() }
    }

    private func hideSplash() {
        guard splash.superview != nil, splash.alpha > 0 else { return }
        UIView.animate(withDuration: 0.35, animations: { self.splash.alpha = 0 }) { _ in self.splash.removeFromSuperview() }
    }

    // MARK: - Network

    private func startMonitor() {
        monitor.pathUpdateHandler = { [weak self] path in
            DispatchQueue.main.async {
                guard let self else { return }
                let online = path.status == .satisfied
                let cameBack = online && !self.isOnline
                self.isOnline = online
                if cameBack && !self.offline.isHidden { self.retry() }
            }
        }
        monitor.start(queue: DispatchQueue(label: "net.monitor"))
    }

    private func retry() {
        offline.isHidden = true
        if webView.url != nil { webView.reload() } else { load(AppConfig.url("/")) }
    }

    @objc private func pullToRefresh() {
        haptic.selectionChanged()
        webView.reload()
    }

    // MARK: - Tabs

    private func syncTab(with url: URL?) {
        guard let url, AppConfig.isInternal(url) else { return }
        let path = url.path.isEmpty ? "/" : url.path
        var index: Int? = nil
        if path == "/" { index = 0 }
        else {
            for (i, t) in tabs.enumerated() where t.prefixes.contains(where: { path.hasPrefix($0) }) { index = i; break }
        }
        if let index, let item = tabBar.items?[index] { tabBar.selectedItem = item }
        else { tabBar.selectedItem = nil }
    }

    fileprivate func setUnread(_ count: Int) {
        tabBar.items?[4].badgeValue = count > 0 ? (count > 99 ? "99+" : String(count)) : nil
    }

    // MARK: - External

    private func openExternal(_ url: URL) {
        let scheme = url.scheme?.lowercased() ?? ""
        if scheme == "http" || scheme == "https" {
            let host = url.host?.lowercased() ?? ""
            // apps that have their own handler (WhatsApp, Instagram, TikTok…) open in the app when installed
            let appHosts = ["wa.me", "api.whatsapp.com", "chat.whatsapp.com", "instagram.com", "www.instagram.com",
                            "tiktok.com", "www.tiktok.com", "vm.tiktok.com", "facebook.com", "www.facebook.com",
                            "m.facebook.com", "fb.com", "youtube.com", "www.youtube.com", "youtu.be", "x.com",
                            "twitter.com", "t.me", "apps.apple.com", "play.google.com"]
            if appHosts.contains(host) {
                UIApplication.shared.open(url, options: [.universalLinksOnly: true]) { ok in
                    if !ok { self.presentSafari(url) }
                }
                return
            }
            presentSafari(url)
        } else {
            UIApplication.shared.open(url)
        }
    }

    private func presentSafari(_ url: URL) {
        let vc = SFSafariViewController(url: url)
        vc.preferredControlTintColor = Brand.ink
        vc.dismissButtonStyle = .close
        present(vc, animated: true)
    }

    fileprivate func share(text: String?, url: URL?, title: String?) {
        var items: [Any] = []
        if let text, !text.isEmpty { items.append(text) }
        if let url { items.append(url) }
        if items.isEmpty, let u = webView.url { items.append(u) }
        let vc = UIActivityViewController(activityItems: items, applicationActivities: nil)
        vc.popoverPresentationController?.sourceView = view
        vc.popoverPresentationController?.sourceRect = CGRect(x: view.bounds.midX, y: view.bounds.midY, width: 1, height: 1)
        present(vc, animated: true)
    }
}

// MARK: - Tab bar

extension MainViewController: UITabBarDelegate {
    func tabBar(_ tabBar: UITabBar, didSelect item: UITabBarItem) {
        haptic.selectionChanged()
        let tab = tabs[item.tag]
        var path = tab.path
        if item.tag == 0 && loggedIn { path = "/dashboard" }
        let current = webView.url?.path ?? ""
        if current == path {
            webView.scrollView.setContentOffset(CGPoint(x: 0, y: -webView.scrollView.adjustedContentInset.top), animated: true)
        } else {
            load(AppConfig.url(path))
        }
    }
}

// MARK: - Navigation

extension MainViewController: WKNavigationDelegate {
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                 decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let url = action.request.url else { return decisionHandler(.cancel) }
        let scheme = url.scheme?.lowercased() ?? ""

        if ["about", "blob", "data", "javascript"].contains(scheme) { return decisionHandler(.allow) }

        // embeds (YouTube / TikTok / Instagram players) load in their own frames
        if let frame = action.targetFrame, !frame.isMainFrame { return decisionHandler(.allow) }

        if AppConfig.isInternal(url) {
            // Google / Facebook block sign-in inside apps; the app uses email, phone or username sign-in
            if url.path.hasPrefix("/auth/google") || url.path.hasPrefix("/auth/facebook") {
                decisionHandler(.cancel)
                let a = UIAlertController(title: "سجّل الدخول بالإيميل",
                                          message: "جوه التطبيق سجّل الدخول بالإيميل أو رقم الموبايل أو اسم المستخدم. لو حسابك متسجّل بجوجل، اضغط «نسيت كلمة المرور» وعيّن كلمة مرور.",
                                          preferredStyle: .alert)
                a.addAction(UIAlertAction(title: "تمام", style: .default))
                present(a, animated: true)
                return
            }
            // memberships are not sold inside the iOS app; members who already have one keep all its features
            if Self.isPurchasePath(url.path) {
                decisionHandler(.cancel)
                let a = UIAlertController(title: nil, message: "الصفحة دي مش متاحة في تطبيق iPhone.", preferredStyle: .alert)
                a.addAction(UIAlertAction(title: "تمام", style: .default))
                present(a, animated: true)
                return
            }
            return decisionHandler(.allow)
        }

        decisionHandler(.cancel)
        openExternal(url)
    }

    func webView(_ webView: WKWebView, decidePolicyFor response: WKNavigationResponse,
                 decisionHandler: @escaping (WKNavigationResponsePolicy) -> Void) {
        decisionHandler(.allow)
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        refresh.endRefreshing()
        offline.isHidden = true
        hideSplash()
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        handle(error)
    }

    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        handle(error)
    }

    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.reload()
    }

    static func isPurchasePath(_ path: String) -> Bool {
        let p = path.hasSuffix("/") && path.count > 1 ? String(path.dropLast()) : path
        return ["/pro", "/pro/checkout", "/business/pro", "/business/pro/checkout", "/blackfriday"].contains(p)
    }

    private func handle(_ error: Error) {
        refresh.endRefreshing()
        hideSplash()
        let e = error as NSError
        if e.domain == NSURLErrorDomain && e.code == NSURLErrorCancelled { return }
        if e.domain == "WebKitErrorDomain" && e.code == 102 { return } // frame load interrupted (handled elsewhere)
        let offlineCodes: Set<Int> = [NSURLErrorNotConnectedToInternet, NSURLErrorNetworkConnectionLost,
                                      NSURLErrorTimedOut, NSURLErrorCannotFindHost, NSURLErrorCannotConnectToHost,
                                      NSURLErrorDNSLookupFailed, NSURLErrorInternationalRoamingOff, NSURLErrorDataNotAllowed]
        if e.domain == NSURLErrorDomain && offlineCodes.contains(e.code) {
            offline.isHidden = false
        }
    }
}

// MARK: - UI (new windows, alerts, camera)

extension MainViewController: WKUIDelegate {
    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                 for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let url = action.request.url {
            if AppConfig.isInternal(url) { load(url) } else { openExternal(url) }
        }
        return nil
    }

    func webView(_ webView: WKWebView, runJavaScriptAlertPanelWithMessage message: String,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping () -> Void) {
        let a = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "تمام", style: .default) { _ in completionHandler() })
        present(a, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptConfirmPanelWithMessage message: String,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (Bool) -> Void) {
        let a = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "إلغاء", style: .cancel) { _ in completionHandler(false) })
        a.addAction(UIAlertAction(title: "تأكيد", style: .default) { _ in completionHandler(true) })
        present(a, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptTextInputPanelWithPrompt prompt: String, defaultText: String?,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (String?) -> Void) {
        let a = UIAlertController(title: nil, message: prompt, preferredStyle: .alert)
        a.addTextField { $0.text = defaultText }
        a.addAction(UIAlertAction(title: "إلغاء", style: .cancel) { _ in completionHandler(nil) })
        a.addAction(UIAlertAction(title: "تمام", style: .default) { _ in completionHandler(a.textFields?.first?.text) })
        present(a, animated: true)
    }

    // live selfie for identity verification + voice notes in messages: iOS shows its own permission prompt
    @available(iOS 15.0, *)
    func webView(_ webView: WKWebView, requestMediaCapturePermissionFor origin: WKSecurityOrigin,
                 initiatedByFrame frame: WKFrameInfo, type: WKMediaCaptureType,
                 decisionHandler: @escaping (WKPermissionDecision) -> Void) {
        decisionHandler(origin.host == AppConfig.host || origin.host == "www." + AppConfig.host ? .grant : .deny)
    }
}

// MARK: - JS bridge

extension MainViewController: WKScriptMessageHandler {
    func userContentController(_ ucc: WKUserContentController, didReceive message: WKScriptMessage) {
        guard message.frameInfo.isMainFrame,
              let origin = message.frameInfo.request.url, AppConfig.isInternal(origin) || origin.scheme == "about" else { return }
        let body = message.body as? [String: Any] ?? [:]
        switch message.name {
        case "ugcaShare":
            share(text: body["text"] as? String ?? body["title"] as? String,
                  url: (body["url"] as? String).flatMap { URL(string: $0, relativeTo: webView.url)?.absoluteURL },
                  title: body["title"] as? String)
        case "ugcaState":
            loggedIn = body["loggedIn"] as? Bool ?? loggedIn
            setUnread(body["unread"] as? Int ?? 0)
        case "ugcaHaptic":
            UIImpactFeedbackGenerator(style: .light).impactOccurred()
        default: break
        }
    }
}

/// Avoids the retain cycle WKUserContentController creates with its handlers.
private final class WeakScriptHandler: NSObject, WKScriptMessageHandler {
    weak var target: WKScriptMessageHandler?
    init(_ t: WKScriptMessageHandler) { target = t }
    func userContentController(_ c: WKUserContentController, didReceive m: WKScriptMessage) {
        target?.userContentController(c, didReceive: m)
    }
}

private extension UITabBarItem {
    func with(tag: Int) -> UITabBarItem { self.tag = tag; return self }
}

extension Bundle {
    var shortVersion: String { infoDictionary?["CFBundleShortVersionString"] as? String ?? "1.0" }
}
