import SwiftUI

/// The CTRL wordmark from ctrlsolutions-eg.com (viewBox 454 x 162), drawn as a vector shape.
struct CTRLMark: Shape {
    static let size = CGSize(width: 454, height: 162)
    // flat x, y pairs per sub-path (straight lines only)
    static let subpaths: [[CGFloat]] = [
        [3, 136, 3, 157.62, 3.5, 158.12, 213.38, 158.12, 213.88, 157.62, 213.88, 136, 213.25, 135.25, 3.62, 135.25],
        [391.88, 67, 391.62, 161.38, 392.38, 161.75, 454, 161.62, 454.38, 161.25, 454.38, 142.62, 453.75, 142, 413.38, 142, 412.62, 141.38, 412.62, 67.25, 412, 66.75],
        [267.38, 66.75, 267, 67.25, 267.12, 161.5, 287.62, 161.62, 288, 160.5, 288, 132.38, 288.62, 131.88, 302.5, 131.88, 304.12, 133.38, 320.25, 161.62, 344, 161.62, 343.62, 160.25, 325, 129.38, 325.5, 128, 331.62, 124.5, 336.38, 119.75, 338.75, 116.38, 341.75, 109.25, 342.88, 102.88, 342.62, 93.88, 340.5, 85.62, 337.5, 80.12, 333.25, 75.25, 327.62, 71.25, 323.12, 69.25, 315.38, 67.12],
        [288, 85.12, 288.5, 84.75, 308.25, 84.75, 312.75, 85.88, 316.25, 87.75, 319.12, 90.62, 321.12, 95.38, 321.5, 100.12, 321, 104.25, 318.88, 108.38, 317.25, 110.12, 314.62, 112, 312.38, 113, 308.38, 113.88, 288.38, 114, 287.88, 113.25],
        [242, 2.25, 242, 23.88, 242.5, 24.62, 452.38, 24.62, 452.88, 24.12, 453, 2.62, 452.25, 1.75, 242.62, 1.75],
        [137.38, 1.75, 136.88, 2.62, 136.88, 20.25, 137.38, 21.12, 166.38, 21.12, 167.12, 21.75, 167.12, 96.5, 187.75, 96.62, 188.12, 96.25, 188.12, 22.25, 189.38, 21.12, 218.38, 21.12, 218.75, 20.5, 218.62, 2.12, 218.25, 1.75],
        [43, 0, 32.25, 2.25, 21.62, 7.25, 14.12, 13.38, 8.12, 20.62, 3.25, 30.38, 1.25, 37.5, 0.12, 46, 1.12, 60.25, 4.25, 70.38, 7.38, 76.38, 13.5, 84.12, 21.62, 90.88, 28.75, 94.62, 38.62, 97.62, 48.12, 98.5, 59.5, 97.62, 67.38, 95.62, 74.38, 92.62, 80.38, 88.75, 87.38, 82.5, 92.62, 75.38, 95.62, 69.38, 97.88, 61.12, 76.5, 61, 73.25, 67.25, 67.25, 73.25, 62.5, 76.12, 57.38, 77.75, 48.88, 78.62, 42.62, 77.88, 37.62, 76.25, 33.5, 74, 27.62, 68.25, 25.62, 65.38, 22.75, 58.62, 21.62, 51.25, 22, 42.62, 23.75, 36.5, 25.75, 32.5, 31.75, 25.75, 38.25, 21.75, 44.12, 20, 51.25, 19.62, 58.75, 20.75, 65.5, 23.75, 72.12, 29.62, 76.5, 36.75, 97, 36.88, 97.5, 36.12, 95.62, 30.38, 91.5, 22.12, 86.38, 15.25, 79.38, 9.12, 73.62, 5.5, 66, 2.25, 56.75, 0.12],
    ]

    func path(in rect: CGRect) -> Path {
        let s = min(rect.width / Self.size.width, rect.height / Self.size.height)
        let ox = rect.minX + (rect.width - Self.size.width * s) / 2
        let oy = rect.minY + (rect.height - Self.size.height * s) / 2
        var p = Path()
        for sub in Self.subpaths where sub.count >= 4 {
            p.move(to: CGPoint(x: ox + sub[0] * s, y: oy + sub[1] * s))
            var i = 2
            while i + 1 < sub.count {
                p.addLine(to: CGPoint(x: ox + sub[i] * s, y: oy + sub[i + 1] * s))
                i += 2
            }
            p.closeSubpath()
        }
        return p
    }
}

/// Wordmark + "SOLUTIONS", as in the site header.
struct BrandLockup: View {
    var height: CGFloat = 18
    var body: some View {
        HStack(spacing: height * 0.5) {
            CTRLMark()
                .fill(Theme.paper, style: FillStyle(eoFill: true))
                .frame(width: height * CTRLMark.size.width / CTRLMark.size.height, height: height)
            Text("SOLUTIONS")
                .font(.custom("InstrumentSans-Medium", size: height * 0.5))
                .tracking(height * 0.2)
                .foregroundStyle(Theme.muted)
        }
        .environment(\.layoutDirection, .leftToRight)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("CTRL Solutions")
    }
}
