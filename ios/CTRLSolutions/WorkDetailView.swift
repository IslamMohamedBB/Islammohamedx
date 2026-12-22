import SwiftUI
import UIKit

struct ZoomItem: Identifiable {
    let path: String
    let caption: String
    var id: String { path }
}

struct WorkDetailView: View {
    let work: Work

    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @EnvironmentObject private var favorites: Favorites
    @Environment(\.openURL) private var openURL
    @State private var zoom: ZoomItem?

    var body: some View {
        let lang = app.lang
        ScrollView {
            VStack(alignment: .leading, spacing: 22) {
                media(lang)
                header(lang)
                if let desc = work.desc, !desc(lang).isEmpty {
                    Text(desc(lang))
                        .font(.brand(.regular, 17, lang))
                        .foregroundStyle(Theme.paper.opacity(0.9))
                        .lineSpacing(5)
                        .fixedSize(horizontal: false, vertical: true)
                }
                chips(lang)
                actions(lang)
                moreLike(lang)
            }
            .padding(.horizontal, Theme.gutter)
            .padding(.top, 8)
            .padding(.bottom, 40)
        }
        .background(Theme.ink.ignoresSafeArea())
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .principal) {
                Text(work.name(lang))
                    .font(.brand(.semibold, 16, lang))
                    .foregroundStyle(Theme.paper)
                    .lineLimit(1)
            }
            ToolbarItem(placement: .navigationBarTrailing) {
                Button { favorites.toggle(work.id) } label: {
                    Image(systemName: favorites.contains(work.id) ? "heart.fill" : "heart")
                        .foregroundStyle(favorites.contains(work.id) ? Theme.coral : Theme.paper)
                }
                .accessibilityLabel(favorites.contains(work.id) ? app.t(.savedState) : app.t(.save))
            }
        }
        .fullScreenCover(item: $zoom) { item in
            ZoomView(path: item.path, caption: item.caption)
                .environmentObject(app)
                .environmentObject(store)
        }
        .onAppear {
            if app.pendingScreen == "gallery", let image = work.screenshot {
                app.pendingScreen = nil
                zoom = ZoomItem(path: image, caption: work.name(lang))
            }
        }
    }

    // MARK: media

    @ViewBuilder private func media(_ lang: Lang) -> some View {
        if let image = work.screenshot {
            let aspect = work.aspect ?? (work.kind == "app" ? 0.5 : 0.75)
            Button {
                zoom = ZoomItem(path: image, caption: work.name(lang))
            } label: {
                RemoteImage(path: image, mode: .fit, placeholder: Theme.ink2)
                    .aspectRatio(aspect, contentMode: .fit)
                    .frame(maxWidth: work.kind == "app" ? CGFloat(270) : CGFloat.infinity)
                    .clipShape(RoundedRectangle(cornerRadius: work.kind == "app" ? 30 : Theme.rCard, style: .continuous))
                    .overlay(RoundedRectangle(cornerRadius: work.kind == "app" ? 30 : Theme.rCard, style: .continuous)
                        .strokeBorder(Color.white.opacity(0.12), lineWidth: 1))
                    .shadow(color: .black.opacity(0.5), radius: 18, x: 0, y: 12)
                    .overlay(alignment: .bottomTrailing) {
                        Image(systemName: "arrow.up.left.and.arrow.down.right")
                            .font(.system(size: 13, weight: .bold))
                            .foregroundStyle(.white)
                            .frame(width: 34, height: 34)
                            .background(.ultraThinMaterial, in: Circle())
                            .padding(12)
                    }
                    .frame(maxWidth: .infinity)
            }
            .buttonStyle(.plain)
            .accessibilityLabel(app.t(.tapToZoom))
        } else {
            ZStack {
                RadialGradient(colors: [Theme.amber.opacity(0.35), .clear], center: .topLeading, startRadius: 4, endRadius: 220)
                RadialGradient(colors: [Theme.violet.opacity(0.45), .clear], center: .bottomTrailing, startRadius: 4, endRadius: 240)
                LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 118)
                    .shadow(color: .black.opacity(0.5), radius: 16, x: 0, y: 10)
            }
            .frame(maxWidth: .infinity)
            .frame(height: 230)
            .background(Theme.ink2)
            .clipShape(RoundedRectangle(cornerRadius: Theme.rCard, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: Theme.rCard, style: .continuous).strokeBorder(Theme.line, lineWidth: 1))
        }
    }

    // MARK: header

    private func header(_ lang: Lang) -> some View {
        HStack(alignment: .center, spacing: 14) {
            if work.screenshot != nil, work.logo != nil || work.mono != nil {
                LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 52)
            }
            VStack(alignment: .leading, spacing: 4) {
                Text(work.name(lang))
                    .font(.brand(.display, 24, lang, relativeTo: .title))
                    .foregroundStyle(Theme.paper)
                    .fixedSize(horizontal: false, vertical: true)
                if let kind = work.type, !kind(lang).isEmpty {
                    Text(kind(lang))
                        .font(.brand(.medium, 15, lang))
                        .foregroundStyle(Theme.coral)
                }
                if let label = work.linkLabel, !work.isInstagram {
                    Text(label)
                        .font(.custom("InstrumentSans-Medium", size: 14))
                        .foregroundStyle(Theme.muted)
                        .environment(\.layoutDirection, .leftToRight)
                }
            }
            Spacer(minLength: 0)
        }
    }

    // MARK: platforms / tags

    @ViewBuilder private func chips(_ lang: Lang) -> some View {
        if let platforms = work.platforms, !platforms.isEmpty {
            VStack(alignment: .leading, spacing: 8) {
                Text(app.t(.availableOn)).font(.brand(.medium, 13, lang)).foregroundStyle(Theme.faint)
                FlowLayout(spacing: 8) {
                    ForEach(Array(platforms.enumerated()), id: \.offset) { _, p in
                        HStack(spacing: 6) {
                            Image(systemName: p.en == "iPhone" ? "apple.logo" : "iphone")
                                .font(.system(size: 12, weight: .semibold))
                            Text(p(lang)).font(.brand(.semibold, 13, lang))
                        }
                        .foregroundStyle(Theme.paper)
                        .padding(.horizontal, 12)
                        .padding(.vertical, 7)
                        .background(Theme.ink3, in: Capsule())
                        .overlay(Capsule().strokeBorder(Theme.line2, lineWidth: 1))
                    }
                }
            }
        }
        if let tags = work.tags, !tags.isEmpty {
            VStack(alignment: .leading, spacing: 8) {
                Text(app.t(.builtWith)).font(.brand(.medium, 13, lang)).foregroundStyle(Theme.faint)
                FlowLayout(spacing: 8) {
                    ForEach(Array(tags.enumerated()), id: \.offset) { _, tag in
                        Pill(text: tag(lang), lang: lang)
                    }
                }
            }
        }
    }

    // MARK: actions

    private func actions(_ lang: Lang) -> some View {
        VStack(spacing: 10) {
            Button {
                let kind = work.type.map { $0(lang) } ?? (store.feed.section(work.kind)?.tab(lang) ?? "")
                let text = String(format: app.t(.similarMessage), work.name(lang), kind) + "\n\n" + app.t(.fromApp)
                UIImpactFeedbackGenerator(style: .medium).impactOccurred()
                openURL(WhatsApp.url(number: store.feed.whatsapp, text: text))
            } label: {
                HStack(spacing: 8) {
                    Image(systemName: "message.fill")
                    Text(app.t(.wantSimilar))
                }
            }
            .buttonStyle(PrimaryButtonStyle(lang: lang))

            if let url = work.linkURL {
                Button { openURL(url) } label: {
                    HStack(spacing: 8) {
                        Image(systemName: work.isInstagram ? "camera" : "safari")
                        Text(work.isInstagram ? app.t(.viewPost) : app.t(.visitSite))
                    }
                }
                .buttonStyle(SecondaryButtonStyle(lang: lang))
            }
            if let url = work.storeURL {
                Button { openURL(url) } label: {
                    HStack(spacing: 8) {
                        Image(systemName: "arrow.down.app")
                        Text(app.t(.openStore))
                    }
                }
                .buttonStyle(SecondaryButtonStyle(lang: lang))
            }
            HStack(spacing: 10) {
                ShareLink(item: shareURL(lang),
                          subject: Text(work.name(lang)),
                          message: Text(String(format: app.t(.shareMessage), work.name(lang)))) {
                    HStack(spacing: 8) {
                        Image(systemName: "square.and.arrow.up")
                        Text(app.t(.share))
                    }
                }
                .buttonStyle(SecondaryButtonStyle(lang: lang))
                Button { favorites.toggle(work.id) } label: {
                    HStack(spacing: 8) {
                        Image(systemName: favorites.contains(work.id) ? "heart.fill" : "heart")
                            .foregroundStyle(favorites.contains(work.id) ? Theme.coral : Theme.paper)
                        Text(favorites.contains(work.id) ? app.t(.savedState) : app.t(.save))
                    }
                }
                .buttonStyle(SecondaryButtonStyle(lang: lang))
            }
        }
    }

    private func shareURL(_ lang: Lang) -> URL {
        if let url = work.linkURL { return url }
        return URL(string: store.feed.base + (lang == .ar ? "/ar/#work" : "/#work")) ?? URL(string: store.feed.base)!
    }

    // MARK: more like this

    @ViewBuilder private func moreLike(_ lang: Lang) -> some View {
        let others = store.feed.works(work.kind).filter { $0.id != work.id }
        if !others.isEmpty {
            VStack(alignment: .leading, spacing: 14) {
                Text(app.t(.moreLike))
                    .font(.brand(.display, 19, lang, relativeTo: .title3))
                    .foregroundStyle(Theme.paper)
                ScrollView(.horizontal, showsIndicators: false) {
                    LazyHStack(alignment: .top, spacing: 12) {
                        ForEach(others.prefix(10)) { other in
                            NavigationLink(value: other) {
                                switch other.kind {
                                case "app": PhoneCard(work: other, lang: lang).frame(width: 150)
                                case "system": WideCard(work: other, lang: lang).frame(width: 280)
                                case "studio": StudioCard(work: other, lang: lang)
                                default: TileCard(work: other, lang: lang).frame(width: 170)
                                }
                            }
                            .buttonStyle(.plain)
                        }
                    }
                    .padding(.horizontal, Theme.gutter)
                }
                .padding(.horizontal, -Theme.gutter)
            }
            .padding(.top, 10)
        }
    }
}

