import UIKit

/// Native screen shown when there's no connection; retries by itself when the network comes back.
final class OfflineView: UIView {
    var onRetry: (() -> Void)?

    override init(frame: CGRect) {
        super.init(frame: frame)
        backgroundColor = Brand.paper

        let icon = UIImageView(image: UIImage(systemName: "wifi.slash",
                                              withConfiguration: UIImage.SymbolConfiguration(pointSize: 44, weight: .semibold)))
        icon.tintColor = Brand.gold
        icon.contentMode = .scaleAspectFit

        let title = UILabel()
        title.text = "مفيش اتصال بالإنترنت"
        title.font = .systemFont(ofSize: 22, weight: .bold)
        title.textColor = Brand.ink
        title.textAlignment = .center

        let body = UILabel()
        body.text = "اتأكد من الواي فاي أو الداتا. أول ما النت يرجع هنكمّل من مكانك على طول."
        body.font = .systemFont(ofSize: 15)
        body.textColor = UIColor(white: 0.35, alpha: 1)
        body.numberOfLines = 0
        body.textAlignment = .center

        var conf = UIButton.Configuration.filled()
        conf.title = "حاول تاني"
        conf.baseBackgroundColor = Brand.ink
        conf.baseForegroundColor = .white
        conf.cornerStyle = .capsule
        conf.contentInsets = NSDirectionalEdgeInsets(top: 12, leading: 28, bottom: 12, trailing: 28)
        let button = UIButton(configuration: conf)
        button.addTarget(self, action: #selector(tapRetry), for: .touchUpInside)

        let stack = UIStackView(arrangedSubviews: [icon, title, body, button])
        stack.axis = .vertical
        stack.alignment = .center
        stack.spacing = 14
        stack.setCustomSpacing(24, after: body)
        stack.translatesAutoresizingMaskIntoConstraints = false
        addSubview(stack)
        NSLayoutConstraint.activate([
            stack.centerYAnchor.constraint(equalTo: centerYAnchor),
            stack.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 32),
            stack.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -32),
            icon.heightAnchor.constraint(equalToConstant: 56),
        ])
    }

    required init?(coder: NSCoder) { fatalError() }

    @objc private func tapRetry() {
        UIImpactFeedbackGenerator(style: .light).impactOccurred()
        onRetry?()
    }
}
