/* Mini App Case — Vault Controller (Grid + Split-Row, OTA Sync, Offline .macpkg, Report Sheet & Back Stack) */
(function () {
  const state = {
    settings: { repo: "Volpe-py/mini-app-case", branch: "main", hasPat: false, theme: "dark", viewMode: "split" },
    installed: {}, // id -> manifest
    remote: {}, // id -> registry entry
    category: "Tümü",
    search: "",
    selectedReportId: null,
    settingsOpen: false,
    busyIds: new Set(),
  };

  const $ = (id) => document.getElementById(id);
  const hasNative = () => typeof window.MACBridge !== "undefined";
  let toastTimer = null;

  function toast(msg) {
    const el = $("vaultToast");
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.add("hidden"), 2500);
  }
  window.MACVaultToast = toast;

  function esc(s) {
    return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  function compareVersions(a, b) {
    const pa = String(a || "0").split(".").map((n) => parseInt(n, 10) || 0);
    const pb = String(b || "0").split(".").map((n) => parseInt(n, 10) || 0);
    for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
      if ((pa[i] || 0) !== (pb[i] || 0)) return (pa[i] || 0) - (pb[i] || 0);
    }
    return 0;
  }

  function mergedApps() {
    const ids = new Set([...Object.keys(state.installed), ...Object.keys(state.remote)]);
    const list = [];
    for (const id of ids) {
      const inst = state.installed[id];
      const rem = state.remote[id];
      const meta = { ...(inst || {}), ...(rem || {}) };
      if (inst && !rem) meta.installedVersion = inst.version;
      const isInstalled = !!inst;
      const hasUpdate = !!(inst && rem && (compareVersions(rem.version, inst.version) > 0 || (rem.build || 0) > (inst.build || 0)));
      list.push({
        ...meta,
        id,
        isInstalled,
        hasUpdate,
        installedVersion: inst?.version || null,
        remoteVersion: rem?.version || null,
        package_path: rem?.package_path || null,
        sha256: rem?.sha256 || "",
      });
    }
    list.sort((a, b) => (a.number ?? 999) - (b.number ?? 999) || a.name.localeCompare(b.name));
    return list;
  }

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", state.settings.theme || "dark");
    $("btnViewToggle").textContent = state.settings.viewMode === "grid" ? "☰" : "⊞";
  }

  function renderCategories(apps) {
    const cats = ["Tümü", ...Array.from(new Set(apps.map((a) => a.category).filter(Boolean))).sort()];
    $("categoryStrip").innerHTML = cats
      .map((c) => `<button class="cat-chip ${state.category === c ? "active" : ""}" data-cat="${esc(c)}">${esc(c)}</button>`)
      .join("");
    $("categoryStrip").querySelectorAll("[data-cat]").forEach((btn) => {
      btn.onclick = () => { state.category = btn.dataset.cat; render(); };
    });
  }

  function render() {
    const all = mergedApps();
    const installedCount = all.filter((a) => a.isInstalled).length;
    const updates = all.filter((a) => a.hasUpdate);
    $("vaultSub").textContent = `${installedCount} yüklü · ${all.length} katalog · ${state.settings.repo}`;

    const badge = $("updateBadge");
    if (updates.length > 0) {
      badge.textContent = String(updates.length);
      badge.classList.remove("hidden");
      $("btnUpdateAll").classList.remove("hidden");
      $("btnUpdateAll").textContent = `Tümünü Güncelle (${updates.length})`;
    } else {
      badge.classList.add("hidden");
      $("btnUpdateAll").classList.add("hidden");
    }

    renderCategories(all);

    const q = state.search.trim().toLowerCase();
    const filtered = all.filter((a) => {
      if (state.category !== "Tümü" && a.category !== state.category) return false;
      if (!q) return true;
      const hay = `${a.name} ${a.mythological_meaning} ${a.short_description} ${a.category} ${(a.features || []).join(" ")}`.toLowerCase();
      return hay.includes(q);
    });

    const container = $("appContainer");
    if (!filtered.length) {
      container.className = "split-list";
      container.innerHTML = `<div class="empty">
        <strong>Kasa henüz boş veya eşleşme yok</strong>
        <span>Sağ üstteki <b>↻</b> butonuyla GitHub kataloğunu senkronize et veya <b>+</b> ile yerel <code>.macpkg</code> dosyası kur.</span>
      </div>`;
      return;
    }

    if (state.settings.viewMode === "grid") {
      container.className = "grid-view";
      container.innerHTML = filtered
        .map((a) => {
          const busy = state.busyIds.has(a.id);
          const stCls = a.hasUpdate ? "st-update" : a.isInstalled ? "st-installed" : "st-avail";
          const stTxt = busy ? "Kuruluyor..." : a.hasUpdate ? `v${a.remoteVersion} ↑` : a.isInstalled ? "Yüklü" : "İndir";
          return `<div class="grid-card" data-launch="${esc(a.id)}">
            <button class="grid-info-btn" data-report="${esc(a.id)}" title="Detay & Rapor">i</button>
            <div class="app-svg">${a.icon_svg || ""}</div>
            <div class="app-name">${esc(a.name)}</div>
            <div class="grid-cat">${esc(a.category || "")}</div>
            <span class="status-tag ${stCls}">${esc(stTxt)}</span>
          </div>`;
        })
        .join("");

      container.querySelectorAll("[data-report]").forEach((btn) => {
        btn.onclick = (e) => { e.stopPropagation(); openReport(btn.dataset.report); };
      });
      container.querySelectorAll("[data-launch]").forEach((card) => {
        card.onclick = () => launchOrInstall(card.dataset.launch);
      });
    } else {
      container.className = "split-list";
      container.innerHTML = filtered
        .map((a) => {
          const busy = state.busyIds.has(a.id);
          const stCls = a.hasUpdate ? "st-update" : a.isInstalled ? "st-installed" : "st-avail";
          const stTxt = busy
            ? "İndiriliyor..."
            : a.hasUpdate
              ? `Güncelle v${a.remoteVersion}`
              : a.isInstalled
                ? `Yüklü · v${a.installedVersion}`
                : `İndir · v${a.remoteVersion || a.version}`;
          return `<div class="split-row">
            <div class="split-left" data-launch="${esc(a.id)}">
              <div class="app-svg">${a.icon_svg || ""}</div>
              <div style="min-width:0;">
                <div class="app-name">${String(a.number || 0).padStart(2, "0")}. ${esc(a.name)}</div>
                <span class="status-tag ${stCls}">${esc(stTxt)}</span>
              </div>
            </div>
            <div class="split-right" data-report="${esc(a.id)}">
              <div style="min-width:0;">
                <div class="myth-short">${esc(a.mythological_meaning || a.category)}</div>
                <div class="desc-short">${esc(a.short_description || a.description || "")}</div>
              </div>
              <span class="info-chev">Rapor ›</span>
            </div>
          </div>`;
        })
        .join("");

      container.querySelectorAll("[data-launch]").forEach((el) => {
        el.onclick = () => launchOrInstall(el.dataset.launch);
      });
      container.querySelectorAll("[data-report]").forEach((el) => {
        el.onclick = () => openReport(el.dataset.report);
      });
    }
  }

  function launchOrInstall(appId) {
    const app = mergedApps().find((a) => a.id === appId);
    if (!app) return;
    if (app.isInstalled) {
      if (hasNative()) window.MACBridge.launchMiniApp(appId);
      else toast(`Web önizlemede başlatılıyor: ${app.name}`);
    } else if (app.package_path) {
      installApp(app);
    } else {
      toast("Paket kaynağı bulunamadı");
    }
  }

  function installApp(app) {
    if (!hasNative()) { toast("OTA kurulum Android APK içinde çalışır"); return; }
    if (state.busyIds.has(app.id)) return;
    state.busyIds.add(app.id);
    render();
    toast(`${app.name} indiriliyor...`);
    window.MACBridge.installRemoteAppAsync(app.id, app.package_path, app.sha256 || "");
  }

  function openReport(appId) {
    const app = mergedApps().find((a) => a.id === appId);
    if (!app) return;
    state.selectedReportId = appId;
    $("repIcon").innerHTML = app.icon_svg || "";
    $("repName").textContent = `${String(app.number || 0).padStart(2, "0")}. ${app.name}`;
    $("repMeta").textContent = `${app.category || ""} · ${app.isInstalled ? "Yüklü v" + app.installedVersion : "İndirilebilir v" + (app.remoteVersion || app.version)}`;
    $("repMyth").textContent = app.mythological_meaning || "—";
    $("repDesc").textContent = app.description || app.short_description || "—";
    $("repDna").textContent = app.theme_dna ? `Tasarım DNA: ${app.theme_dna}` : "";
    $("repFeatures").innerHTML = (app.features || []).map((f) => `<li>${esc(f)}</li>`).join("") || "<li>Standart özellikler</li>";
    $("repChangelog").innerHTML = (app.changelog || []).map((c) => `<li>${esc(c)}</li>`).join("") || "<li>v1.0.0 — İlk sürüm</li>";

    const btnP = $("btnRepPrimary");
    if (app.hasUpdate) {
      btnP.textContent = `Güncelle (v${app.remoteVersion})`;
      btnP.onclick = () => { installApp(app); closeReport(); };
    } else if (app.isInstalled) {
      btnP.textContent = "Uygulamayı Başlat";
      btnP.onclick = () => { closeReport(); launchOrInstall(app.id); };
    } else {
      btnP.textContent = `İndir ve Kur (v${app.remoteVersion || app.version})`;
      btnP.onclick = () => { installApp(app); closeReport(); };
    }

    $("btnRepShare").classList.toggle("hidden", !app.isInstalled);
    $("btnRepReset").classList.toggle("hidden", !app.isInstalled);
    $("btnRepRemove").classList.toggle("hidden", !app.isInstalled);

    $("btnRepShare").onclick = () => hasNative() && window.MACBridge.shareAppPackage(app.id);
    $("btnRepReset").onclick = () => {
      if (hasNative()) {
        window.MACBridge.storageClear(app.id);
        toast(`${app.name} yerel verileri sıfırlandı`);
      }
    };
    $("btnRepRemove").onclick = () => {
      if (hasNative() && confirm(`${app.name} kasadan kaldırılsın mı?`)) {
        window.MACBridge.uninstallApp(app.id);
        loadInstalled();
        closeReport();
        toast(`${app.name} kaldırıldı`);
      }
    };

    $("reportBackdrop").classList.add("open");
  }

  function closeReport() {
    state.selectedReportId = null;
    $("reportBackdrop").classList.remove("open");
  }

  function openSettings() {
    state.settingsOpen = true;
    $("setRepo").value = state.settings.repo;
    $("setBranch").value = state.settings.branch;
    $("setPat").value = state.settings.hasPat ? "__KEEP__" : "";
    $("setTheme").value = state.settings.theme;
    if (hasNative()) {
      try {
        const info = JSON.parse(window.MACBridge.getDeviceInfo());
        $("deviceMeta").textContent = `Cihaz: ${info.model} (Android SDK ${info.sdk}) · Pil: %${info.batteryPct} · Ana Kasa v${info.hostVersion}`;
      } catch (_) {}
    }
    $("settingsBackdrop").classList.add("open");
  }

  function closeSettings() {
    state.settingsOpen = false;
    $("settingsBackdrop").classList.remove("open");
  }

  // Native Android Back Button Handler for Vault
  window.MACVaultBack = function () {
    if (state.selectedReportId) { closeReport(); return true; }
    if (state.settingsOpen) { closeSettings(); return true; }
    if (state.search) { state.search = ""; $("searchInput").value = ""; render(); return true; }
    if (state.category !== "Tümü") { state.category = "Tümü"; render(); return true; }
    return false;
  };

  window.onMacRegistryLoaded = function (res) {
    if (!res.ok) {
      toast(`Katalog hatası: ${res.error}`);
      return;
    }
    state.remote = {};
    for (const a of (res.data.apps || [])) {
      state.remote[a.id] = a;
    }
    render();
    toast(`Katalog güncellendi (${Object.keys(state.remote).length} modül)`);
  };

  window.onMacPackageInstalled = function (res) {
    if (res.id) state.busyIds.delete(res.id);
    if (!res.ok) {
      toast(res.error || "Kurulum başarısız");
      render();
      return;
    }
    loadInstalled();
    toast(`✓ ${res.name} v${res.version} kuruldu!`);
  };

  function loadInstalled() {
    state.installed = {};
    if (hasNative()) {
      try {
        const list = JSON.parse(window.MACBridge.listInstalledApps());
        for (const m of list) state.installed[m.id] = m;
      } catch (_) {}
    }
    render();
  }

  function syncRemote() {
    if (hasNative()) {
      toast("GitHub kataloğu kontrol ediliyor...");
      window.MACBridge.fetchRemoteRegistryAsync();
    } else {
      fetch("../../../../../registry.json")
        .then((r) => r.json())
        .then((data) => window.onMacRegistryLoaded({ ok: true, data }))
        .catch(() => toast("Yerel web önizleme modu"));
    }
  }

  // --- Wire UI Controls ---
  $("btnSync").onclick = syncRemote;
  $("btnImport").onclick = () => hasNative() ? window.MACBridge.pickLocalPackage() : toast("Dosyadan kurulum APK içinde aktiftir");
  $("btnViewToggle").onclick = () => {
    state.settings.viewMode = state.settings.viewMode === "grid" ? "split" : "grid";
    applyTheme();
    if (hasNative()) window.MACBridge.saveSettings(JSON.stringify({ viewMode: state.settings.viewMode }));
    render();
  };
  $("btnSettings").onclick = openSettings;
  $("btnCloseSettings").onclick = closeSettings;
  $("settingsBackdrop").onclick = (e) => { if (e.target.id === "settingsBackdrop") closeSettings(); };
  $("btnCloseReport").onclick = closeReport;
  $("reportBackdrop").onclick = (e) => { if (e.target.id === "reportBackdrop") closeReport(); };

  $("searchInput").oninput = (e) => { state.search = e.target.value; render(); };

  $("btnUpdateAll").onclick = () => {
    const updates = mergedApps().filter((a) => a.hasUpdate && a.package_path);
    updates.forEach((a) => installApp(a));
  };

  $("settingsForm").onsubmit = (e) => {
    e.preventDefault();
    state.settings.repo = $("setRepo").value.trim() || "Volpe-py/mini-app-case";
    state.settings.branch = $("setBranch").value.trim() || "main";
    state.settings.theme = $("setTheme").value;
    const patVal = $("setPat").value.trim();
    if (patVal !== "__KEEP__") state.settings.hasPat = !!patVal;
    applyTheme();
    if (hasNative()) {
      window.MACBridge.saveSettings(JSON.stringify({
        repo: state.settings.repo,
        branch: state.settings.branch,
        pat: patVal,
        theme: state.settings.theme,
      }));
    }
    closeSettings();
    syncRemote();
  };

  // --- Boot ---
  if (hasNative()) {
    try {
      state.settings = { ...state.settings, ...JSON.parse(window.MACBridge.getSettings()) };
    } catch (_) {}
  }
  applyTheme();
  loadInstalled();
  syncRemote();
})();
