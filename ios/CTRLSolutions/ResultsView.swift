import SwiftUI

struct ResultsView: View {
    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @State private var zoom: ZoomItem?

    var body: some View {
        let lang = app.lang
        let feed = store.feed
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 26) {
                    VStack(alignment: .leading, spacing: 10) {
                        Text(feed.resultsTitle(lang))
                            .font(.brand(.display, 30, lang, relativeTo: .largeTitle))
                            .foregroundStyle(Theme.paper)
                        Text(feed.resultsSub(lang))
                            .font(.brand(.regular, 16, lang))
                            .foregroundStyle(Theme.muted)
                            .fixedSize(horizontal: false, vertical: true)
                    }

                    LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                        ForEach(Array(feed.stats.enumerated()), id: \.offset) { _, stat in
                            StatTile(stat: stat, lang: lang)
                        }
                    }
                    Text(feed.statsNote(lang))
                        .font(.brand(.regular, 12.5, lang, relativeTo: .caption))
                        .foregroundStyle(Theme.faint)
                        .fixedSize(horizontal: false, vertical: true)

                    if !feed.cases.isEmpty {
                        SectionTitle(title: app.t(.casesTitle), lang: lang)
                            .padding(.top, 8)
                        ForEach(Array(feed.cases.enumerated()), id: \.offset) { _, item in
                            CaseCard(item: item, lang: lang, whatWeDid: app.t(.whatWeDid))
                        }
                    }

                    if !feed.proof.isEmpty {
                        SectionTitle(title: app.t(.proofTitle), sub: feed.proofNote(lang), lang: lang)
                            .padding(.top, 8)
                        ForEach(Array(feed.proof.enumerated()), id: \.offset) { _, proof in
                            Button {
                                zoom = ZoomItem(path: proof.image, caption: proof.caption(lang))
                            } label: {
                                ProofCard(proof: proof, lang: lang)
                            }
                            .buttonStyle(.plain)
                            .accessibilityHint(app.t(.tapToZoom))
                        }
                    }

                    if !feed.clients.isEmpty {
                        SectionTitle(title: feed.clientsTitle(lang), sub: feed.clientsSub(lang), lang: lang, count: feed.clients.count)
                            .padding(.top, 8)
                        LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: 10), count: 3), spacing: 16) {
                            ForEach(Array(feed.clients.enumerated()), id: \.offset) { _, client in
                                ClientTile(client: client, lang: lang)
                            }
                        }
                    }
                }
                .padding(.horizontal, Theme.gutter)
                .padding(.top, 8)
                .padding(.bottom, 40)
            }
            .background(Theme.ink.ignoresSafeArea())
            .refreshable { await store.refresh() }
            .brandToolbar()
            .fullScreenCover(item: $zoom) { item in
                ZoomView(path: item.path, caption: item.caption)
                    .environmentObject(app)
                    .environmentObject(store)
            }
            .onAppear {
                if app.pendingScreen == "proof", let first = feed.proof.first {
                    app.pendingScreen = nil
                    zoom = ZoomItem(path: first.image, caption: first.caption(lang))
                }
            }
        }
    }
}

struct StatTile: View {
    let stat: Stat
    let lang: Lang
    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack(alignment: .firstTextBaseline, spacing: 5) {
                if !stat.unit(lang).isEmpty {
                    Text(stat.unit(lang))
                        .font(.brand(.medium, 12, lang))
                        .foregroundStyle(Theme.muted)
                }
                Text(stat.value)
                    .font(.custom("Unbounded-SemiBold", size: 25, relativeTo: .title))
                    .foregroundStyle(Theme.grad)
                    .minimumScaleFactor(0.6)
                    .lineLimit(1)
            }
            .environment(\.layoutDirection, .leftToRight)
            .frame(maxWidth: .infinity, alignment: lang == .ar ? .trailing : .leading)
            Text(stat.label(lang))
                .font(.brand(.regular, 13, lang, relativeTo: .footnote))
                .foregroundStyle(Theme.muted)
                .fixedSize(horizontal: false, vertical: true)
            Spacer(minLength: 0)
        }
        .padding(14)
        .frame(maxWidth: .infinity, minHeight: 118, alignment: .topLeading)
        .card(radius: Theme.rTile)
        .accessibilityElement(children: .combine)
    }
}

