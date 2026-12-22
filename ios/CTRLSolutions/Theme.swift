import SwiftUI
import UIKit

/// Colours and type from ctrlsolutions-eg.com (site.css :root).
enum Theme {
    static let ink = Color(hex: 0x171717)
    static let ink2 = Color(hex: 0x1d1d1d)
    static let ink3 = Color(hex: 0x242424)
    static let line = Color(hex: 0x2c2c2c)
    static let line2 = Color(hex: 0x383838)
    static let paper = Color(hex: 0xf4f2ee)
    static let muted = Color(hex: 0xa8a39d)
    static let faint = Color(hex: 0x77726c)
    static let coral = Color(hex: 0xfa675f)
    static let rose = Color(hex: 0xe54583)
    static let magenta = Color(hex: 0xce3798)
    static let amber = Color(hex: 0xf6a03c)
    static let violet = Color(hex: 0x7a3cf0)
    static let mint = Color(hex: 0x4fd18b)

    static let grad = LinearGradient(colors: [coral, rose, magenta], startPoint: .leading, endPoint: .trailing)
    static let gradDiag = LinearGradient(colors: [coral, rose, magenta], startPoint: .topLeading, endPoint: .bottomTrailing)

    static let rKey: CGFloat = 14
    static let rTile: CGFloat = 18
    static let rCard: CGFloat = 22
    static let gutter: CGFloat = 20
}

extension Color {
    init(hex: UInt32, alpha: Double = 1) {
        self.init(.sRGB,
                  red: Double((hex >> 16) & 0xff) / 255,
                  green: Double((hex >> 8) & 0xff) / 255,
                  blue: Double(hex & 0xff) / 255,
                  opacity: alpha)
    }
}

enum FontRole {
    case display, regular, medium, semibold
}

extension Font {
    /// Unbounded / Alexandria for headings, Instrument Sans / IBM Plex Sans Arabic for text — the site's fonts.
    static func brand(_ w: FontRole, _ size: CGFloat, _ lang: Lang, relativeTo style: Font.TextStyle = .body) -> Font {
        let name: String
        switch (w, lang) {
        case (.display, .en): name = "Unbounded-SemiBold"
        case (.display, .ar): name = "Alexandria-Bold"
        case (.regular, .en): name = "InstrumentSans-Regular"
        case (.regular, .ar): name = "IBMPlexSansArabic-Regular"
        case (.medium, .en): name = "InstrumentSans-Medium"
        case (.medium, .ar): name = "IBMPlexSansArabic-Medium"
        case (.semibold, .en): name = "InstrumentSans-SemiBold"
        case (.semibold, .ar): name = "IBMPlexSansArabic-SemiBold"
        }
        return .custom(name, size: size, relativeTo: style)
    }
}

enum Appearance {
    static func apply() {
        let ink = UIColor(red: 0x17 / 255, green: 0x17 / 255, blue: 0x17 / 255, alpha: 1)
        let paper = UIColor(red: 0xf4 / 255, green: 0xf2 / 255, blue: 0xee / 255, alpha: 1)
        let muted = UIColor(red: 0xa8 / 255, green: 0xa3 / 255, blue: 0x9d / 255, alpha: 1)

        let nav = UINavigationBarAppearance()
        nav.configureWithDefaultBackground()
        nav.backgroundEffect = UIBlurEffect(style: .systemChromeMaterialDark)
        nav.backgroundColor = ink.withAlphaComponent(0.72)
        nav.shadowColor = .clear
        nav.titleTextAttributes = [.foregroundColor: paper]
        nav.largeTitleTextAttributes = [.foregroundColor: paper]
        UINavigationBar.appearance().standardAppearance = nav
        UINavigationBar.appearance().compactAppearance = nav
        let navEdge = UINavigationBarAppearance()
        navEdge.configureWithTransparentBackground()
        navEdge.titleTextAttributes = [.foregroundColor: paper]
        UINavigationBar.appearance().scrollEdgeAppearance = navEdge

        let tab = UITabBarAppearance()
        tab.configureWithDefaultBackground()
        tab.backgroundEffect = UIBlurEffect(style: .systemChromeMaterialDark)
        tab.backgroundColor = ink.withAlphaComponent(0.8)
        tab.shadowColor = UIColor.white.withAlphaComponent(0.06)
        for item in [tab.stackedLayoutAppearance, tab.inlineLayoutAppearance, tab.compactInlineLayoutAppearance] {
            item.normal.iconColor = muted
            item.normal.titleTextAttributes = [.foregroundColor: muted]
        }
        UITabBar.appearance().standardAppearance = tab
        UITabBar.appearance().scrollEdgeAppearance = tab
    }
}

