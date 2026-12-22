import SwiftUI

/// Profit per 100 cash-on-delivery orders: ad spend is paid on every order placed, shipping on every
/// confirmed (shipped) order, product and other costs only on delivered orders.
struct CODMath {
    let price: Double
    let cost: Double
    let ship: Double
    let cpa: Double
    let confirmRate: Double
    let deliveryRate: Double
    let other: Double

    let orders: Double = 100

    var adSpend: Double { orders * cpa }
    var confirmed: Double { orders * min(max(confirmRate, 0), 100) / 100 }
    var delivered: Double { confirmed * min(max(deliveryRate, 0), 100) / 100 }
    var returned: Double { confirmed - delivered }
    var revenue: Double { delivered * price }
    var gross: Double { revenue - delivered * cost - confirmed * ship - delivered * other }
    var profit: Double { gross - adSpend }
    var profitPerDelivered: Double? { delivered > 0 ? profit / delivered : nil }
    var adPerDelivered: Double? { delivered > 0 ? adSpend / delivered : nil }
    var breakEvenCPA: Double { gross / orders }
    var roas: Double? { adSpend > 0 ? revenue / adSpend : nil }
    var breakEvenROAS: Double? { gross > 0 ? revenue / gross : nil }
}

enum Num {
    private static let formatter: NumberFormatter = {
        let f = NumberFormatter()
        f.locale = Locale(identifier: "en_US_POSIX")
        f.numberStyle = .decimal
        f.usesGroupingSeparator = true
        f.groupingSeparator = ","
        f.groupingSize = 3
        return f
    }()

    static func format(_ value: Double, decimals: Int = 0) -> String {
        formatter.minimumFractionDigits = 0
        formatter.maximumFractionDigits = decimals
        return formatter.string(from: NSNumber(value: value)) ?? String(value)
    }

    static func parse(_ text: String) -> Double {
        Double(text.asciiDigits.trimmingCharacters(in: .whitespaces)) ?? 0
    }
}

struct CalculatorView: View {
    enum Field: Hashable { case price, cost, ship, cpa, confirm, deliver, other }

    @EnvironmentObject private var app: AppState
    @EnvironmentObject private var store: FeedStore
    @Environment(\.openURL) private var openURL

    @AppStorage("calc.price") private var price = "500"
    @AppStorage("calc.cost") private var cost = "200"
    @AppStorage("calc.ship") private var ship = "50"
    @AppStorage("calc.cpa") private var cpa = "50"
    @AppStorage("calc.confirm") private var confirm = "80"
    @AppStorage("calc.deliver") private var deliver = "85"
    @AppStorage("calc.other") private var other = "0"
    @FocusState private var focused: Field?

    private var math: CODMath {
        CODMath(price: Num.parse(price), cost: Num.parse(cost), ship: Num.parse(ship), cpa: Num.parse(cpa),
                confirmRate: Num.parse(confirm), deliveryRate: Num.parse(deliver), other: Num.parse(other))
    }