struct CaseCard: View {
    let item: CaseStudy
    let lang: Lang
    let whatWeDid: String

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            HStack(spacing: 10) {
                if item.logo != nil {
                    LogoTile(logo: item.logo, name: item.brand.en, size: 34)
                }
                Text(item.brand(lang))
                    .font(.brand(.semibold, 14, lang))
                    .foregroundStyle(Theme.muted)
            }
            Text(item.title(lang))
                .font(.brand(.display, 21, lang, relativeTo: .title2))
                .foregroundStyle(Theme.paper)
                .fixedSize(horizontal: false, vertical: true)
            Text(item.desc(lang))
                .font(.brand(.regular, 15, lang))
                .foregroundStyle(Theme.muted)
                .lineSpacing(3)
                .fixedSize(horizontal: false, vertical: true)
            LazyVGrid(columns: [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)], alignment: .leading, spacing: 10) {
                ForEach(Array(item.rows.enumerated()), id: \.offset) { _, row in
                    VStack(alignment: .leading, spacing: 4) {
                        Text(row.label(lang))
                            .font(.brand(.regular, 12, lang, relativeTo: .caption))
                            .foregroundStyle(Theme.faint)
                        Text(lang == .ar ? (row.valueAr ?? row.value) : row.value)
                            .font(.custom("Unbounded-SemiBold", size: 17, relativeTo: .headline))
                            .foregroundStyle(Theme.paper)
                            .minimumScaleFactor(0.6)
                            .lineLimit(1)
                        if !row.note(lang).isEmpty {
                            HStack(spacing: 3) {
                                if row.up { Image(systemName: "arrow.up.right").font(.system(size: 9, weight: .bold)) }
                                Text(row.note(lang)).font(.brand(.medium, 12, lang, relativeTo: .caption))
                            }
                            .foregroundStyle(row.up ? Theme.mint : Theme.muted)
                        }
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(10)
                    .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 12, style: .continuous))
                }
            }
            if !item.did.isEmpty {
                VStack(alignment: .leading, spacing: 8) {
                    Text(whatWeDid)
                        .font(.brand(.semibold, 14, lang))
                        .foregroundStyle(Theme.paper)
                    ForEach(Array(item.did.enumerated()), id: \.offset) { _, line in
                        HStack(alignment: .firstTextBaseline, spacing: 8) {
                            Image(systemName: "checkmark")
                                .font(.system(size: 11, weight: .bold))
                                .foregroundStyle(Theme.coral)
                            Text(line(lang))
                                .font(.brand(.regular, 14, lang))
                                .foregroundStyle(Theme.muted)
                        }
                    }
                }
            }
            Text(item.source(lang))
                .font(.brand(.regular, 12, lang, relativeTo: .caption))
                .foregroundStyle(Theme.faint)
                .fixedSize(horizontal: false, vertical: true)
        }
        .padding(18)
        .frame(maxWidth: .infinity, alignment: .leading)
        .card()
    }
}

struct ProofCard: View {
    let proof: Proof
    let lang: Lang
    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            RemoteImage(path: proof.image, mode: .fit, placeholder: Theme.ink3)
                .aspectRatio(proof.aspect ?? 1.6, contentMode: .fit)
                .clipShape(RoundedRectangle(cornerRadius: 14, style: .continuous))
                .overlay(alignment: .bottomTrailing) {
                    Image(systemName: "arrow.up.left.and.arrow.down.right")
                        .font(.system(size: 12, weight: .bold))
                        .foregroundStyle(.white)
                        .frame(width: 30, height: 30)
                        .background(.ultraThinMaterial, in: Circle())
                        .padding(10)
                }
            Text(proof.caption(lang))
                .font(.brand(.medium, 14, lang))
                .foregroundStyle(Theme.paper.opacity(0.9))
                .fixedSize(horizontal: false, vertical: true)
        }
        .padding(12)
        .card(radius: Theme.rTile)
        .contentShape(Rectangle())
    }
}

struct ClientTile: View {
    let client: Client
    let lang: Lang
    var body: some View {
        VStack(spacing: 7) {
            LogoTile(logo: client.logo, name: client.name.en, size: 58)
            Text(client.name(lang))
                .font(.brand(.semibold, 12, lang, relativeTo: .caption))
                .foregroundStyle(Theme.paper)
                .lineLimit(1)
                .minimumScaleFactor(0.8)
            Text(client.field(lang))
                .font(.brand(.regular, 11, lang, relativeTo: .caption2))
                .foregroundStyle(Theme.faint)
                .lineLimit(1)
        }
        .frame(maxWidth: .infinity)
        .accessibilityElement(children: .combine)
    }
}