// MARK: - Reusable styles

struct CardBackground: ViewModifier {
    var radius: CGFloat = Theme.rCard
    func body(content: Content) -> some View {
        content
            .background(Theme.ink2, in: RoundedRectangle(cornerRadius: radius, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: radius, style: .continuous).strokeBorder(Theme.line, lineWidth: 1))
    }
}

extension View {
    func card(radius: CGFloat = Theme.rCard) -> some View { modifier(CardBackground(radius: radius)) }
}

/// A keyboard key, like the "Ctrl + A" keys on the site.
struct Keycap: View {
    let label: String
    var hot = false
    var size: CGFloat = 40
    var body: some View {
        Text(label)
            .font(.custom("Unbounded-SemiBold", size: size * 0.36))
            .foregroundStyle(hot ? Color.white : Theme.paper)
            .frame(minWidth: size, minHeight: size)
            .padding(.horizontal, label.count > 1 ? size * 0.22 : 0)
            .background {
                RoundedRectangle(cornerRadius: size * 0.28, style: .continuous)
                    .fill(hot ? AnyShapeStyle(Theme.gradDiag) : AnyShapeStyle(Theme.ink3))
                    .shadow(color: .black.opacity(0.45), radius: 0, x: 0, y: 3)
            }
            .overlay {
                RoundedRectangle(cornerRadius: size * 0.28, style: .continuous)
                    .strokeBorder(Color.white.opacity(hot ? 0.22 : 0.08), lineWidth: 1)
            }
            .environment(\.layoutDirection, .leftToRight)
            .accessibilityHidden(true)
    }
}

/// Small pill label (platform, tag, count).
struct Pill: View {
    let text: String
    var lang: Lang
    var hot = false
    var body: some View {
        Text(text)
            .font(.brand(.medium, 12, lang, relativeTo: .caption))
            .foregroundStyle(hot ? Theme.paper : Theme.muted)
            .padding(.horizontal, 10)
            .padding(.vertical, 5)
            .background(hot ? Theme.coral.opacity(0.18) : Theme.ink3, in: Capsule())
            .overlay(Capsule().strokeBorder(hot ? Theme.coral.opacity(0.45) : Theme.line2, lineWidth: 1))
    }
}

struct PrimaryButtonStyle: ButtonStyle {
    var lang: Lang
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.brand(.semibold, 16, lang, relativeTo: .headline))
            .foregroundStyle(.white)
            .frame(maxWidth: .infinity, minHeight: 52)
            .background(Theme.grad, in: RoundedRectangle(cornerRadius: Theme.rKey, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: Theme.rKey, style: .continuous).strokeBorder(Color.white.opacity(0.18), lineWidth: 1))
            .shadow(color: Theme.magenta.opacity(0.35), radius: 12, x: 0, y: 6)
            .scaleEffect(configuration.isPressed ? 0.98 : 1)
            .opacity(configuration.isPressed ? 0.9 : 1)
            .animation(.easeOut(duration: 0.12), value: configuration.isPressed)
    }
}

struct SecondaryButtonStyle: ButtonStyle {
    var lang: Lang
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.brand(.semibold, 15, lang, relativeTo: .subheadline))
            .foregroundStyle(Theme.paper)
            .frame(maxWidth: .infinity, minHeight: 48)
            .background(Theme.ink3, in: RoundedRectangle(cornerRadius: Theme.rKey, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: Theme.rKey, style: .continuous).strokeBorder(Theme.line2, lineWidth: 1))
            .scaleEffect(configuration.isPressed ? 0.98 : 1)
            .animation(.easeOut(duration: 0.12), value: configuration.isPressed)
    }
}

