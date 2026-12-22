import SwiftUI

struct WorksView: View {
    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @EnvironmentObject private var favorites: Favorites

    @State private var filter = "all"
    @State private var query = ""
    @State private var path = NavigationPath()
    @State private var appliedLaunchFilter = false

    private let kinds = ["site", "app", "system", "product"]

    var body: some View {
        NavigationStack(path: $path) {
            ScrollViewReader { proxy in
                ScrollView {
                    LazyVStack(alignment: .leading, spacing: 30) {
                        if query.trimmingCharacters(in: .whitespaces).isEmpty {
                            hero.id("top")
                            studio
                            filterBar.id("filters")
                            content(proxy)
                        } else {
                            searchResults
                        }
                    }
                    .padding(.top, 6)
                    .padding(.bottom, 40)
                }
                .background(Theme.ink.ignoresSafeArea())
                .scrollDismissesKeyboard(.immediately)
                .refreshable { await store.refresh() }
                .onAppear { openPending(proxy) }
            }
            .searchable(text: $query, placement: .navigationBarDrawer(displayMode: .automatic), prompt: app.t(.searchPrompt))
            .navigationDestination(for: Work.self) { WorkDetailView(work: $0) }
            .brandToolbar()
        }
    }

    // MARK: hero

    private var hero: some View {
        let lang = app.lang
        let feed = store.feed
        return VStack(alignment: .leading, spacing: 16) {
            Text(feed.hero.title(lang))
                .font(.brand(.display, 31, lang, relativeTo: .largeTitle))
                .foregroundStyle(Theme.paper)
                .lineSpacing(lang == .ar ? 6 : 0)
                .fixedSize(horizontal: false, vertical: true)
            Text(feed.hero.sub(lang))
                .font(.brand(.regular, 16, lang))
                .foregroundStyle(Theme.muted)
                .lineSpacing(4)
                .fixedSize(horizontal: false, vertical: true)
            HStack(spacing: 10) {
                Button { app.tab = .contact } label: {
                    Text(app.t(.startProject))
                }
                .buttonStyle(PrimaryButtonStyle(lang: lang))
                Button { app.tab = .results } label: {
                    Text(app.t(.ourNumbers))
                }
                .buttonStyle(SecondaryButtonStyle(lang: lang))
            }
            .padding(.top, 4)
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 10) {
                    ForEach(Array(feed.stats.prefix(4).enumerated()), id: \.offset) { _, stat in
                        StatChip(stat: stat, lang: lang)
                    }
                }
                .padding(.horizontal, Theme.gutter)
            }
            .padding(.horizontal, -Theme.gutter)
            .padding(.top, 2)
        }
        .padding(.horizontal, Theme.gutter)
    }

    // MARK: studio strip

    @ViewBuilder private var studio: some View {
        let lang = app.lang
        let items = store.feed.works("studio")
        if !items.isEmpty, let section = store.feed.section("studio") {
            VStack(alignment: .leading, spacing: 14) {
                SectionTitle(title: section.title(lang), sub: section.sub(lang), lang: lang)
                    .padding(.horizontal, Theme.gutter)
                ScrollView(.horizontal, showsIndicators: false) {
                    LazyHStack(spacing: 12) {
                        ForEach(items) { work in
                            NavigationLink(value: work) { StudioCard(work: work, lang: lang) }
                                .buttonStyle(.plain)
                        }
                    }
                    .padding(.horizontal, Theme.gutter)
                }
            }
        }
    }

    // MARK: filters

    private var filterBar: some View {
        let lang = app.lang
        let feed = store.feed
        return ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: 8) {
                FilterChip(title: app.t(.all), count: nil, selected: filter == "all", lang: lang) { select("all") }
                ForEach(kinds, id: \.self) { kind in
                    FilterChip(title: feed.section(kind)?.tab(lang) ?? kind, count: feed.works(kind).count,
                               selected: filter == kind, lang: lang) { select(kind) }
                }
                FilterChip(title: app.t(.saved), count: favorites.ids.isEmpty ? nil : favorites.ids.count,
                           selected: filter == "saved", lang: lang, icon: "heart.fill") { select("saved") }
            }
            .padding(.horizontal, Theme.gutter)
        }
    }

    private func select(_ value: String) {
        UISelectionFeedbackGenerator().selectionChanged()
        withAnimation(.easeInOut(duration: 0.2)) { filter = value }
    }

    // MARK: content

    @ViewBuilder private func content(_ proxy: ScrollViewProxy) -> some View {
        let lang = app.lang
        switch filter {
        case "all":
            ForEach(kinds, id: \.self) { kind in
                kindSection(kind, limit: kind == "system" ? 3 : 6, lang: lang) {
                    select(kind)
                    withAnimation { proxy.scrollTo("top", anchor: .top) }
                }
            }
        case "saved":
            savedSection(lang)
        default:
            kindSection(filter, limit: nil, lang: lang, seeAll: nil)
        }
    }

    @ViewBuilder private func kindSection(_ kind: String, limit: Int?, lang: Lang, seeAll: (() -> Void)?) -> some View {
        let feed = store.feed
        let all = feed.works(kind)
        let shown = limit.map { Array(all.prefix($0)) } ?? all
        if let section = feed.section(kind), !all.isEmpty {
            VStack(alignment: .leading, spacing: 16) {
                SectionTitle(title: section.title(lang), sub: section.sub(lang), lang: lang, count: all.count)
                switch kind {
                case "app":
                    LazyVGrid(columns: [GridItem(.flexible(), spacing: 14), GridItem(.flexible(), spacing: 14)], spacing: 22) {
                        ForEach(shown) { work in
                            NavigationLink(value: work) { PhoneCard(work: work, lang: lang) }.buttonStyle(.plain)
                        }
                    }
                case "system":
                    LazyVStack(spacing: 14) {
                        ForEach(shown) { work in
                            NavigationLink(value: work) { WideCard(work: work, lang: lang) }.buttonStyle(.plain)
                        }
                    }
                default:
                    LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                        ForEach(shown) { work in
                            NavigationLink(value: work) { TileCard(work: work, lang: lang) }.buttonStyle(.plain)
                        }
                    }
                }
                if let seeAll, shown.count < all.count {
                    Button(action: seeAll) {
                        HStack(spacing: 6) {
                            Text("\(section.tab(lang)) · \(String(format: app.t(.countWorks), all.count))")
                            Image(systemName: lang == .ar ? "arrow.left" : "arrow.right")
                                .font(.system(size: 13, weight: .semibold))
                        }
                    }
                    .buttonStyle(SecondaryButtonStyle(lang: lang))
                }
            }
            .padding(.horizontal, Theme.gutter)
        }
    }

    @ViewBuilder private func savedSection(_ lang: Lang) -> some View {
        let saved = favorites.ids.compactMap { store.feed.work(id: $0) }
        if saved.isEmpty {
            VStack(spacing: 12) {
                Image(systemName: "heart")
                    .font(.system(size: 34, weight: .light))
                    .foregroundStyle(Theme.grad)
                Text(app.t(.savedEmptyTitle))
                    .font(.brand(.semibold, 18, lang))
                    .foregroundStyle(Theme.paper)
                Text(app.t(.savedEmptyBody))
                    .font(.brand(.regular, 15, lang))
                    .foregroundStyle(Theme.muted)
                    .multilineTextAlignment(.center)
            }
            .frame(maxWidth: .infinity)
            .padding(.vertical, 48)
            .padding(.horizontal, 32)
        } else {
            LazyVStack(spacing: 10) {
                ForEach(saved) { work in
                    NavigationLink(value: work) { WorkRow(work: work, lang: lang) }.buttonStyle(.plain)
                }
            }
            .padding(.horizontal, Theme.gutter)
        }
    }

    // MARK: search

    @ViewBuilder private var searchResults: some View {
        let lang = app.lang
        let q = query.trimmingCharacters(in: .whitespaces)
        let hits = store.feed.works.filter {
            $0.searchText().range(of: q, options: [.caseInsensitive, .diacriticInsensitive]) != nil
        }
        if hits.isEmpty {
            Text(String(format: app.t(.noMatches), q))
                .font(.brand(.regular, 16, lang))
                .foregroundStyle(Theme.muted)
                .frame(maxWidth: .infinity)
                .padding(.vertical, 60)
        } else {
            LazyVStack(spacing: 10) {
                ForEach(hits) { work in
                    NavigationLink(value: work) { WorkRow(work: work, lang: lang) }.buttonStyle(.plain)
                }
            }
            .padding(.horizontal, Theme.gutter)
        }
    }

    /// Launch arguments used for App Store screenshots: -filter <kind>, -detail <work id>.
    private func openPending(_ proxy: ScrollViewProxy) {
        let defaults = UserDefaults.standard
        if let f = defaults.string(forKey: "filter"), !appliedLaunchFilter {
            appliedLaunchFilter = true
            filter = f
            if f != "all" {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.35) { proxy.scrollTo("filters", anchor: .top) }
            }
        }
        guard let id = app.pendingDetail else { return }
        app.pendingDetail = nil
        if let work = store.feed.work(id: id) { path.append(work) }
    }
}