// MARK: - Full-screen zoom

struct ZoomView: View {
    let path: String
    let caption: String

    @Environment(\.dismiss) private var dismiss
    @EnvironmentObject private var store: FeedStore
    @EnvironmentObject private var app: AppState
    @State private var image: UIImage?

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
            if let image {
                ZoomableImage(image: image).ignoresSafeArea()
            } else {
                ProgressView().tint(.white)
            }
            VStack {
                HStack {
                    Spacer()
                    Button { dismiss() } label: {
                        Image(systemName: "xmark")
                            .font(.system(size: 15, weight: .bold))
                            .foregroundStyle(.white)
                            .frame(width: 42, height: 42)
                            .background(.ultraThinMaterial, in: Circle())
                    }
                    .accessibilityLabel(app.t(.close))
                }
                .padding(.horizontal, 18)
                Spacer()
                if !caption.isEmpty {
                    Text(caption)
                        .font(.brand(.medium, 15, app.lang))
                        .foregroundStyle(.white)
                        .multilineTextAlignment(.center)
                        .padding(.horizontal, 16)
                        .padding(.vertical, 10)
                        .background(.ultraThinMaterial, in: Capsule())
                        .padding(.bottom, 24)
                }
            }
        }
        .environment(\.layoutDirection, app.isAr ? .rightToLeft : .leftToRight)
        .preferredColorScheme(.dark)
        .task {
            image = await ImageCache.shared.image(path, base: store.feed.base)
        }
    }
}

