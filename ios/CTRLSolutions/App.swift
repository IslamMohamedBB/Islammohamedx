import SwiftUI

@main
struct CTRLSolutionsApp: App {
    @StateObject private var app = AppState()
    @StateObject private var store = FeedStore()
    @StateObject private var favorites = Favorites()

    init() {
        Appearance.apply()
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                .environmentObject(app)
                .environmentObject(store)
                .environmentObject(favorites)
        }
    }
}

struct RootView: View {
    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @Environment(\.scenePhase) private var scenePhase

    var body: some View {
        TabView(selection: $app.tab) {
            WorksView()
                .tabItem { Label(app.t(.tabWork), systemImage: "square.grid.2x2.fill") }
                .tag(Tab.work)
            ResultsView()
                .tabItem { Label(app.t(.tabResults), systemImage: "chart.bar.fill") }
                .tag(Tab.results)
            CalculatorView()
                .tabItem { Label(app.t(.tabCalc), systemImage: "plus.forwardslash.minus") }
                .tag(Tab.calc)
            ContactView()
                .tabItem { Label(app.t(.tabContact), systemImage: "message.fill") }
                .tag(Tab.contact)
        }
        .tint(Theme.coral)
        .environment(\.layoutDirection, app.isAr ? .rightToLeft : .leftToRight)
        .environment(\.locale, Locale(identifier: app.isAr ? "ar" : "en"))
        .preferredColorScheme(.dark)
        .task { await store.refresh() }
        .onChange(of: scenePhase) { phase in
            if phase == .active { Task { await store.refresh() } }
        }
    }
}