// MARK: - Cards

struct StatChip: View {
    let stat: Stat
    let lang: Lang
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            HStack(alignment: .firstTextBaseline, spacing: 4) {
                if !stat.unit(lang).isEmpty {
                    Text(stat.unit(lang)).font(.brand(.medium, 11, lang)).foregroundStyle(Theme.muted)
                }
                Text(stat.value)
                    .font(.custom("Unbounded-SemiBold", size: 20, relativeTo: .title3))
                    .foregroundStyle(Theme.grad)
            }
            .environment(\.layoutDirection, .leftToRight)
            Text(stat.label(lang))
                .font(.brand(.regular, 12, lang, relativeTo: .caption))
                .foregroundStyle(Theme.muted)
                .lineLimit(2)
                .fixedSize(horizontal: false, vertical: true)
        }
        .frame(width: 150, alignment: .leading)
        .padding(12)
        .card(radius: Theme.rKey)
        .accessibilityElement(children: .combine)
    }
}

struct FilterChip: View {
    let title: String
    let count: Int?
    let selected: Bool
    let lang: Lang
    var icon: String? = nil
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 6) {
                if let icon { Image(systemName: icon).font(.system(size: 11, weight: .semibold)) }
                Text(title).font(.brand(.semibold, 14, lang))
                if let count {
                    Text("\(count)")
                        .font(.custom("Unbounded-SemiBold", size: 10.5))
                        .foregroundStyle(selected ? Color.white.opacity(0.85) : Theme.faint)
                }
            }
            .foregroundStyle(selected ? Color.white : Theme.paper)
            .padding(.horizontal, 14)
            .frame(height: 38)
            .background {
                Capsule().fill(selected ? AnyShapeStyle(Theme.grad) : AnyShapeStyle(Theme.ink3))
            }
            .overlay(Capsule().strokeBorder(selected ? Color.white.opacity(0.18) : Theme.line2, lineWidth: 1))
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(selected ? .isSelected : [])
    }
}

