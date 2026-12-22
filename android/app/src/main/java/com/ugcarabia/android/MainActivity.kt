package com.ugcarabia.android

import android.Manifest
import android.annotation.SuppressLint
import android.content.ActivityNotFoundException
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.net.ConnectivityManager
import android.net.Network
import android.net.NetworkCapabilities
import android.net.Uri
import android.os.Bundle
import android.provider.MediaStore
import android.view.View
import android.webkit.CookieManager
import android.webkit.JavascriptInterface
import android.webkit.PermissionRequest
import android.webkit.ValueCallback
import android.webkit.WebChromeClient
import android.webkit.WebResourceError
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ProgressBar
import androidx.activity.OnBackPressedCallback
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.browser.customtabs.CustomTabColorSchemeParams
import androidx.browser.customtabs.CustomTabsIntent
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.swiperefreshlayout.widget.SwipeRefreshLayout
import androidx.webkit.WebViewCompat
import androidx.webkit.WebViewFeature
import java.io.File

class MainActivity : AppCompatActivity() {

    companion object {
        const val HOST = "ugc-arabia.com"
        const val HOME = "https://ugc-arabia.com/"
        val APP_HOSTS = setOf(HOST, "www.$HOST")
        private val PURCHASE = listOf("/pro", "/pro/checkout", "/business/pro", "/business/pro/checkout", "/blackfriday")

        fun isPurchasePath(path: String): Boolean {
            val p = if (path.length > 1 && path.endsWith("/")) path.dropLast(1) else path
            return PURCHASE.any { p == it || p.startsWith("$it/") }
        }
    }

    private lateinit var web: WebView
    private lateinit var refresh: SwipeRefreshLayout
    private lateinit var progress: ProgressBar
    private lateinit var offline: LinearLayout

    private var fileCallback: ValueCallback<Array<Uri>>? = null
    private var cameraUri: Uri? = null
    private var pendingPermission: PermissionRequest? = null
    private var docStartInjected = false
    private var lastFailed = false
    private var netCallback: ConnectivityManager.NetworkCallback? = null

    private val fileChooser = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { res ->
        val cb = fileCallback ?: return@registerForActivityResult
        fileCallback = null
        var result: Array<Uri>? = null
        if (res.resultCode == RESULT_OK) {
            val data = res.data
            result = when {
                data?.clipData != null -> Array(data.clipData!!.itemCount) { data.clipData!!.getItemAt(it).uri }
                data?.data != null -> arrayOf(data.data!!)
                cameraUri != null -> arrayOf(cameraUri!!)
                else -> null
            }
        }
        cameraUri = null
        cb.onReceiveValue(result)
    }

