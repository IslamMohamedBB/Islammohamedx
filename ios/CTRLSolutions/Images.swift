import SwiftUI
import UIKit

/// Loads site images: bundled copy first (instant, works offline), then memory, then the network
/// (with a disk cache, so anything seen once keeps working offline too).
final class ImageCache {
    static let shared = ImageCache()

    private let memory = NSCache<NSString, UIImage>()
    private let session: URLSession = {
        let config = URLSessionConfiguration.default
        config.requestCachePolicy = .returnCacheDataElseLoad
        config.urlCache = URLCache(memoryCapacity: 24 * 1024 * 1024, diskCapacity: 300 * 1024 * 1024, diskPath: "ctrl-images")
        config.timeoutIntervalForRequest = 30
        return URLSession(configuration: config)
    }()
    private let seedRoot = Bundle.main.resourceURL?.appendingPathComponent("Seed")

    init() {
        memory.totalCostLimit = 80 * 1024 * 1024
    }

    func cached(_ path: String) -> UIImage? {
        memory.object(forKey: path as NSString)
    }

    func image(_ path: String, base: String) async -> UIImage? {
        let key = path as NSString
        if let hit = memory.object(forKey: key) { return hit }
        var image: UIImage?
        if !path.hasPrefix("http"), let root = seedRoot {
            let file = root.appendingPathComponent(String(path.drop(while: { $0 == "/" })))
            if let data = try? Data(contentsOf: file) { image = UIImage(data: data) }
        }
        if image == nil, let url = URL(string: path.hasPrefix("http") ? path : base + path),
           let (data, _) = try? await session.data(from: url) {
            image = UIImage(data: data)
        }
        guard let image else { return nil }
        let ready = image.preparingForDisplay() ?? image
        memory.setObject(ready, forKey: key, cost: Int(ready.size.width * ready.size.height * ready.scale * ready.scale * 4))
        return ready
    }
}

struct RemoteImage: View {
    let path: String?
    var mode: ContentMode = .fill
    var placeholder: Color = Theme.ink3

    @EnvironmentObject private var store: FeedStore
    @State private var image: UIImage?
    @State private var imagePath: String?

    var body: some View {
        ZStack {
            placeholder
            if let shown = current {
                Image(uiImage: shown)
                    .resizable()
                    .aspectRatio(contentMode: mode)
                    .transition(.opacity)
            }
        }
        .task(id: path) {
            guard let path, current == nil else { return }
            let loaded = await ImageCache.shared.image(path, base: store.feed.base)
            withAnimation(.easeOut(duration: 0.2)) {
                image = loaded
                imagePath = path
            }
        }
    }

    private var current: UIImage? {
        guard let path else { return nil }
        if imagePath == path, let image { return image }
        return ImageCache.shared.cached(path)
    }
}

/// A brand logo on a soft tile, or the brand's initials when the site shows text instead of a logo.
struct LogoTile: View {
    let logo: String?
    var mono: String? = nil
    var name: String = ""
    var size: CGFloat = 56

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: size * 0.26, style: .continuous).fill(Theme.ink3)
            if let logo {
                RemoteImage(path: logo, mode: .fit, placeholder: .clear)
                    .clipShape(RoundedRectangle(cornerRadius: size * 0.26, style: .continuous))
            } else if mono == "CTRL" {
                CTRLMark()
                    .fill(Theme.paper, style: FillStyle(eoFill: true))
                    .padding(size * 0.18)
            } else {
                Text(initials)
                    .font(.custom("Unbounded-SemiBold", size: size * (initials.count > 2 ? 0.2 : 0.3)))
                    .foregroundStyle(Theme.grad)
                    .minimumScaleFactor(0.5)
                    .lineLimit(1)
                    .padding(6)
            }
        }
        .frame(width: size, height: size)
        .overlay(RoundedRectangle(cornerRadius: size * 0.26, style: .continuous).strokeBorder(Color.white.opacity(0.08), lineWidth: 1))
        .environment(\.layoutDirection, .leftToRight)
        .accessibilityHidden(true)
    }

    private var initials: String {
        if let mono, !mono.isEmpty { return mono.count <= 4 ? mono : String(mono.split(separator: " ").compactMap(\.first).prefix(2)) }
        return String(name.split(separator: " ").compactMap(\.first).prefix(2)).uppercased()
    }
}