struct StudioCard: View {
    let work: Work
    let lang: Lang
    var body: some View {
        ZStack(alignment: .bottomLeading) {
            RemoteImage(path: work.image)
            LinearGradient(colors: [.clear, .black.opacity(0.85)], startPoint: .center, endPoint: .bottom)
            VStack(alignment: .leading, spacing: 3) {
                Text(work.name(lang))
                    .font(.brand(.semibold, 15, lang))
                    .foregroundStyle(Theme.paper)
                    .lineLimit(2)
                if let kind = work.type {
                    Text(kind(lang))
                        .font(.brand(.regular, 12.5, lang))
                        .foregroundStyle(Theme.paper.opacity(0.75))
                        .lineLimit(1)
                }
            }
            .padding(14)
        }
        .frame(width: 210, height: 280)
        .clipShape(RoundedRectangle(cornerRadius: Theme.rTile, style: .continuous))
        .overlay(RoundedRectangle(cornerRadius: Theme.rTile, style: .continuous).strokeBorder(Color.white.opacity(0.08), lineWidth: 1))
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

struct TileCard: View {
    let work: Work
    let lang: Lang
    @EnvironmentObject private var favorites: Favorites

    var body: some View {
        VStack(alignment: .leading, spacing: 9) {
            HStack(alignment: .top) {
                LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 48)
                Spacer(minLength: 4)
                if favorites.contains(work.id) {
                    Image(systemName: "heart.fill").font(.system(size: 12)).foregroundStyle(Theme.coral)
                }
            }
            Text(work.name(lang))
                .font(.brand(.semibold, 15, lang))
                .foregroundStyle(Theme.paper)
                .lineLimit(2)
                .multilineTextAlignment(.leading)
            if let kind = work.type, !kind(lang).isEmpty {
                Text(kind(lang))
                    .font(.brand(.regular, 12.5, lang))
                    .foregroundStyle(Theme.muted)
                    .lineLimit(1)
            } else if let desc = work.desc {
                Text(desc(lang))
                    .font(.brand(.regular, 12.5, lang))
                    .foregroundStyle(Theme.muted)
                    .lineLimit(2)
                    .multilineTextAlignment(.leading)
            }
            Spacer(minLength: 0)
            if let label = work.linkLabel {
                HStack(spacing: 4) {
                    Text(label).lineLimit(1).truncationMode(.middle)
                    if work.link != nil {
                        Image(systemName: "arrow.up.right").font(.system(size: 9, weight: .bold))
                    }
                }
                .font(.custom("InstrumentSans-Medium", size: 12))
                .foregroundStyle(work.link != nil ? Theme.coral : Theme.faint)
                .environment(\.layoutDirection, .leftToRight)
            }
        }
        .padding(14)
        .frame(maxWidth: .infinity, minHeight: 172, alignment: .topLeading)
        .card(radius: Theme.rTile)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

struct PhoneCard: View {
    let work: Work
    let lang: Lang
    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            RemoteImage(path: work.screenshot, mode: .fill)
                .aspectRatio(0.5, contentMode: .fit)
                .clipShape(RoundedRectangle(cornerRadius: 20, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: 20, style: .continuous).strokeBorder(Color.white.opacity(0.12), lineWidth: 1))
                .shadow(color: .black.opacity(0.4), radius: 10, x: 0, y: 8)
            HStack(spacing: 8) {
                LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 30)
                VStack(alignment: .leading, spacing: 1) {
                    Text(work.name(lang))
                        .font(.brand(.semibold, 14, lang))
                        .foregroundStyle(Theme.paper)
                        .lineLimit(1)
                    if let kind = work.type {
                        Text(kind(lang))
                            .font(.brand(.regular, 11.5, lang))
                            .foregroundStyle(Theme.muted)
                            .lineLimit(1)
                    }
                }
            }
        }
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

struct WideCard: View {
    let work: Work
    let lang: Lang
    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            if let shot = work.screenshot {
                RemoteImage(path: shot, mode: .fill)
                    .aspectRatio(work.aspect ?? 1.6, contentMode: .fit)
                    .clipped()
            }
            VStack(alignment: .leading, spacing: 10) {
                HStack(spacing: 10) {
                    LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 38)
                    VStack(alignment: .leading, spacing: 2) {
                        Text(work.name(lang))
                            .font(.brand(.semibold, 16, lang))
                            .foregroundStyle(Theme.paper)
                        if let kind = work.type {
                            Text(kind(lang))
                                .font(.brand(.regular, 13, lang))
                                .foregroundStyle(Theme.muted)
                        }
                    }
                    Spacer(minLength: 0)
                }
                if let desc = work.desc {
                    Text(desc(lang))
                        .font(.brand(.regular, 14, lang))
                        .foregroundStyle(Theme.muted)
                        .lineLimit(2)
                        .multilineTextAlignment(.leading)
                }
                if let tags = work.tags, !tags.isEmpty {
                    FlowLayout(spacing: 6, lineSpacing: 6) {
                        ForEach(Array(tags.enumerated()), id: \.offset) { _, tag in
                            Pill(text: tag(lang), lang: lang)
                        }
                    }
                }
            }
            .padding(14)
        }
        .clipShape(RoundedRectangle(cornerRadius: Theme.rCard, style: .continuous))
        .card()
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

struct WorkRow: View {
    let work: Work
    let lang: Lang
    @EnvironmentObject private var store: FeedStore