    private val mediaPermissions = registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { granted ->
        val req = pendingPermission ?: return@registerForActivityResult
        pendingPermission = null
        val allowed = req.resources.filter { r ->
            when (r) {
                PermissionRequest.RESOURCE_VIDEO_CAPTURE -> granted[Manifest.permission.CAMERA] == true || hasPerm(Manifest.permission.CAMERA)
                PermissionRequest.RESOURCE_AUDIO_CAPTURE -> granted[Manifest.permission.RECORD_AUDIO] == true || hasPerm(Manifest.permission.RECORD_AUDIO)
                else -> false
            }
        }
        if (allowed.isEmpty()) req.deny() else req.grant(allowed.toTypedArray())
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        installSplashScreen()
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        web = findViewById(R.id.web)
        refresh = findViewById(R.id.refresh)
        progress = findViewById(R.id.progress)
        offline = findViewById(R.id.offline)

        val root = findViewById<View>(R.id.root)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout())
            val ime = insets.getInsets(WindowInsetsCompat.Type.ime())
            v.setPadding(bars.left, bars.top, bars.right, maxOf(bars.bottom, ime.bottom))
            WindowInsetsCompat.CONSUMED
        }

        refresh.setColorSchemeColors(ContextCompat.getColor(this, R.color.gold))
        refresh.setProgressBackgroundColorSchemeColor(ContextCompat.getColor(this, R.color.bg))
        refresh.setOnChildScrollUpCallback { _, _ -> web.scrollY > 0 }
        refresh.setOnRefreshListener { web.reload() }

        findViewById<Button>(R.id.retry).setOnClickListener { retry() }

        setupWebView()

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (web.canGoBack()) web.goBack() else finish()
            }
        })

        if (savedInstanceState != null) {
            web.restoreState(savedInstanceState)
        } else {
            web.loadUrl(startUrl(intent))
        }
        watchNetwork()
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun setupWebView() {
        with(web.settings) {
            javaScriptEnabled = true
            domStorageEnabled = true
            mediaPlaybackRequiresUserGesture = false
            loadWithOverviewMode = true
            useWideViewPort = true
            setSupportZoom(false)
            builtInZoomControls = false
            allowFileAccess = false
            allowContentAccess = true
            mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
            userAgentString = "$userAgentString UGCArabiaApp-Android/${BuildConfig.VERSION_NAME}"
        }
        CookieManager.getInstance().setAcceptCookie(true)
        CookieManager.getInstance().setAcceptThirdPartyCookies(web, true)
        web.addJavascriptInterface(JsBridge(), "UGCANative")
        web.overScrollMode = View.OVER_SCROLL_NEVER

        if (WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
            WebViewCompat.addDocumentStartJavaScript(web, AppScript.JS, setOf("https://$HOST", "https://www.$HOST"))
            docStartInjected = true
        }

        web.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                if (!request.isForMainFrame) return false
                return route(request.url)
            }

            override fun onPageStarted(view: WebView, url: String?, favicon: Bitmap?) {
                lastFailed = false
                progress.visibility = View.VISIBLE
                if (!docStartInjected && isAppUrl(url)) view.evaluateJavascript(AppScript.JS, null)
            }

            override fun onPageFinished(view: WebView, url: String?) {
                refresh.isRefreshing = false
                progress.visibility = View.GONE
                if (!docStartInjected && isAppUrl(url)) view.evaluateJavascript(AppScript.JS, null)
                if (!lastFailed) offline.visibility = View.GONE
                CookieManager.getInstance().flush()
            }

            override fun onReceivedError(view: WebView, request: WebResourceRequest, error: WebResourceError) {
                if (request.isForMainFrame) {
                    lastFailed = true
                    refresh.isRefreshing = false
                    offline.visibility = View.VISIBLE
                }
            }
        }

        web.webChromeClient = object : WebChromeClient() {
            override fun onProgressChanged(view: WebView, newProgress: Int) {
                progress.progress = newProgress
                if (newProgress >= 100) progress.visibility = View.GONE
            }

            override fun onPermissionRequest(request: PermissionRequest) {
                val host = request.origin?.host?.lowercase()
                if (host !in APP_HOSTS) { request.deny(); return }
                val needed = mutableListOf<String>()
                request.resources.forEach {
                    if (it == PermissionRequest.RESOURCE_VIDEO_CAPTURE) needed += Manifest.permission.CAMERA
                    if (it == PermissionRequest.RESOURCE_AUDIO_CAPTURE) needed += Manifest.permission.RECORD_AUDIO
                }
                if (needed.isEmpty()) { request.deny(); return }
                val missing = needed.filterNot { hasPerm(it) }
                if (missing.isEmpty()) {
                    request.grant(request.resources.filter {
                        it == PermissionRequest.RESOURCE_VIDEO_CAPTURE || it == PermissionRequest.RESOURCE_AUDIO_CAPTURE
                    }.toTypedArray())
                } else {
                    pendingPermission = request
                    mediaPermissions.launch(missing.toTypedArray())
                }
            }

            override fun onShowFileChooser(view: WebView, callback: ValueCallback<Array<Uri>>, params: FileChooserParams): Boolean {
                fileCallback?.onReceiveValue(null)
                fileCallback = callback
                val accept = params.acceptTypes.joinToString(",").lowercase()
                val pick = try { params.createIntent() } catch (e: Exception) {
                    Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*")
                }
                if (params.mode == FileChooserParams.MODE_OPEN_MULTIPLE) pick.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true)
                val extras = mutableListOf<Intent>()
                val wantsVideo = accept.contains("video")
                val wantsImage = accept.isBlank() || accept.contains("image") || accept.contains("*")
                if (hasPerm(Manifest.permission.CAMERA) || !declaresCamera()) {
                    if (wantsImage) cameraIntent(MediaStore.ACTION_IMAGE_CAPTURE, "jpg")?.let { extras += it }
                    if (wantsVideo) cameraIntent(MediaStore.ACTION_VIDEO_CAPTURE, "mp4")?.let { extras += it }
                }
                val chooser = Intent.createChooser(pick, getString(R.string.choose_file))
                if (extras.isNotEmpty()) chooser.putExtra(Intent.EXTRA_INITIAL_INTENTS, extras.toTypedArray())
                return try {
                    fileChooser.launch(chooser); true
                } catch (e: ActivityNotFoundException) {
                    fileCallback = null; false
                }
            }
        }

        web.setDownloadListener { url, _, _, _, _ -> openExternal(Uri.parse(url)) }
    }

    /** Returns true when the app handles the URL itself (WebView must not load it). */
    private fun route(uri: Uri): Boolean {
        val scheme = uri.scheme?.lowercase() ?: return false
        if (scheme == "http" || scheme == "https") {
            val host = uri.host?.lowercase() ?: ""
            if (host in APP_HOSTS) {
                val path = uri.path ?: "/"
                if (path.startsWith("/auth/google") || path.startsWith("/auth/facebook")) {
                    alert(R.string.social_login_title, R.string.social_login_body); return true
                }
                if (isPurchasePath(path)) {
                    alert(R.string.purchase_title, R.string.purchase_body); return true
                }
                return false
            }
            openCustomTab(uri); return true
        }
        if (scheme == "intent") {
            try {
                val i = Intent.parseUri(uri.toString(), Intent.URI_INTENT_SCHEME)
                i.addCategory(Intent.CATEGORY_BROWSABLE); i.component = null; i.selector = null
                startActivity(i)
            } catch (e: Exception) {
                val fallback = try { Intent.parseUri(uri.toString(), Intent.URI_INTENT_SCHEME).getStringExtra("browser_fallback_url") } catch (_: Exception) { null }
                if (fallback != null) openCustomTab(Uri.parse(fallback))
            }
            return true
        }
        openExternal(uri)
        return true
    }

    private fun isAppUrl(url: String?): Boolean = url?.let { Uri.parse(it).host?.lowercase() in APP_HOSTS } ?: false

    private fun startUrl(intent: Intent?): String {
        val data = intent?.data ?: return HOME
        if (data.scheme == "ugcarabia") {
            val path = (data.host ?: "") + (data.path ?: "")
            return HOME + path.trimStart('/') + (data.query?.let { "?$it" } ?: "")
        }
        if (data.host?.lowercase() in APP_HOSTS) return data.toString()
        return HOME
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        if (intent.data != null) web.loadUrl(startUrl(intent))
    }

    private fun openCustomTab(uri: Uri) {
        try {
            val colors = CustomTabColorSchemeParams.Builder().setToolbarColor(ContextCompat.getColor(this, R.color.bg)).build()
            CustomTabsIntent.Builder().setDefaultColorSchemeParams(colors).setShowTitle(true).build().launchUrl(this, uri)
        } catch (e: Exception) {
            openExternal(uri)
        }
    }

    private fun openExternal(uri: Uri) {
        try { startActivity(Intent(Intent.ACTION_VIEW, uri)) } catch (_: Exception) { }
    }

    private fun cameraIntent(action: String, ext: String): Intent? {
        return try {
            val dir = File(cacheDir, "captures").apply { mkdirs() }
            val file = File.createTempFile("capture_", ".$ext", dir)
            val uri = FileProvider.getUriForFile(this, "$packageName.files", file)
            cameraUri = uri
            Intent(action).putExtra(MediaStore.EXTRA_OUTPUT, uri)
                .addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION or Intent.FLAG_GRANT_READ_URI_PERMISSION)
        } catch (e: Exception) { null }
    }

    private fun declaresCamera(): Boolean = true

    private fun hasPerm(p: String) = ContextCompat.checkSelfPermission(this, p) == PackageManager.PERMISSION_GRANTED

    private fun alert(title: Int, body: Int) {
        AlertDialog.Builder(this).setTitle(title).setMessage(body).setPositiveButton(R.string.ok, null).show()
    }

    private fun retry() {
        offline.visibility = View.GONE
        if (web.url.isNullOrBlank()) web.loadUrl(HOME) else web.reload()
    }

    private fun watchNetwork() {
        val cm = getSystemService(ConnectivityManager::class.java) ?: return
        val cb = object : ConnectivityManager.NetworkCallback() {
            override fun onAvailable(network: Network) {
                runOnUiThread { if (offline.visibility == View.VISIBLE) retry() }
            }
        }
        try { cm.registerDefaultNetworkCallback(cb); netCallback = cb } catch (_: Exception) { }
        val caps = cm.getNetworkCapabilities(cm.activeNetwork)
        if (caps == null || !caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)) offline.visibility = View.VISIBLE
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        web.saveState(outState)
    }

    override fun onPause() { super.onPause(); CookieManager.getInstance().flush() }

    override fun onDestroy() {
        netCallback?.let { try { getSystemService(ConnectivityManager::class.java)?.unregisterNetworkCallback(it) } catch (_: Exception) { } }
        super.onDestroy()
    }

    inner class JsBridge {
        @JavascriptInterface
        fun share(title: String, text: String, url: String) {
            val body = listOf(text, url).filter { it.isNotBlank() }.joinToString("\n")
            val send = Intent(Intent.ACTION_SEND).setType("text/plain")
                .putExtra(Intent.EXTRA_SUBJECT, title).putExtra(Intent.EXTRA_TEXT, body)
            runOnUiThread { startActivity(Intent.createChooser(send, title.ifBlank { getString(R.string.app_name) })) }
        }
    }
}
