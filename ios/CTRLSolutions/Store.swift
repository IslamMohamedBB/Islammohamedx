import Foundation
import SwiftUI
import UIKit

enum Tab: String {
    case work, results, calc, contact
}

/// App-wide UI state: language (Arabic / English, switchable in the app) and the selected tab.
final class AppState: ObservableObject {
    @Published var lang: Lang {
        didSet { UserDefaults.standard.set(lang.rawValue, forKey: "lang") }
    }
    @Published var tab: Tab
    /// A work to open on launch (`-detail <id>`), used for App Store screenshots.
    var pendingDetail: String?
    /// A screen to open on launch inside a tab (`-screen gallery|brief`), used for App Store screenshots.
    var pendingScreen: String?

    init() {
        let d = UserDefaults.standard
        if let s = d.string(forKey: "lang"), let l = Lang(rawValue: s) {
            lang = l
        } else {
            lang = (Locale.preferredLanguages.first ?? "en").hasPrefix("ar") ? .ar : .en
        }
        tab = Tab(rawValue: d.string(forKey: "tab") ?? "") ?? .work
        pendingDetail = d.string(forKey: "detail")
        pendingScreen = d.string(forKey: "screen")
    }

    var isAr: Bool { lang == .ar }

    func t(_ key: K) -> String { Strings.get(key, lang) }

    func toggleLanguage() {
        withAnimation(.easeInOut(duration: 0.2)) { lang = isAr ? .en : .ar }
    }
}

/// The works feed: bundled copy first (works offline from the first launch), then the cached copy,
/// then a fresh copy from ctrlsolutions-eg.com/app/works.json whenever the app opens or you pull to refresh.
@MainActor
final class FeedStore: ObservableObject {
    @Published private(set) var feed: Feed
    @Published private(set) var refreshing = false
    @Published private(set) var lastRefreshFailed = false

    static let remoteURL = URL(string: "https://ctrlsolutions-eg.com/app/works.json")!
    static let supportedVersion = 1

    init() {
        let seed = FeedStore.loadSeed()
        if let cached = FeedStore.loadCached(), cached.generated >= seed.generated {
            feed = cached
        } else {
            feed = seed
        }
    }

    private static var cacheURL: URL {
        let dir = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
        return dir.appendingPathComponent("works.json")
    }

    static func loadSeed() -> Feed {
        guard let url = Bundle.main.url(forResource: "works", withExtension: "json", subdirectory: "Seed"),
              let data = try? Data(contentsOf: url),
              let feed = try? JSONDecoder().decode(Feed.self, from: data) else {
            fatalError("Bundled works.json is missing or invalid")
        }
        return feed
    }

    private static func loadCached() -> Feed? {
        guard let data = try? Data(contentsOf: cacheURL),
              let feed = try? JSONDecoder().decode(Feed.self, from: data),
              feed.version == supportedVersion, !feed.works.isEmpty else { return nil }
        return feed
    }

    func refresh() async {
        guard !refreshing else { return }
        refreshing = true
        defer { refreshing = false }
        var request = URLRequest(url: Self.remoteURL, cachePolicy: .reloadIgnoringLocalCacheData, timeoutInterval: 20)
        request.setValue("application/json", forHTTPHeaderField: "Accept")
        do {
            let (data, response) = try await URLSession.shared.data(for: request)
            guard (response as? HTTPURLResponse)?.statusCode == 200 else { lastRefreshFailed = true; return }
            let fresh = try JSONDecoder().decode(Feed.self, from: data)
            guard fresh.version == Self.supportedVersion, !fresh.works.isEmpty else { return }
            lastRefreshFailed = false
            if fresh.generated != feed.generated {
                withAnimation(.easeInOut(duration: 0.25)) { feed = fresh }
            }
            try? FileManager.default.createDirectory(at: Self.cacheURL.deletingLastPathComponent(), withIntermediateDirectories: true)
            try? data.write(to: Self.cacheURL, options: .atomic)
        } catch {
            lastRefreshFailed = true
        }
    }

    func url(_ path: String?) -> URL? {
        guard let path, !path.isEmpty else { return nil }
        if path.hasPrefix("http") { return URL(string: path) }
        return URL(string: feed.base + path)
    }
}

/// Works the visitor saved with the heart button (kept on the device only).
final class Favorites: ObservableObject {
    @Published private(set) var ids: [String]

    init() {
        ids = UserDefaults.standard.stringArray(forKey: "favorites") ?? []
    }

    func contains(_ id: String) -> Bool { ids.contains(id) }

    func toggle(_ id: String) {
        if let i = ids.firstIndex(of: id) {
            ids.remove(at: i)
        } else {
            ids.insert(id, at: 0)
        }
        UserDefaults.standard.set(ids, forKey: "favorites")
        UIImpactFeedbackGenerator(style: .light).impactOccurred()
    }
}

enum WhatsApp {
    private static let allowed: CharacterSet = {
        var set = CharacterSet()
        set.insert(charactersIn: "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")
        return set
    }()

    static func url(number: String, text: String) -> URL {
        let q = text.addingPercentEncoding(withAllowedCharacters: allowed) ?? ""
        return URL(string: "https://wa.me/\(number)?text=\(q)") ?? URL(string: "https://wa.me/\(number)")!
    }
}