    private var subtitle: String {
        let parts: [String] = [work.type.map { $0(lang) } ?? "", store.feed.section(work.kind).map { $0.tab(lang) } ?? ""]
        return parts.filter { !$0.isEmpty }.joined(separator: " · ")
    }

    var body: some View {
        HStack(spacing: 12) {
            Group {
                if let image = work.screenshot {
                    RemoteImage(path: image)
                        .frame(width: 58, height: 58)
                        .clipShape(RoundedRectangle(cornerRadius: 14, style: .continuous))
                } else {
                    LogoTile(logo: work.logo, mono: work.mono, name: work.name.en, size: 58)
                }
            }
            VStack(alignment: .leading, spacing: 3) {
                Text(work.name(lang))
                    .font(.brand(.semibold, 15, lang))
                    .foregroundStyle(Theme.paper)
                    .lineLimit(1)
                Text(subtitle)
                    .font(.brand(.regular, 13, lang))
                    .foregroundStyle(Theme.muted)
                    .lineLimit(1)
            }
            Spacer(minLength: 0)
            Image(systemName: lang == .ar ? "chevron.left" : "chevron.right")
                .font(.system(size: 13, weight: .semibold))
                .foregroundStyle(Theme.faint)
        }
        .padding(10)
        .card(radius: Theme.rTile)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}
