import CoreGraphics
import Foundation

enum Lang: String {
    case ar, en
}

/// A string in English and Arabic, as published on ctrlsolutions-eg.com.
struct LText: Codable, Hashable {
    var en: String
    var ar: String

    func callAsFunction(_ lang: Lang) -> String {
        switch lang {
        case .ar: return ar.isEmpty ? en : ar
        case .en: return en.isEmpty ? ar : en
        }
    }

    var isEmpty: Bool { en.isEmpty && ar.isEmpty }
}

struct Feed: Codable {
    var version: Int
    var generated: String
    var base: String
    var whatsapp: String
    var hero: Hero
    var sections: [WorkSection]
    var works: [Work]
    var stats: [Stat]
    var statsNote: LText
    var resultsTitle: LText
    var resultsSub: LText
    var cases: [CaseStudy]
    var proof: [Proof]
    var proofNote: LText
    var clients: [Client]
    var clientsTitle: LText
    var clientsSub: LText
    var services: [Service]
    var servicesTitle: LText
    var founder: Founder

    func section(_ kind: String) -> WorkSection? { sections.first { $0.id == kind } }
    func works(_ kind: String) -> [Work] { works.filter { $0.kind == kind } }
    func work(id: String) -> Work? { works.first { $0.id == id } }
}

struct Hero: Codable, Hashable {
    var title: LText
    var sub: LText
}

struct WorkSection: Codable, Hashable, Identifiable {
    var id: String
    var title: LText
    var sub: LText
    var tab: LText
}

struct Work: Codable, Hashable, Identifiable {
    var id: String
    var kind: String          // site | app | system | product | studio
    var name: LText
    var type: LText?
    var desc: LText?
    var logo: String?
    var mono: String?
    var image: String?
    var imageW: Int?
    var imageH: Int?
    var link: String?
    var linkLabel: String?
    var store: String?
    var platforms: [LText]?
    var tags: [LText]?

    var aspect: CGFloat? {
        guard let w = imageW, let h = imageH, w > 0, h > 0 else { return nil }
        return CGFloat(w) / CGFloat(h)
    }

    /// Screenshots of dashboards live in /assets/systems, app phones in /assets/apps, etc.
    /// A "shot" that is really the brand logo is not treated as a screenshot.
    var screenshot: String? {
        guard let image, !image.hasPrefix("/assets/brands/") else { return nil }
        return image
    }

    var linkURL: URL? { link.flatMap(URL.init(string:)) }
    var storeURL: URL? { store.flatMap(URL.init(string:)) }
    var isInstagram: Bool { link?.contains("instagram.com") ?? false }

    func searchText() -> String {
        var parts = [name.en, name.ar, type?.en ?? "", type?.ar ?? "", desc?.en ?? "", desc?.ar ?? "", linkLabel ?? ""]
        parts += (tags ?? []).flatMap { [$0.en, $0.ar] }
        parts += (platforms ?? []).flatMap { [$0.en, $0.ar] }
        return parts.joined(separator: " ")
    }
}

struct Stat: Codable, Hashable {
    var value: String
    var unit: LText
    var label: LText
}

struct CaseRow: Codable, Hashable {
    var label: LText
    var value: String
    var valueAr: String?
    var note: LText
    var up: Bool
}

struct CaseStudy: Codable, Hashable {
    var brand: LText
    var logo: String?
    var title: LText
    var desc: LText
    var rows: [CaseRow]
    var did: [LText]
    var source: LText
}

struct Proof: Codable, Hashable {
    var image: String
    var caption: LText
    var imageW: Int?
    var imageH: Int?

    var aspect: CGFloat? {
        guard let w = imageW, let h = imageH, w > 0, h > 0 else { return nil }
        return CGFloat(w) / CGFloat(h)
    }
}

struct Client: Codable, Hashable {
    var name: LText
    var field: LText
    var logo: String?
}

struct Service: Codable, Hashable, Identifiable {
    var key: String
    var title: LText
    var desc: LText
    var result: LText
    var bullets: [LText]
    var url: String?
    var urlAr: String?
    var need: LText?

    var id: String { key }
}

struct Founder: Codable, Hashable {
    var title: LText
    var name: LText
    var role: LText
    var quote: LText
    var bio: LText
    var photo: String?
    var url: String
    var urlAr: String
}
