import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    var window: UIWindow?

    func application(_ application: UIApplication,
                     didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        let window = UIWindow(frame: UIScreen.main.bounds)
        window.overrideUserInterfaceStyle = .light
        window.tintColor = Brand.ink
        window.rootViewController = MainViewController()
        window.makeKeyAndVisible()
        self.window = window
        return true
    }

    // Links like https://ugc-arabia.com/jobs/123 opened from elsewhere (universal links / custom scheme)
    func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey: Any] = [:]) -> Bool {
        guard let main = window?.rootViewController as? MainViewController else { return false }
        if url.scheme == "ugcarabia" {
            var c = URLComponents()
            c.scheme = "https"
            c.host = AppConfig.host
            c.path = url.host.map { "/" + $0 + url.path } ?? url.path
            c.query = url.query
            if let u = c.url { main.open(u) }
            return true
        }
        main.open(url)
        return true
    }

    func application(_ application: UIApplication, continue userActivity: NSUserActivity,
                     restorationHandler: @escaping ([UIUserActivityRestoring]?) -> Void) -> Bool {
        guard userActivity.activityType == NSUserActivityTypeBrowsingWeb,
              let url = userActivity.webpageURL,
              let main = window?.rootViewController as? MainViewController else { return false }
        main.open(url)
        return true
    }
}

enum AppConfig {
    static let host = "ugc-arabia.com"
    static let base = URL(string: "https://ugc-arabia.com")!
    static func url(_ path: String) -> URL { URL(string: path, relativeTo: base)!.absoluteURL }
    static func isInternal(_ url: URL) -> Bool {
        guard let h = url.host?.lowercased() else { return false }
        return h == host || h == "www." + host
    }
}

enum Brand {
    static let ink = UIColor(red: 0.067, green: 0.067, blue: 0.067, alpha: 1)
    static let gold = UIColor(red: 0.776, green: 0.596, blue: 0.341, alpha: 1)
    static let paper = UIColor(red: 0.98, green: 0.965, blue: 0.937, alpha: 1)
}