/// Chips that wrap onto new lines (tags, platforms, filters).
struct FlowLayout: Layout {
    var spacing: CGFloat = 8
    var lineSpacing: CGFloat = 8

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let maxWidth = proposal.width ?? .infinity
        var x: CGFloat = 0, y: CGFloat = 0, rowHeight: CGFloat = 0, widest: CGFloat = 0
        for view in subviews {
            let s = view.sizeThatFits(.unspecified)
            if x > 0 && x + s.width > maxWidth {
                y += rowHeight + lineSpacing
                x = 0
                rowHeight = 0
            }
            x += s.width + spacing
            rowHeight = max(rowHeight, s.height)
            widest = max(widest, x - spacing)
        }
        return CGSize(width: maxWidth.isFinite ? maxWidth : widest, height: y + rowHeight)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var x = bounds.minX, y = bounds.minY, rowHeight: CGFloat = 0
        for view in subviews {
            let s = view.sizeThatFits(.unspecified)
            if x > bounds.minX && x + s.width > bounds.maxX {
                y += rowHeight + lineSpacing
                x = bounds.minX
                rowHeight = 0
            }
            view.place(at: CGPoint(x: x, y: y), proposal: ProposedViewSize(s))
            x += s.width + spacing
            rowHeight = max(rowHeight, s.height)
        }
    }
}

struct SectionTitle: View {
    let title: String
    var sub: String = ""
    var lang: Lang
    var count: Int? = nil
    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            HStack(alignment: .firstTextBaseline, spacing: 10) {
                Text(title)
                    .font(.brand(.display, 22, lang, relativeTo: .title2))
                    .foregroundStyle(Theme.paper)
                    .fixedSize(horizontal: false, vertical: true)
                if let count {
                    Text("\(count)")
                        .font(.custom("Unbounded-SemiBold", size: 13))
                        .foregroundStyle(Theme.faint)
                }
                Spacer(minLength: 0)
            }
            if !sub.isEmpty {
                Text(sub)
                    .font(.brand(.regular, 15, lang, relativeTo: .subheadline))
                    .foregroundStyle(Theme.muted)
                    .fixedSize(horizontal: false, vertical: true)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isHeader)
    }
}

struct LanguageButton: View {
    @EnvironmentObject var app: AppState
    var body: some View {
        Button {
            app.toggleLanguage()
            UISelectionFeedbackGenerator().selectionChanged()
        } label: {
            Text(app.isAr ? "EN" : "ع")
                .font(app.isAr ? Font.custom("Unbounded-SemiBold", size: 12) : Font.custom("Alexandria-Bold", size: 16))
                .foregroundStyle(Theme.paper)
                .frame(width: 38, height: 32)
                .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 10, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: 10, style: .continuous).strokeBorder(Theme.line2, lineWidth: 1))
        }
        .accessibilityLabel(app.t(.language))
    }
}

/// Standard nav bar for each tab: brand in the middle, language switch at the end.
struct BrandToolbar: ViewModifier {
    func body(content: Content) -> some View {
        content
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .principal) { BrandLockup(height: 16) }
                ToolbarItem(placement: .navigationBarTrailing) { LanguageButton() }
            }
    }
}

extension View {
    func brandToolbar() -> some View { modifier(BrandToolbar()) }
}

extension String {
    /// Arabic-Indic / Persian digits and separators to ASCII, so number fields accept any keyboard.
    var asciiDigits: String {
        var out = ""
        for ch in self {
            switch ch {
            case "٠"..."٩": out.append(Character(UnicodeScalar(ch.unicodeScalars.first!.value - 0x0660 + 0x30)!))
            case "۰"..."۹": out.append(Character(UnicodeScalar(ch.unicodeScalars.first!.value - 0x06F0 + 0x30)!))
            case "٫": out.append(".")
            case "٬", ",": continue
            default: out.append(ch)
            }
        }
        return out
    }
}
