import SwiftUI
import UIKit

struct ContactView: View {
    enum Field: Hashable { case name, brand, message }

    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @Environment(\.openURL) private var openURL

    @AppStorage("brief.name") private var name = ""
    @AppStorage("brief.brand") private var brand = ""
    @State private var needs: [String] = []
    @State private var message = ""
    @State private var error = ""
    @State private var openService: String?
    @FocusState private var focus: Field?

    var body: some View {
        let lang = app.lang
        let feed = store.feed
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 34) {
                    brief(lang, feed)
                    services(lang, feed)
                    founder(lang, feed)
                    links(lang, feed)
                }
                .padding(.horizontal, Theme.gutter)
                .padding(.top, 8)
                .padding(.bottom, 40)
            }
            .scrollDismissesKeyboard(.interactively)
            .background(Theme.ink.ignoresSafeArea())
            .brandToolbar()
            .toolbar {
                ToolbarItemGroup(placement: .keyboard) {
                    Spacer()
                    Button(app.t(.done)) { focus = nil }
                }
            }
            .onAppear {
                if app.pendingScreen == "brief", needs.isEmpty {
                    app.pendingScreen = nil
                    needs = Array(feed.services.prefix(2).compactMap { $0.need.map { $0(lang) } })
                }
            }
        }
    }

    // MARK: brief → WhatsApp

    private func brief(_ lang: Lang, _ feed: Feed) -> some View {
        VStack(alignment: .leading, spacing: 16) {
            Text(app.t(.contactTitle))
                .font(.brand(.display, 26, lang, relativeTo: .largeTitle))
                .foregroundStyle(Theme.paper)
                .fixedSize(horizontal: false, vertical: true)
            Text(app.t(.contactLede))
                .font(.brand(.regular, 16, lang))
                .foregroundStyle(Theme.muted)
                .fixedSize(horizontal: false, vertical: true)

            VStack(alignment: .leading, spacing: 14) {
                field(app.t(.yourName), text: $name, field: .name, lang: lang)
                    .textContentType(.name)
                    .submitLabel(.next)
                    .onSubmit { focus = .brand }
                field(app.t(.brandName), text: $brand, field: .brand, lang: lang)
                    .textContentType(.organizationName)
                    .submitLabel(.next)
                    .onSubmit { focus = .message }

                VStack(alignment: .leading, spacing: 10) {
                    Text(app.t(.whatNeed))
                        .font(.brand(.medium, 14, lang))
                        .foregroundStyle(Theme.muted)
                    FlowLayout(spacing: 8, lineSpacing: 8) {
                        ForEach(feed.services) { service in
                            let label = service.need.map { $0(lang) } ?? service.title(lang)
                            let on = needs.contains(label)
                            Button {
                                UISelectionFeedbackGenerator().selectionChanged()
                                if let i = needs.firstIndex(of: label) { needs.remove(at: i) } else { needs.append(label) }
                            } label: {
                                HStack(spacing: 8) {
                                    Keycap(label: service.key, hot: on, size: 28)
                                    Text(label)
                                        .font(.brand(.semibold, 14, lang))
                                        .foregroundStyle(on ? Color.white : Theme.paper)
                                }
                                .padding(.leading, 6)
                                .padding(.trailing, 12)
                                .padding(.vertical, 6)
                                .background(on ? Theme.coral.opacity(0.16) : Theme.ink3, in: Capsule())
                                .overlay(Capsule().strokeBorder(on ? Theme.coral.opacity(0.6) : Theme.line2, lineWidth: 1))
                            }
                            .buttonStyle(.plain)
                            .accessibilityAddTraits(on ? .isSelected : [])
                        }
                    }
                }

                VStack(alignment: .leading, spacing: 8) {
                    Text(app.t(.anythingElse))
                        .font(.brand(.medium, 14, lang))
                        .foregroundStyle(Theme.muted)
                    TextField(app.t(.placeholderMsg), text: $message, axis: .vertical)
                        .lineLimit(3...6)
                        .font(.brand(.regular, 16, lang))
                        .foregroundStyle(Theme.paper)
                        .focused($focus, equals: .message)
                        .padding(14)
                        .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 14, style: .continuous))
                        .overlay(RoundedRectangle(cornerRadius: 14, style: .continuous)
                            .strokeBorder(focus == .message ? Theme.coral : Theme.line2, lineWidth: 1))
                }

                if !error.isEmpty {
                    Text(error)
                        .font(.brand(.medium, 14, lang))
                        .foregroundStyle(Theme.coral)
                }

                Button(action: send) {
                    HStack(spacing: 8) {
                        Image(systemName: "paperplane.fill")
                        Text(app.t(.sendWA))
                    }
                }
                .buttonStyle(PrimaryButtonStyle(lang: lang))

                Text(app.t(.sendHint))
                    .font(.brand(.regular, 13, lang, relativeTo: .footnote))
                    .foregroundStyle(Theme.faint)
                    .frame(maxWidth: .infinity)
            }
            .padding(18)
            .card()
        }
    }

    private func field(_ title: String, text: Binding<String>, field: Field, lang: Lang) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            Text(title)
                .font(.brand(.medium, 14, lang))
                .foregroundStyle(Theme.muted)
            TextField("", text: text)
                .font(.brand(.regular, 16, lang))
                .foregroundStyle(Theme.paper)
                .focused($focus, equals: field)
                .padding(.horizontal, 14)
                .frame(height: 48)
                .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 14, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: 14, style: .continuous)
                    .strokeBorder(focus == field ? Theme.coral : Theme.line2, lineWidth: 1))
        }
    }

    private func send() {
        let n = name.trimmingCharacters(in: .whitespacesAndNewlines)
        let b = brand.trimmingCharacters(in: .whitespacesAndNewlines)
        let m = message.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !n.isEmpty, !b.isEmpty else {
            withAnimation { error = app.t(.errNameBrand) }
            focus = n.isEmpty ? .name : .brand
            UINotificationFeedbackGenerator().notificationOccurred(.warning)
            return
        }
        error = ""
        var lines = [app.t(.briefHello), String(format: app.t(.briefIntro), n, b)]
        if !needs.isEmpty { lines.append(String(format: app.t(.briefNeeds), needs.joined(separator: app.t(.needsSeparator)))) }
        if !m.isEmpty { lines.append("\n" + m) }
        lines.append("\n" + app.t(.fromApp))
        UIImpactFeedbackGenerator(style: .medium).impactOccurred()
        openURL(WhatsApp.url(number: store.feed.whatsapp, text: lines.joined(separator: "\n")))
    }

    // MARK: services (Ctrl + A … Ctrl + T)

    private func services(_ lang: Lang, _ feed: Feed) -> some View {
        VStack(alignment: .leading, spacing: 14) {
            SectionTitle(title: feed.servicesTitle(lang), sub: app.t(.servicesSub), lang: lang)
            ForEach(feed.services) { service in
                let open = openService == service.key
                VStack(alignment: .leading, spacing: 0) {
                    Button {
                        withAnimation(.easeInOut(duration: 0.22)) { openService = open ? nil : service.key }
                    } label: {
                        HStack(spacing: 12) {
                            HStack(spacing: 5) {
                                Keycap(label: "Ctrl", size: 34)
                                Text("+").font(.custom("Unbounded-SemiBold", size: 12)).foregroundStyle(Theme.faint)
                                Keycap(label: service.key, hot: true, size: 34)
                            }
                            .environment(\.layoutDirection, .leftToRight)
                            Text(service.title(lang))
                                .font(.brand(.semibold, 15.5, lang))
                                .foregroundStyle(Theme.paper)
                                .multilineTextAlignment(.leading)
                                .fixedSize(horizontal: false, vertical: true)
                            Spacer(minLength: 4)
                            Image(systemName: "chevron.down")
                                .font(.system(size: 13, weight: .semibold))
                                .foregroundStyle(Theme.muted)
                                .rotationEffect(.degrees(open ? 180 : 0))
                        }
                        .padding(14)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)

                    if open {
                        VStack(alignment: .leading, spacing: 12) {
                            Text(service.desc(lang))
                                .font(.brand(.regular, 15, lang))
                                .foregroundStyle(Theme.muted)
                                .fixedSize(horizontal: false, vertical: true)
                            ForEach(Array(service.bullets.enumerated()), id: \.offset) { _, bullet in
                                HStack(alignment: .firstTextBaseline, spacing: 8) {
                                    Image(systemName: "checkmark")
                                        .font(.system(size: 11, weight: .bold))
                                        .foregroundStyle(Theme.coral)
                                    Text(bullet(lang))
                                        .font(.brand(.regular, 15, lang))
                                        .foregroundStyle(Theme.paper)
                                }
                            }
                            if !service.result(lang).isEmpty {
                                Text(service.result(lang))
                                    .font(.brand(.medium, 14, lang))
                                    .foregroundStyle(Theme.paper)
                                    .padding(12)
                                    .frame(maxWidth: .infinity, alignment: .leading)
                                    .background(Theme.coral.opacity(0.12), in: RoundedRectangle(cornerRadius: 12, style: .continuous))
                            }
                            if let link = (lang == .ar ? service.urlAr : service.url) ?? service.url, let url = URL(string: link) {
                                Button { openURL(url) } label: {
                                    HStack(spacing: 6) {
                                        Text(app.t(.servicePage))
                                        Image(systemName: "arrow.up.right").font(.system(size: 11, weight: .bold))
                                    }
                                    .font(.brand(.semibold, 14, lang))
                                    .foregroundStyle(Theme.coral)
                                }
                            }
                        }
                        .padding(.horizontal, 14)
                        .padding(.bottom, 16)
                        .transition(.opacity.combined(with: .move(edge: .top)))
                    }
                }
                .card(radius: Theme.rTile)
            }
        }
    }

    // MARK: founder

    private func founder(_ lang: Lang, _ feed: Feed) -> some View {
        let f = feed.founder
        return VStack(alignment: .leading, spacing: 16) {
            Text(f.title(lang))
                .font(.brand(.display, 22, lang, relativeTo: .title2))
                .foregroundStyle(Theme.paper)
            HStack(alignment: .top, spacing: 14) {
                RemoteImage(path: f.photo)
                    .frame(width: 112, height: 140)
                    .clipShape(RoundedRectangle(cornerRadius: Theme.rTile, style: .continuous))
                    .overlay(RoundedRectangle(cornerRadius: Theme.rTile, style: .continuous).strokeBorder(Color.white.opacity(0.1), lineWidth: 1))
                    .accessibilityLabel(f.name(lang))
                VStack(alignment: .leading, spacing: 6) {
                    Text(f.name(lang))
                        .font(.brand(.semibold, 17, lang))
                        .foregroundStyle(Theme.paper)
                        .fixedSize(horizontal: false, vertical: true)
                    Text(f.role(lang))
                        .font(.brand(.regular, 13.5, lang))
                        .foregroundStyle(Theme.muted)
                        .fixedSize(horizontal: false, vertical: true)
                    Text(f.quote(lang))
                        .font(.brand(.display, 15, lang, relativeTo: .headline))
                        .foregroundStyle(Theme.grad)
                        .fixedSize(horizontal: false, vertical: true)
                        .padding(.top, 4)
                }
            }
            Text(f.bio(lang))
                .font(.brand(.regular, 15.5, lang))
                .foregroundStyle(Theme.muted)
                .lineSpacing(4)
                .fixedSize(horizontal: false, vertical: true)
            Button {
                if let url = URL(string: lang == .ar ? f.urlAr : f.url) { openURL(url) }
            } label: {
                HStack(spacing: 8) {
                    Text(app.t(.founderRead))
                    Image(systemName: "arrow.up.right").font(.system(size: 12, weight: .bold))
                }
            }
            .buttonStyle(SecondaryButtonStyle(lang: lang))
        }
        .padding(18)
        .card()
    }

    // MARK: links

    private func links(_ lang: Lang, _ feed: Feed) -> some View {
        VStack(spacing: 14) {
            VStack(spacing: 0) {
                linkRow(icon: "message.fill", title: app.t(.whatsapp), detail: "wa.me/\(feed.whatsapp)", lang: lang) {
                    openURL(WhatsApp.url(number: feed.whatsapp, text: app.t(.helloMessage)))
                }
                Divider().overlay(Theme.line)
                linkRow(icon: "globe", title: app.t(.website), detail: nil, lang: lang) {
                    if let url = URL(string: feed.base + (lang == .ar ? "/ar/" : "/")) { openURL(url) }
                }
                Divider().overlay(Theme.line)
                linkRow(icon: "hand.raised.fill", title: app.t(.privacy), detail: nil, lang: lang) {
                    if let url = URL(string: feed.base + "/app/privacy/") { openURL(url) }
                }
            }
            .card(radius: Theme.rTile)
            VStack(spacing: 4) {
                Text("\(app.t(.version)) \(Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "1.0")")
                Text("\(app.t(.updated)): \(String(feed.generated.prefix(10)))")
            }
            .font(.brand(.regular, 12, lang, relativeTo: .caption))
            .foregroundStyle(Theme.faint)
            .frame(maxWidth: .infinity)
        }
    }

    private func linkRow(icon: String, title: String, detail: String?, lang: Lang, action: @escaping () -> Void) -> some View {
        Button(action: action) {
            HStack(spacing: 12) {
                Image(systemName: icon)
                    .font(.system(size: 15, weight: .semibold))
                    .foregroundStyle(Theme.coral)
                    .frame(width: 26)
                Text(title)
                    .font(.brand(.semibold, 15, lang))
                    .foregroundStyle(Theme.paper)
                Spacer()
                if let detail {
                    Text(detail)
                        .font(.custom("InstrumentSans-Regular", size: 13))
                        .foregroundStyle(Theme.faint)
                }
                Image(systemName: "arrow.up.right")
                    .font(.system(size: 12, weight: .semibold))
                    .foregroundStyle(Theme.faint)
            }
            .padding(.horizontal, 16)
            .frame(height: 54)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
    }
}