    var body: some View {
        let lang = app.lang
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 22) {
                    VStack(alignment: .leading, spacing: 10) {
                        Text(app.t(.calcTitle))
                            .font(.brand(.display, 28, lang, relativeTo: .largeTitle))
                            .foregroundStyle(Theme.paper)
                        Text(app.t(.calcSub))
                            .font(.brand(.regular, 16, lang))
                            .foregroundStyle(Theme.muted)
                            .fixedSize(horizontal: false, vertical: true)
                    }
                    results(lang)
                    inputs(lang)
                    Text(app.t(.estimates))
                        .font(.brand(.regular, 12.5, lang, relativeTo: .caption))
                        .foregroundStyle(Theme.faint)
                    Button {
                        let text = String(format: app.t(.calcCTAMessage), Num.format(math.price), Num.format(math.cpa), Num.format(math.deliveryRate))
                            + "\n\n" + app.t(.fromApp)
                        openURL(WhatsApp.url(number: store.feed.whatsapp, text: text))
                    } label: {
                        HStack(spacing: 8) {
                            Image(systemName: "message.fill")
                            Text(app.t(.calcCTA))
                        }
                    }
                    .buttonStyle(PrimaryButtonStyle(lang: lang))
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
                    Button(app.t(.done)) { focused = nil }
                        .font(.brand(.semibold, 16, lang))
                }
            }
        }
    }

    // MARK: inputs

    private func inputs(_ lang: Lang) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack {
                Text(app.t(.inputsTitle))
                    .font(.brand(.semibold, 16, lang))
                    .foregroundStyle(Theme.paper)
                Spacer()
                Button(app.t(.reset)) {
                    price = "500"; cost = "200"; ship = "50"; cpa = "50"; confirm = "80"; deliver = "85"; other = "0"
                    focused = nil
                }
                .font(.brand(.medium, 13, lang))
                .foregroundStyle(Theme.coral)
            }
            .padding(.bottom, 8)
            row(app.t(.price), unit: app.t(.egp), text: $price, field: .price, lang: lang)
            row(app.t(.productCost), unit: app.t(.egp), text: $cost, field: .cost, lang: lang)
            row(app.t(.shipping), note: app.t(.shippingNote), unit: app.t(.egp), text: $ship, field: .ship, lang: lang)
            row(app.t(.cpa), note: app.t(.cpaNote), unit: app.t(.egp), text: $cpa, field: .cpa, lang: lang)
            row(app.t(.confirmRate), unit: "%", text: $confirm, field: .confirm, lang: lang)
            row(app.t(.deliveryRate), unit: "%", text: $deliver, field: .deliver, lang: lang)
            row(app.t(.otherCosts), note: app.t(.otherNote), unit: app.t(.egp), text: $other, field: .other, lang: lang, last: true)
        }
        .padding(16)
        .card()
    }

    private func row(_ title: String, note: String? = nil, unit: String, text: Binding<String>, field: Field, lang: Lang, last: Bool = false) -> some View {
        VStack(spacing: 0) {
            HStack(alignment: .center, spacing: 12) {
                VStack(alignment: .leading, spacing: 2) {
                    Text(title)
                        .font(.brand(.medium, 15, lang))
                        .foregroundStyle(Theme.paper)
                    if let note {
                        Text(note)
                            .font(.brand(.regular, 11.5, lang, relativeTo: .caption))
                            .foregroundStyle(Theme.faint)
                            .fixedSize(horizontal: false, vertical: true)
                    }
                }
                Spacer(minLength: 8)
                HStack(spacing: 6) {
                    TextField("0", text: text)
                        .keyboardType(.decimalPad)
                        .multilineTextAlignment(.trailing)
                        .font(.custom("Unbounded-SemiBold", size: 16))
                        .foregroundStyle(Theme.paper)
                        .focused($focused, equals: field)
                        .frame(width: 92)
                        .onChange(of: text.wrappedValue) { value in
                            let cleaned = String(value.asciiDigits.filter { "0123456789.".contains($0) }.prefix(9))
                            if cleaned != value { text.wrappedValue = cleaned }
                        }
                    Text(unit)
                        .font(.brand(.medium, 12, lang))
                        .foregroundStyle(Theme.muted)
                        .frame(minWidth: 26, alignment: .leading)
                }
                .environment(\.layoutDirection, .leftToRight)
                .padding(.horizontal, 12)
                .frame(height: 44)
                .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 12, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: 12, style: .continuous)
                    .strokeBorder(focused == field ? Theme.coral : Theme.line2, lineWidth: 1))
                .onTapGesture { focused = field }
            }
            .padding(.vertical, 10)
            if !last {
                Rectangle().fill(Theme.line).frame(height: 1)
            }
        }
    }

    // MARK: results

    private func results(_ lang: Lang) -> some View {
        let m = math
        let winning = m.profit > 0
        return VStack(alignment: .leading, spacing: 16) {
            Text(app.t(.per100))
                .font(.brand(.medium, 13, lang))
                .foregroundStyle(Theme.muted)
            HStack(alignment: .firstTextBaseline, spacing: 10) {
                VStack(alignment: .leading, spacing: 4) {
                    Text(app.t(.netProfit))
                        .font(.brand(.semibold, 15, lang))
                        .foregroundStyle(Theme.paper)
                    HStack(alignment: .firstTextBaseline, spacing: 6) {
                        Text(Num.format(m.profit))
                            .font(.custom("Unbounded-SemiBold", size: 32, relativeTo: .largeTitle))
                            .foregroundStyle(winning ? AnyShapeStyle(Theme.grad) : AnyShapeStyle(Theme.coral))
                            .minimumScaleFactor(0.5)
                            .lineLimit(1)
                        Text(app.t(.egp))
                            .font(.brand(.medium, 13, lang))
                            .foregroundStyle(Theme.muted)
                    }
                    .environment(\.layoutDirection, .leftToRight)
                }
                Spacer()
                Text(winning ? app.t(.profitable) : app.t(.losing))
                    .font(.brand(.semibold, 13, lang))
                    .foregroundStyle(winning ? Theme.mint : Theme.coral)
                    .padding(.horizontal, 12)
                    .padding(.vertical, 6)
                    .background((winning ? Theme.mint : Theme.coral).opacity(0.14), in: Capsule())
            }
            funnel(m, lang)
            LazyVGrid(columns: [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)], spacing: 10) {
                metric(app.t(.profitPerOrder), m.profitPerDelivered.map { Num.format($0) } ?? "—", unit: app.t(.egp), lang: lang)
                metric(app.t(.adPerDelivered), m.adPerDelivered.map { Num.format($0) } ?? "—", unit: app.t(.egp), lang: lang)
                metric(app.t(.breakEvenCPA), Num.format(max(m.breakEvenCPA, 0)), unit: app.t(.egp), lang: lang, hot: true)
                metric(app.t(.roas), m.roas.map { Num.format($0, decimals: 2) + "x" } ?? "—", unit: "", lang: lang)
                metric(app.t(.breakEvenROAS), m.breakEvenROAS.map { Num.format($0, decimals: 2) + "x" } ?? "—", unit: "", lang: lang)
                metric(app.t(.returned), Num.format(m.returned, decimals: 1), unit: "", lang: lang)
            }
            if !winning {
                HStack(alignment: .top, spacing: 8) {
                    Image(systemName: "exclamationmark.triangle.fill").foregroundStyle(Theme.amber)
                    Text(app.t(.losingHint))
                        .font(.brand(.regular, 14, lang))
                        .foregroundStyle(Theme.paper.opacity(0.9))
                        .fixedSize(horizontal: false, vertical: true)
                }
            }
        }
        .padding(18)
        .card()
    }

    private func funnel(_ m: CODMath, _ lang: Lang) -> some View {
        let steps: [(String, Double)] = [(app.t(.ordersPlaced), m.orders), (app.t(.confirmed), m.confirmed), (app.t(.delivered), m.delivered)]
        return VStack(alignment: .leading, spacing: 8) {
            ForEach(Array(steps.enumerated()), id: \.offset) { i, step in
                HStack(spacing: 10) {
                    Text(step.0)
                        .font(.brand(.medium, 12.5, lang))
                        .foregroundStyle(Theme.muted)
                        .frame(width: 96, alignment: .leading)
                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            Capsule().fill(Theme.ink3)
                            Capsule()
                                .fill(i == 2 ? AnyShapeStyle(Theme.grad) : AnyShapeStyle(Theme.line2))
                                .frame(width: max(8, geo.size.width * CGFloat(step.1 / 100)))
                        }
                    }
                    .frame(height: 10)
                    Text(Num.format(step.1, decimals: 1))
                        .font(.custom("Unbounded-SemiBold", size: 12))
                        .foregroundStyle(Theme.paper)
                        .frame(width: 40, alignment: .trailing)
                }
            }
        }
        .animation(.easeOut(duration: 0.25), value: m.delivered)
    }

    private func metric(_ title: String, _ value: String, unit: String, lang: Lang, hot: Bool = false) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(title)
                .font(.brand(.regular, 12, lang, relativeTo: .caption))
                .foregroundStyle(Theme.muted)
                .lineLimit(2)
                .fixedSize(horizontal: false, vertical: true)
            HStack(alignment: .firstTextBaseline, spacing: 4) {
                Text(value)
                    .font(.custom("Unbounded-SemiBold", size: 18, relativeTo: .title3))
                    .foregroundStyle(hot ? Theme.amber : Theme.paper)
                    .minimumScaleFactor(0.6)
                    .lineLimit(1)
                if !unit.isEmpty {
                    Text(unit).font(.brand(.medium, 11, lang)).foregroundStyle(Theme.faint)
                }
            }
            .environment(\.layoutDirection, .leftToRight)
        }
        .padding(12)
        .frame(maxWidth: .infinity, minHeight: 84, alignment: .topLeading)
        .background(Theme.ink3, in: RoundedRectangle(cornerRadius: 14, style: .continuous))
    }
}
