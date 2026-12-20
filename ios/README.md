# UGC ARABIA — iOS app

Native iOS shell for https://ugc-arabia.com (Swift, UIKit + WKWebView).

- Native tab bar (Home · Creators · Campaigns · Community · Messages) with unread badge
- Pull to refresh, native offline screen with auto-retry
- Native share sheet (Web Share API bridge), haptics
- Camera / microphone / photos for verification selfie, portfolio and voice notes
- External links open in Safari view or the matching app; no third-party ad pixels inside the app

Built and uploaded by `.github/workflows/ios.yml` on a GitHub macOS runner.
Secret needed: `ASC_KEY_P8` (the .p8 file contents; key ID and issuer ID are in the workflow) (App Store Connect API key, Admin role).
Without them the workflow only compiles the app (no signing) to check the code.

