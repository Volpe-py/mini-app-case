package com.volpe.miniappcase;

import android.Manifest;
import android.annotation.SuppressLint;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.ActivityNotFoundException;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraManager;
import android.location.Location;
import android.location.LocationManager;
import android.net.Uri;
import android.os.BatteryManager;
import android.os.Build;
import android.os.Bundle;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.app.NotificationCompat;
import androidx.core.content.ContextCompat;
import androidx.core.content.FileProvider;
import androidx.webkit.WebViewAssetLoader;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedInputStream;
import java.io.BufferedReader;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLConnection;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public class MainActivity extends AppCompatActivity {
    private static final String VAULT_URL = "https://appassets.androidplatform.net/vault/index.html";
    private static final String MINIAPP_BASE = "https://appassets.androidplatform.net/miniapps/";
    private static final String PREFS_SETTINGS = "mac_host_settings";
    private static final String PREFS_NOTES = "mac_agent_notes";
    private static final String DEFAULT_TG_BOT = "antigravitmesagesprivate_bot";
    private static final String NOTIF_CHANNEL = "mac_notifications";
    private static final int REQ_JIT_PERM = 2042;

    private WebView webView;
    private SharedPreferences settingsPrefs;
    private final ExecutorService ioPool = Executors.newCachedThreadPool();
    private volatile String activeMiniAppId = null;
    private long lastExitPressMs = 0L;
    private ActivityResultLauncher<String[]> filePickerLauncher;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(@Nullable Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        settingsPrefs = getSharedPreferences(PREFS_SETTINGS, MODE_PRIVATE);
        ensureNotificationChannel();

        filePickerLauncher = registerForActivityResult(
                new ActivityResultContracts.OpenDocument(),
                uri -> {
                    if (uri != null) {
                        installFromContentUriAsync(uri);
                    }
                }
        );

        webView = new WebView(this);
        setContentView(webView);

        WebSettings ws = webView.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setDatabaseEnabled(true);
        ws.setAllowFileAccess(false);
        ws.setMediaPlaybackRequiresUserGesture(false);
        ws.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);

        WebViewAssetLoader assetLoader = new WebViewAssetLoader.Builder()
                .addPathHandler("/vault/", new VaultPathHandler())
                .addPathHandler("/miniapps/", new MiniAppPathHandler())
                .build();

        webView.setWebViewClient(new WebViewClient() {
            @Nullable
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetLoader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                if (url != null && url.startsWith(MINIAPP_BASE)) {
                    injectFloatingReturnPill();
                }
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(final PermissionRequest request) {
                runOnUiThread(() -> request.grant(request.getResources()));
            }
        });

        webView.addJavascriptInterface(new MacBridge(), "MACBridge");
        webView.loadUrl(VAULT_URL);

        handleIncomingIntent(getIntent());
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        handleIncomingIntent(intent);
    }

    private void handleIncomingIntent(@Nullable Intent intent) {
        if (intent == null) return;
        if (Intent.ACTION_VIEW.equals(intent.getAction()) && intent.getData() != null) {
            installFromContentUriAsync(intent.getData());
        }
    }

    private void injectFloatingReturnPill() {
        try {
            InputStream is = getAssets().open("vault/inapp-note.js");
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            byte[] buf = new byte[4096];
            int n;
            while ((n = is.read(buf)) > 0) bos.write(buf, 0, n);
            is.close();
            webView.evaluateJavascript(bos.toString("UTF-8"), null);
            return;
        } catch (Exception ignored) {
        }
        String fallbackJs = "(function(){"
                + "if(document.getElementById('mac-vault-pill')) return;"
                + "var b=document.createElement('button');"
                + "b.id='mac-vault-pill';"
                + "b.textContent='← Kasa';"
                + "b.style.cssText='position:fixed;top:10px;right:10px;z-index:2147483646;padding:5px 10px;"
                + "border-radius:999px;border:1px solid rgba(128,128,128,0.35);background:rgba(15,18,24,0.72);"
                + "color:#f1f5f9;font:600 11px/1 system-ui,sans-serif;backdrop-filter:blur(8px);opacity:0.78;cursor:pointer;';"
                + "b.onclick=function(){if(window.MACBridge) window.MACBridge.returnToVault();};"
                + "document.body.appendChild(b);"
                + "})();";
        webView.evaluateJavascript(fallbackJs, null);
    }

    @Override
    public void onBackPressed() {
        if (webView == null) {
            super.onBackPressed();
            return;
        }
        if (activeMiniAppId != null) {
            // Hierarchy: 1) In-app note overlay -> 2) Mini-app modal/subpage -> 3) Return cleanly to Vault
            webView.evaluateJavascript(
                    "(function(){ if(window.MACNoteOverlayBack && window.MACNoteOverlayBack()) return 'handled'; return (window.MACAppBack && window.MACAppBack()) ? 'handled' : 'root'; })()",
                    val -> {
                        if (val != null && val.contains("handled")) {
                            return;
                        }
                        returnToVaultUi();
                    }
            );
            return;
        }

        // Inside Vault: 1) Close open drawer/settings -> 2) Double-back within 2s to exit
        webView.evaluateJavascript(
                "(function(){ return (window.MACVaultBack && window.MACVaultBack()) ? 'handled' : 'root'; })()",
                val -> {
                    if (val != null && val.contains("handled")) {
                        return;
                    }
                    long now = System.currentTimeMillis();
                    if (now - lastExitPressMs < 2000) {
                        finish();
                    } else {
                        lastExitPressMs = now;
                        webView.evaluateJavascript(
                                "window.MACVaultToast && window.MACVaultToast('Çıkmak için tekrar geri basın')",
                                null
                        );
                    }
                }
        );
    }

    private void returnToVaultUi() {
        activeMiniAppId = null;
        runOnUiThread(() -> {
            webView.clearHistory();
            webView.loadUrl(VAULT_URL);
        });
    }

    private void ensureNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel ch = new NotificationChannel(
                    NOTIF_CHANNEL, "Mini App Case", NotificationManager.IMPORTANCE_DEFAULT);
            NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            if (nm != null) nm.createNotificationChannel(ch);
        }
    }

    private File getMiniAppsRoot() {
        File d = new File(getFilesDir(), "miniapps");
        if (!d.exists()) d.mkdirs();
        return d;
    }

    private File getPackagesRoot() {
        File d = new File(getFilesDir(), "packages");
        if (!d.exists()) d.mkdirs();
        return d;
    }

    private class VaultPathHandler implements WebViewAssetLoader.PathHandler {
        @Nullable
        @Override
        public WebResourceResponse handle(@NonNull String path) {
            String clean = path.isEmpty() ? "index.html" : path;
            try {
                InputStream is = getAssets().open("vault/" + clean);
                return new WebResourceResponse(guessMime(clean), "UTF-8", is);
            } catch (Exception e) {
                return null;
            }
        }
    }

    private class MiniAppPathHandler implements WebViewAssetLoader.PathHandler {
        @Nullable
        @Override
        public WebResourceResponse handle(@NonNull String path) {
            try {
                File root = getMiniAppsRoot();
                File f = new File(root, path);
                String rootCanon = root.getCanonicalPath() + File.separator;
                if (f.exists() && f.isFile() && f.getCanonicalPath().startsWith(rootCanon)) {
                    return new WebResourceResponse(guessMime(path), "UTF-8", new FileInputStream(f));
                }
            } catch (Exception ignored) {
            }
            return null;
        }
    }

    private static String guessMime(String path) {
        String lower = path.toLowerCase();
        if (lower.endsWith(".html")) return "text/html";
        if (lower.endsWith(".js")) return "application/javascript";
        if (lower.endsWith(".css")) return "text/css";
        if (lower.endsWith(".json")) return "application/json";
        if (lower.endsWith(".svg")) return "image/svg+xml";
        if (lower.endsWith(".png")) return "image/png";
        if (lower.endsWith(".webp")) return "image/webp";
        if (lower.endsWith(".jpg") || lower.endsWith(".jpeg")) return "image/jpeg";
        if (lower.endsWith(".mp3")) return "audio/mpeg";
        if (lower.endsWith(".wav")) return "audio/wav";
        String g = URLConnection.guessContentTypeFromName(lower);
        return g != null ? g : "application/octet-stream";
    }

    private void installFromContentUriAsync(Uri uri) {
        ioPool.execute(() -> {
            try {
                File tmp = new File(getCacheDir(), "import_" + System.currentTimeMillis() + ".macpkg");
                try (InputStream in = getContentResolver().openInputStream(uri);
                     FileOutputStream out = new FileOutputStream(tmp)) {
                    if (in == null) throw new Exception("Dosya okunamadı");
                    byte[] buf = new byte[8192];
                    int n;
                    while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                }
                JSONObject res = extractAndInstallZip(tmp, null, null);
                tmp.delete();
                notifyJsInstallResult(res);
            } catch (Exception e) {
                notifyJsInstallResult(errObj("Yerel kurulum hatası: " + e.getMessage()));
            }
        });
    }

    private void notifyJsInstallResult(JSONObject res) {
        String payload = JSONObject.quote(res.toString());
        runOnUiThread(() -> webView.evaluateJavascript(
                "window.onMacPackageInstalled && window.onMacPackageInstalled(JSON.parse(" + payload + "))",
                null
        ));
    }

    private JSONObject extractAndInstallZip(File zipFile, @Nullable String expectedAppId, @Nullable String expectedSha256) throws Exception {
        if (expectedSha256 != null && !expectedSha256.isEmpty()) {
            String actual = sha256File(zipFile);
            if (!actual.equalsIgnoreCase(expectedSha256)) {
                throw new SecurityException("SHA-256 doğrulaması başarısız!");
            }
        }

        File staging = new File(getCacheDir(), "stage_" + System.currentTimeMillis());
        staging.mkdirs();
        String stageCanon = staging.getCanonicalPath() + File.separator;

        try (ZipInputStream zis = new ZipInputStream(new BufferedInputStream(new FileInputStream(zipFile)))) {
            ZipEntry entry;
            byte[] buf = new byte[8192];
            while ((entry = zis.getNextEntry()) != null) {
                File outFile = new File(staging, entry.getName());
                if (!outFile.getCanonicalPath().startsWith(stageCanon)) {
                    throw new SecurityException("Zip Slip tespit edildi!");
                }
                if (entry.isDirectory()) {
                    outFile.mkdirs();
                } else {
                    File p = outFile.getParentFile();
                    if (p != null) p.mkdirs();
                    try (FileOutputStream fos = new FileOutputStream(outFile)) {
                        int n;
                        while ((n = zis.read(buf)) > 0) fos.write(buf, 0, n);
                    }
                }
                zis.closeEntry();
            }
        }

        File manifestFile = new File(staging, "manifest.json");
        if (!manifestFile.exists()) {
            deleteRec(staging);
            throw new Exception("Geçersiz .macpkg: manifest.json bulunamadı.");
        }
        JSONObject manifest = new JSONObject(readFileUtf8(manifestFile));
        String appId = manifest.optString("id", expectedAppId != null ? expectedAppId : "").trim();
        if (appId.isEmpty() || !appId.matches("[a-zA-Z0-9_-]+")) {
            deleteRec(staging);
            throw new Exception("Geçersiz uygulama ID.");
        }

        File targetDir = new File(getMiniAppsRoot(), appId);
        if (targetDir.exists()) deleteRec(targetDir);
        if (!staging.renameTo(targetDir)) {
            copyDir(staging, targetDir);
            deleteRec(staging);
        }

        // Keep original .macpkg for offline sharing
        File savedPkg = new File(getPackagesRoot(), appId + ".macpkg");
        copyFile(zipFile, savedPkg);

        JSONObject ok = new JSONObject();
        ok.put("ok", true);
        ok.put("id", appId);
        ok.put("name", manifest.optString("name", appId));
        ok.put("version", manifest.optString("version", "1.0.0"));
        return ok;
    }

    private static String sha256File(File f) throws Exception {
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        try (InputStream in = new BufferedInputStream(new FileInputStream(f))) {
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) md.update(buf, 0, n);
        }
        StringBuilder sb = new StringBuilder();
        for (byte b : md.digest()) sb.append(String.format("%02x", b));
        return sb.toString();
    }

    private static String readFileUtf8(File f) throws Exception {
        ByteArrayOutputStream bos = new ByteArrayOutputStream();
        try (InputStream in = new FileInputStream(f)) {
            byte[] buf = new byte[4096];
            int n;
            while ((n = in.read(buf)) > 0) bos.write(buf, 0, n);
        }
        return bos.toString("UTF-8");
    }

    private static void copyFile(File src, File dst) throws Exception {
        try (InputStream in = new FileInputStream(src); FileOutputStream out = new FileOutputStream(dst)) {
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
        }
    }

    private static void copyDir(File src, File dst) throws Exception {
        dst.mkdirs();
        File[] files = src.listFiles();
        if (files == null) return;
        for (File f : files) {
            File target = new File(dst, f.getName());
            if (f.isDirectory()) copyDir(f, target);
            else copyFile(f, target);
        }
    }

    private static void deleteRec(File f) {
        if (f.isDirectory()) {
            File[] kids = f.listFiles();
            if (kids != null) {
                for (File c : kids) deleteRec(c);
            }
        }
        f.delete();
    }

    private static JSONObject errObj(String msg) {
        JSONObject o = new JSONObject();
        try {
            o.put("ok", false);
            o.put("error", msg);
        } catch (Exception ignored) {
        }
        return o;
    }

    private HttpURLConnection openGitHubRequest(String repo, String branch, String filePath, String pat) throws Exception {
        boolean hasPat = pat != null && !pat.trim().isEmpty();
        String urlStr = hasPat
                ? "https://api.github.com/repos/" + repo + "/contents/" + filePath + "?ref=" + branch
                : "https://raw.githubusercontent.com/" + repo + "/" + branch + "/" + filePath;
        HttpURLConnection conn = (HttpURLConnection) new URL(urlStr).openConnection();
        conn.setConnectTimeout(15000);
        conn.setReadTimeout(30000);
        conn.setRequestProperty("User-Agent", "MiniAppCase/1.0");
        if (hasPat) {
            conn.setRequestProperty("Authorization", "Bearer " + pat.trim());
            conn.setRequestProperty("Accept", "application/vnd.github.raw+json");
        }
        return conn;
    }

    // ==================== UNIFIED NATIVE BRIDGE (window.MACBridge) ====================
    public class MacBridge {

        // --- Settings & OTA ---
        @JavascriptInterface
        public String getSettings() {
            JSONObject o = new JSONObject();
            try {
                o.put("repo", settingsPrefs.getString("repo", "Volpe-py/mini-app-case"));
                o.put("branch", settingsPrefs.getString("branch", "main"));
                o.put("hasPat", !settingsPrefs.getString("pat", "").isEmpty());
                o.put("theme", settingsPrefs.getString("theme", "dark"));
                o.put("viewMode", settingsPrefs.getString("viewMode", "split"));
                o.put("telegramBot", settingsPrefs.getString("telegramBot", DEFAULT_TG_BOT));
                o.put("webhookUrl", settingsPrefs.getString("webhookUrl", ""));
                o.put("hasWebhookToken", !settingsPrefs.getString("webhookToken", "").isEmpty());
            } catch (Exception ignored) {
            }
            return o.toString();
        }

        @JavascriptInterface
        public void saveSettings(String jsonStr) {
            try {
                JSONObject o = new JSONObject(jsonStr);
                SharedPreferences.Editor ed = settingsPrefs.edit();
                if (o.has("repo")) ed.putString("repo", o.optString("repo", "Volpe-py/mini-app-case").trim());
                if (o.has("branch")) ed.putString("branch", o.optString("branch", "main").trim());
                if (o.has("pat")) {
                    String pat = o.optString("pat", "").trim();
                    if (!"__KEEP__".equals(pat)) ed.putString("pat", pat);
                }
                if (o.has("theme")) ed.putString("theme", o.optString("theme", "dark"));
                if (o.has("viewMode")) ed.putString("viewMode", o.optString("viewMode", "split"));
                if (o.has("telegramBot")) {
                    String bot = o.optString("telegramBot", DEFAULT_TG_BOT).trim().replaceFirst("^@+", "");
                    ed.putString("telegramBot", bot.isEmpty() ? DEFAULT_TG_BOT : bot);
                }
                if (o.has("webhookUrl")) {
                    ed.putString("webhookUrl", o.optString("webhookUrl", "").trim());
                }
                if (o.has("webhookToken")) {
                    String wt = o.optString("webhookToken", "").trim();
                    if (!"__KEEP__".equals(wt)) ed.putString("webhookToken", wt);
                }
                ed.apply();
            } catch (Exception ignored) {
            }
        }

        @JavascriptInterface
        public String listInstalledApps() {
            JSONArray arr = new JSONArray();
            File[] dirs = getMiniAppsRoot().listFiles();
            if (dirs != null) {
                for (File d : dirs) {
                    if (!d.isDirectory()) continue;
                    File mf = new File(d, "manifest.json");
                    if (!mf.exists()) continue;
                    try {
                        JSONObject m = new JSONObject(readFileUtf8(mf));
                        m.put("installed", true);
                        arr.put(m);
                    } catch (Exception ignored) {
                    }
                }
            }
            return arr.toString();
        }

        @JavascriptInterface
        public void fetchRemoteRegistryAsync() {
            ioPool.execute(() -> {
                try {
                    String repo = settingsPrefs.getString("repo", "Volpe-py/mini-app-case");
                    String branch = settingsPrefs.getString("branch", "main");
                    String pat = settingsPrefs.getString("pat", "");
                    HttpURLConnection conn = openGitHubRequest(repo, branch, "registry.json", pat);
                    int code = conn.getResponseCode();
                    if (code != 200) throw new Exception("GitHub HTTP " + code);
                    StringBuilder sb = new StringBuilder();
                    try (BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8))) {
                        String line;
                        while ((line = br.readLine()) != null) sb.append(line).append('\n');
                    }
                    String quoted = JSONObject.quote(sb.toString());
                    runOnUiThread(() -> webView.evaluateJavascript(
                            "window.onMacRegistryLoaded && window.onMacRegistryLoaded({ok:true,data:JSON.parse(" + quoted + ")})",
                            null
                    ));
                } catch (Exception e) {
                    String msg = JSONObject.quote(e.getMessage() != null ? e.getMessage() : "Bağlantı hatası");
                    runOnUiThread(() -> webView.evaluateJavascript(
                            "window.onMacRegistryLoaded && window.onMacRegistryLoaded({ok:false,error:" + msg + "})",
                            null
                    ));
                }
            });
        }

        @JavascriptInterface
        public void fetchRemoteReportsAsync() {
            ioPool.execute(() -> {
                try {
                    String repo = settingsPrefs.getString("repo", "Volpe-py/mini-app-case");
                    String branch = settingsPrefs.getString("branch", "main");
                    String pat = settingsPrefs.getString("pat", "");
                    HttpURLConnection conn = openGitHubRequest(repo, branch, "reports.json", pat);
                    int code = conn.getResponseCode();
                    if (code != 200) throw new Exception("GitHub HTTP " + code);
                    StringBuilder sb = new StringBuilder();
                    try (BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8))) {
                        String line;
                        while ((line = br.readLine()) != null) sb.append(line).append('\n');
                    }
                    String quoted = JSONObject.quote(sb.toString());
                    runOnUiThread(() -> webView.evaluateJavascript(
                            "window.onMacReportsLoaded && window.onMacReportsLoaded({ok:true,data:JSON.parse(" + quoted + ")})",
                            null
                    ));
                } catch (Exception e) {
                    String msg = JSONObject.quote(e.getMessage() != null ? e.getMessage() : "Rapor alınamadı");
                    runOnUiThread(() -> webView.evaluateJavascript(
                            "window.onMacReportsLoaded && window.onMacReportsLoaded({ok:false,error:" + msg + "})",
                            null
                    ));
                }
            });
        }

        @JavascriptInterface
        public void installRemoteAppAsync(String appId, String packagePath, String expectedSha256) {
            ioPool.execute(() -> {
                try {
                    String repo = settingsPrefs.getString("repo", "Volpe-py/mini-app-case");
                    String branch = settingsPrefs.getString("branch", "main");
                    String pat = settingsPrefs.getString("pat", "");
                    HttpURLConnection conn = openGitHubRequest(repo, branch, packagePath, pat);
                    int code = conn.getResponseCode();
                    if (code != 200) throw new Exception("İndirme hatası HTTP " + code);
                    File tmp = new File(getCacheDir(), "dl_" + appId + ".macpkg");
                    try (InputStream in = new BufferedInputStream(conn.getInputStream());
                         FileOutputStream out = new FileOutputStream(tmp)) {
                        byte[] buf = new byte[8192];
                        int n;
                        while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                    }
                    JSONObject res = extractAndInstallZip(tmp, appId, expectedSha256);
                    tmp.delete();
                    notifyJsInstallResult(res);
                } catch (Exception e) {
                    notifyJsInstallResult(errObj("Kurulum başarısız (" + appId + "): " + e.getMessage()));
                }
            });
        }

        @JavascriptInterface
        public void pickLocalPackage() {
            runOnUiThread(() -> filePickerLauncher.launch(new String[]{"*/*"}));
        }

        @JavascriptInterface
        public void shareAppPackage(String appId) {
            File pkg = new File(getPackagesRoot(), appId + ".macpkg");
            if (!pkg.exists()) {
                runOnUiThread(() -> Toast.makeText(MainActivity.this, "Paket dosyası bulunamadı", Toast.LENGTH_SHORT).show());
                return;
            }
            Uri uri = FileProvider.getUriForFile(MainActivity.this, "com.volpe.miniappcase.fileprovider", pkg);
            Intent share = new Intent(Intent.ACTION_SEND);
            share.setType("application/octet-stream");
            share.putExtra(Intent.EXTRA_STREAM, uri);
            share.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            startActivity(Intent.createChooser(share, "Paketi Paylaş (.macpkg)"));
        }

        @JavascriptInterface
        public boolean uninstallApp(String appId) {
            if (!appId.matches("[a-zA-Z0-9_-]+")) return false;
            File d = new File(getMiniAppsRoot(), appId);
            if (d.exists()) deleteRec(d);
            File p = new File(getPackagesRoot(), appId + ".macpkg");
            if (p.exists()) p.delete();
            storageClear(appId);
            return true;
        }

        @JavascriptInterface
        public void launchMiniApp(String appId) {
            if (!appId.matches("[a-zA-Z0-9_-]+")) return;
            File mf = new File(new File(getMiniAppsRoot(), appId), "manifest.json");
            String entry = "index.html";
            try {
                if (mf.exists()) {
                    entry = new JSONObject(readFileUtf8(mf)).optString("entry_point", "index.html");
                }
            } catch (Exception ignored) {
            }
            activeMiniAppId = appId;
            String target = MINIAPP_BASE + appId + "/" + entry;
            runOnUiThread(() -> {
                webView.clearHistory();
                webView.loadUrl(target);
            });
        }

        @JavascriptInterface
        public void returnToVault() {
            returnToVaultUi();
        }

        // --- Isolated Per-App Persistent Storage ---
        private SharedPreferences appPrefs(String appId) {
            String safe = appId.replaceAll("[^a-zA-Z0-9_-]", "_");
            return getSharedPreferences("mac_app_" + safe, MODE_PRIVATE);
        }

        @JavascriptInterface
        public String storageGet(String appId, String key) {
            return appPrefs(appId).getString(key, null);
        }

        @JavascriptInterface
        public void storageSet(String appId, String key, String value) {
            appPrefs(appId).edit().putString(key, value).apply();
        }

        @JavascriptInterface
        public void storageRemove(String appId, String key) {
            appPrefs(appId).edit().remove(key).apply();
        }

        @JavascriptInterface
        public String storageKeys(String appId) {
            JSONArray arr = new JSONArray();
            Map<String, ?> all = appPrefs(appId).getAll();
            for (String k : all.keySet()) arr.put(k);
            return arr.toString();
        }

        @JavascriptInterface
        public void storageClear(String appId) {
            appPrefs(appId).edit().clear().apply();
        }

        // --- Hardware Capabilities ---
        @JavascriptInterface
        public boolean setTorch(boolean enabled) {
            try {
                CameraManager cm = (CameraManager) getSystemService(Context.CAMERA_SERVICE);
                if (cm == null) return false;
                for (String id : cm.getCameraIdList()) {
                    Boolean hasFlash = cm.getCameraCharacteristics(id).get(CameraCharacteristics.FLASH_INFO_AVAILABLE);
                    if (Boolean.TRUE.equals(hasFlash)) {
                        cm.setTorchMode(id, enabled);
                        return true;
                    }
                }
            } catch (Exception ignored) {
            }
            return false;
        }

        @JavascriptInterface
        public void vibrate(long ms) {
            try {
                Vibrator v = (Vibrator) getSystemService(Context.VIBRATOR_SERVICE);
                if (v == null) return;
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                    v.vibrate(VibrationEffect.createOneShot(Math.max(10, Math.min(ms, 2000)), VibrationEffect.DEFAULT_AMPLITUDE));
                } else {
                    v.vibrate(Math.max(10, Math.min(ms, 2000)));
                }
            } catch (Exception ignored) {
            }
        }

        @JavascriptInterface
        public void copyText(String text) {
            runOnUiThread(() -> {
                ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (cm != null) cm.setPrimaryClip(ClipData.newPlainText("MAC", text));
            });
        }

        @JavascriptInterface
        public String readText() {
            try {
                ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (cm != null && cm.hasPrimaryClip() && cm.getPrimaryClip().getItemCount() > 0) {
                    CharSequence cs = cm.getPrimaryClip().getItemAt(0).coerceToText(MainActivity.this);
                    return cs != null ? cs.toString() : "";
                }
            } catch (Exception ignored) {
            }
            return "";
        }

        @JavascriptInterface
        public void shareText(String title, String text) {
            Intent i = new Intent(Intent.ACTION_SEND);
            i.setType("text/plain");
            i.putExtra(Intent.EXTRA_SUBJECT, title);
            i.putExtra(Intent.EXTRA_TEXT, text);
            startActivity(Intent.createChooser(i, title));
        }

        @JavascriptInterface
        public void notify(String title, String body) {
            try {
                NotificationCompat.Builder b = new NotificationCompat.Builder(MainActivity.this, NOTIF_CHANNEL)
                        .setSmallIcon(R.mipmap.ic_launcher)
                        .setContentTitle(title)
                        .setContentText(body)
                        .setAutoCancel(true);
                NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
                if (nm != null) nm.notify((int) (System.currentTimeMillis() % 100000), b.build());
            } catch (Exception ignored) {
            }
        }

        @JavascriptInterface
        public void requestPermission(String permName) {
            String perm = null;
            if ("camera".equals(permName)) perm = Manifest.permission.CAMERA;
            else if ("audio".equals(permName)) perm = Manifest.permission.RECORD_AUDIO;
            else if ("location".equals(permName)) perm = Manifest.permission.ACCESS_FINE_LOCATION;
            else if ("notifications".equals(permName) && Build.VERSION.SDK_INT >= 33) perm = Manifest.permission.POST_NOTIFICATIONS;
            if (perm != null && ContextCompat.checkSelfPermission(MainActivity.this, perm) != PackageManager.PERMISSION_GRANTED) {
                ActivityCompat.requestPermissions(MainActivity.this, new String[]{perm}, REQ_JIT_PERM);
            }
        }

        @JavascriptInterface
        public String getLocation() {
            JSONObject o = new JSONObject();
            try {
                if (ContextCompat.checkSelfPermission(MainActivity.this, Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED
                        && ContextCompat.checkSelfPermission(MainActivity.this, Manifest.permission.ACCESS_COARSE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
                    o.put("ok", false);
                    o.put("error", "Konum izni verilmedi");
                    return o.toString();
                }
                LocationManager lm = (LocationManager) getSystemService(LOCATION_SERVICE);
                Location loc = null;
                if (lm != null) {
                    loc = lm.getLastKnownLocation(LocationManager.GPS_PROVIDER);
                    if (loc == null) loc = lm.getLastKnownLocation(LocationManager.NETWORK_PROVIDER);
                }
                if (loc != null) {
                    o.put("ok", true);
                    o.put("lat", loc.getLatitude());
                    o.put("lon", loc.getLongitude());
                    o.put("alt", loc.getAltitude());
                    o.put("speed", loc.getSpeed());
                } else {
                    o.put("ok", false);
                    o.put("error", "Konum sinyali bekleniyor");
                }
            } catch (Exception e) {
                return errObj(e.getMessage()).toString();
            }
            return o.toString();
        }

        @JavascriptInterface
        public String getDeviceInfo() {
            JSONObject o = new JSONObject();
            try {
                Intent bat = registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
                int level = bat != null ? bat.getIntExtra(BatteryManager.EXTRA_LEVEL, -1) : -1;
                int scale = bat != null ? bat.getIntExtra(BatteryManager.EXTRA_SCALE, 100) : 100;
                int pct = level >= 0 ? (level * 100 / Math.max(1, scale)) : -1;
                o.put("platform", "android");
                o.put("sdk", Build.VERSION.SDK_INT);
                o.put("model", Build.MODEL);
                o.put("batteryPct", pct);
                o.put("hostVersion", "1.2.0");
                o.put("torchAvailable", getPackageManager().hasSystemFeature(PackageManager.FEATURE_CAMERA_FLASH));
            } catch (Exception ignored) {
            }
            return o.toString();
        }

        // --- Agent Notes (Per-App Report Notes & Delivery to Antigravity) ---
        @JavascriptInterface
        public String getActiveMiniAppMeta() {
            JSONObject o = new JSONObject();
            String id = activeMiniAppId;
            if (id == null || id.trim().isEmpty()) return o.toString();
            try {
                o.put("id", id);
                File mf = new File(new File(getMiniAppsRoot(), id), "manifest.json");
                if (mf.exists()) {
                    JSONObject m = new JSONObject(readFileUtf8(mf));
                    o.put("number", m.optInt("number", 0));
                    o.put("name", m.optString("name", id));
                    o.put("version", m.optString("version", "1.0.0"));
                    o.put("category", m.optString("category", ""));
                } else {
                    o.put("number", 0);
                    o.put("name", id);
                    o.put("version", "1.0.0");
                    o.put("category", "");
                }
            } catch (Exception ignored) {
            }
            return o.toString();
        }

        private SharedPreferences notesPrefs() {
            return getSharedPreferences(PREFS_NOTES, MODE_PRIVATE);
        }

        @JavascriptInterface
        public String getAgentNotes(String appId) {
            if (appId == null || appId.trim().isEmpty()) return "[]";
            return notesPrefs().getString(appId.trim(), "[]");
        }

        @JavascriptInterface
        public void saveAgentNotes(String appId, String jsonArrayStr) {
            if (appId == null || appId.trim().isEmpty()) return;
            notesPrefs().edit().putString(appId.trim(), jsonArrayStr != null ? jsonArrayStr : "[]").apply();
        }

        @JavascriptInterface
        public String getAllAgentNotes() {
            JSONObject all = new JSONObject();
            try {
                Map<String, ?> map = notesPrefs().getAll();
                for (Map.Entry<String, ?> entry : map.entrySet()) {
                    Object val = entry.getValue();
                    if (val instanceof String) {
                        try {
                            all.put(entry.getKey(), new JSONArray((String) val));
                        } catch (Exception ignored) {
                        }
                    }
                }
            } catch (Exception ignored) {
            }
            return all.toString();
        }

        @JavascriptInterface
        public boolean sendNoteToTelegram(String botUsername, String formattedText) {
            try {
                copyText(formattedText);
                String rawBot = (botUsername != null && !botUsername.trim().isEmpty())
                        ? botUsername.trim()
                        : settingsPrefs.getString("telegramBot", DEFAULT_TG_BOT);
                String cleanBot = rawBot.replaceFirst("^@+", "").trim();
                if (cleanBot.isEmpty()) cleanBot = DEFAULT_TG_BOT;

                String encoded = URLEncoder.encode(formattedText != null ? formattedText : "", "UTF-8")
                        .replace("+", "%20");
                final String tgUri = "tg://resolve?domain=" + cleanBot + "&text=" + encoded;
                final String webUri = "https://t.me/" + cleanBot + "?text=" + encoded;
                final String fallbackText = formattedText != null ? formattedText : "";

                runOnUiThread(() -> {
                    try {
                        Intent tgIntent = new Intent(Intent.ACTION_VIEW, Uri.parse(tgUri));
                        startActivity(tgIntent);
                    } catch (ActivityNotFoundException e1) {
                        try {
                            Intent webIntent = new Intent(Intent.ACTION_VIEW, Uri.parse(webUri));
                            startActivity(webIntent);
                        } catch (Exception e2) {
                            shareText("MACase Ajana Not", fallbackText);
                        }
                    } catch (Exception e) {
                        shareText("MACase Ajana Not", fallbackText);
                    }
                });
                return true;
            } catch (Exception ignored) {
                return false;
            }
        }

        private void notifyJsNoteSubmitted(JSONObject res) {
            String payload = JSONObject.quote(res.toString());
            runOnUiThread(() -> webView.evaluateJavascript(
                    "window.onMacNoteSubmitted && window.onMacNoteSubmitted(JSON.parse(" + payload + "))",
                    null
            ));
        }

        private JSONObject postGitHubIssue(String repo, String pat, String title, String body, @Nullable JSONArray labels) throws Exception {
            URL url = new URL("https://api.github.com/repos/" + repo + "/issues");
            HttpURLConnection conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("POST");
            conn.setConnectTimeout(15000);
            conn.setReadTimeout(25000);
            conn.setDoOutput(true);
            conn.setRequestProperty("User-Agent", "MiniAppCase/1.1");
            conn.setRequestProperty("Authorization", "Bearer " + pat.trim());
            conn.setRequestProperty("Accept", "application/vnd.github+json");
            conn.setRequestProperty("Content-Type", "application/json; charset=utf-8");

            JSONObject req = new JSONObject();
            req.put("title", title);
            req.put("body", body);
            if (labels != null && labels.length() > 0) {
                req.put("labels", labels);
            }

            byte[] bytes = req.toString().getBytes(StandardCharsets.UTF_8);
            try (OutputStream os = conn.getOutputStream()) {
                os.write(bytes);
            }

            int code = conn.getResponseCode();
            InputStream is = (code >= 200 && code < 300) ? conn.getInputStream() : conn.getErrorStream();
            StringBuilder sb = new StringBuilder();
            if (is != null) {
                try (BufferedReader br = new BufferedReader(new InputStreamReader(is, StandardCharsets.UTF_8))) {
                    String line;
                    while ((line = br.readLine()) != null) sb.append(line);
                }
            }
            JSONObject out = new JSONObject();
            out.put("code", code);
            out.put("raw", sb.toString());
            return out;
        }

        @JavascriptInterface
        public void submitNoteToGitHubAsync(String noteId, String appId, String title, String body, String labelsJson) {
            ioPool.execute(() -> {
                JSONObject res = new JSONObject();
                try {
                    res.put("channel", "github");
                    res.put("noteId", noteId);
                    res.put("appId", appId);

                    String repo = settingsPrefs.getString("repo", "Volpe-py/mini-app-case").trim();
                    String pat = settingsPrefs.getString("pat", "").trim();
                    if (pat.isEmpty()) {
                        res.put("ok", false);
                        res.put("error", "GitHub PAT ayarlı değil (Kasa Ayarları'ndan ekleyin)");
                        notifyJsNoteSubmitted(res);
                        return;
                    }

                    JSONArray labels = null;
                    try {
                        if (labelsJson != null && !labelsJson.trim().isEmpty()) {
                            labels = new JSONArray(labelsJson);
                        }
                    } catch (Exception ignored) {
                    }

                    JSONObject resp = postGitHubIssue(repo, pat, title, body, labels);
                    int code = resp.optInt("code", 0);
                    if (code == 422 && labels != null) {
                        resp = postGitHubIssue(repo, pat, title, body, null);
                        code = resp.optInt("code", 0);
                    }

                    if (code >= 200 && code < 300) {
                        JSONObject data = new JSONObject(resp.optString("raw", "{}"));
                        res.put("ok", true);
                        res.put("issueNumber", data.optInt("number", 0));
                        res.put("issueUrl", data.optString("html_url", ""));
                    } else {
                        res.put("ok", false);
                        res.put("error", "GitHub HTTP " + code);
                    }
                } catch (Exception e) {
                    try {
                        res.put("ok", false);
                        res.put("error", e.getMessage() != null ? e.getMessage() : "GitHub gönderim hatası");
                    } catch (Exception ignored) {
                    }
                }
                notifyJsNoteSubmitted(res);
            });
        }

        @JavascriptInterface
        public void submitNoteToWebhookAsync(String noteId, String appId, String payloadJson) {
            ioPool.execute(() -> {
                JSONObject res = new JSONObject();
                try {
                    res.put("channel", "webhook");
                    res.put("noteId", noteId);
                    res.put("appId", appId);

                    String webhookUrl = settingsPrefs.getString("webhookUrl", "").trim();
                    String webhookToken = settingsPrefs.getString("webhookToken", "").trim();
                    if (webhookUrl.isEmpty()) {
                        res.put("ok", false);
                        res.put("error", "Webhook URL ayarlı değil");
                        notifyJsNoteSubmitted(res);
                        return;
                    }

                    HttpURLConnection conn = (HttpURLConnection) new URL(webhookUrl).openConnection();
                    conn.setRequestMethod("POST");
                    conn.setConnectTimeout(15000);
                    conn.setReadTimeout(25000);
                    conn.setDoOutput(true);
                    conn.setRequestProperty("User-Agent", "MiniAppCase/1.1");
                    conn.setRequestProperty("Content-Type", "application/json; charset=utf-8");
                    if (!webhookToken.isEmpty()) {
                        conn.setRequestProperty("Authorization", "Bearer " + webhookToken);
                    }

                    byte[] bytes = (payloadJson != null ? payloadJson : "{}").getBytes(StandardCharsets.UTF_8);
                    try (OutputStream os = conn.getOutputStream()) {
                        os.write(bytes);
                    }

                    int code = conn.getResponseCode();
                    if (code >= 200 && code < 300) {
                        res.put("ok", true);
                        res.put("httpCode", code);
                    } else {
                        res.put("ok", false);
                        res.put("error", "Webhook HTTP " + code);
                    }
                } catch (Exception e) {
                    try {
                        res.put("ok", false);
                        res.put("error", e.getMessage() != null ? e.getMessage() : "Webhook bağlantı hatası");
                    } catch (Exception ignored) {
                    }
                }
                notifyJsNoteSubmitted(res);
            });
        }

        @JavascriptInterface
        public void openExternal(String url) {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
            } catch (Exception ignored) {
            }
        }
    }
}