struct ZoomableImage: UIViewRepresentable {
    let image: UIImage

    func makeUIView(context: Context) -> ZoomScrollView { ZoomScrollView(image: image) }

    func updateUIView(_ view: ZoomScrollView, context: Context) {
        if view.imageView.image !== image { view.imageView.image = image }
    }
}

final class ZoomScrollView: UIScrollView, UIScrollViewDelegate {
    let imageView = UIImageView()

    init(image: UIImage) {
        super.init(frame: .zero)
        imageView.image = image
        imageView.contentMode = .scaleAspectFit
        addSubview(imageView)
        delegate = self
        minimumZoomScale = 1
        maximumZoomScale = 5
        showsHorizontalScrollIndicator = false
        showsVerticalScrollIndicator = false
        contentInsetAdjustmentBehavior = .never
        backgroundColor = .clear
        let doubleTap = UITapGestureRecognizer(target: self, action: #selector(handleDoubleTap(_:)))
        doubleTap.numberOfTapsRequired = 2
        addGestureRecognizer(doubleTap)
    }

    required init?(coder: NSCoder) { nil }

    override func layoutSubviews() {
        super.layoutSubviews()
        if zoomScale == 1 {
            imageView.frame = bounds
            contentSize = bounds.size
        }
    }

    func viewForZooming(in scrollView: UIScrollView) -> UIView? { imageView }

    @objc private func handleDoubleTap(_ gesture: UITapGestureRecognizer) {
        if zoomScale > 1 {
            setZoomScale(1, animated: true)
            return
        }
        let point = gesture.location(in: imageView)
        let w = bounds.width / 2.5, h = bounds.height / 2.5
        zoom(to: CGRect(x: point.x - w / 2, y: point.y - h / 2, width: w, height: h), animated: true)
    }
}
