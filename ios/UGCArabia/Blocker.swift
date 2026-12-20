import WebKit

/// Blocks third-party ad / analytics pixels inside the app, so the app does no cross-app tracking.
enum Blocker {
    private(set) static var ready = false

    private static let rules = """
    [
      {"trigger":{"url-filter":"^https?://([^/]+\\\\.)?connect\\\\.facebook\\\\.net/"},"action":{"type":"block"}},
      {"trigger":{"url-filter":"^https?://([^/]+\\\\.)?facebook\\\\.com/tr"},"action":{"type":"block"}},
      {"trigger":{"url-filter":"^https?://([^/]+\\\\.)?googletagmanager\\\\.com/"},"action":{"type":"block"}},
      {"trigger":{"url-filter":"^https?://([^/]+\\\\.)?google-analytics\\\\.com/"},"action":{"type":"block"}},
      {"trigger":{"url-filter":"^https?://([^/]+\\\\.)?doubleclick\\\\.net/"},"action":{"type":"block"}},
      {"trigger":{"url-filter":"^https?://analytics\\\\.tiktok\\\\.com/"},"action":{"type":"block"}}
    ]
    """

    static func install(on ucc: WKUserContentController, then done: @escaping () -> Void) {
        WKContentRuleListStore.default().compileContentRuleList(forIdentifier: "ugca-trackers-v1",
                                                               encodedContentRuleList: rules) { list, _ in
            DispatchQueue.main.async {
                if let list { ucc.add(list) }
                ready = true
                done()
            }
        }
    }
}
