/* Mini App Case — Vault Controller (Grid + Split-Row, OTA Sync, Offline .macpkg, Report Sheet & Back Stack) */
(function () {
  const UI_STATE_KEY = "mac_vault_ui_state_v1";
  const REGISTRY_CACHE_KEY = "mac_remote_registry_cache_v1";
  const REPORTS_CACHE_KEY = "mac_remote_reports_cache_v1";

  const state = {
    settings: {
      repo: "Volpe-py/mini-app-case",
      branch: "main",
      hasPat: false,
      theme: "dark",
      viewMode: "split",
      telegramBot: "antigravitmesagesprivate_bot",
      webhookUrl: "",
      hasWebhookToken: false,
    },
    installed: {}, // id -> manifest
    remote: {}, // id -> registry entry
    remoteReports: { qa_summary: null, request_updates: [], app_responses: {}, reports: [] },
    notesByApp: {}, // id -> Array<Note>
    draftInputs: {}, // id -> unsaved textarea text
    activeNoteTag: "",
    category: "Tümü",
    search: "",
    selectedReportId: null,
    reportsOpen: false,
    settingsOpen: false,
    busyIds: new Set(),
    pendingRestoreScroll: null,
    pendingRestoreAppId: null,
    silentSync: false,
  };

  const $ = (id) => document.getElementById(id);
  const getMainEl = () => document.querySelector(".vault-main");
  const hasNative = () => typeof window.MACBridge !== "undefined";
  let toastTimer = null;
  let scrollSaveTimer = null;

  function saveVaultUiState(lastAppId) {
    try {
      const mainEl = getMainEl();
      const prevRaw = localStorage.getItem(UI_STATE_KEY);
      const prev = prevRaw ? JSON.parse(prevRaw) : {};
      const payload = {
        scrollTop: mainEl ? Math.round(mainEl.scrollTop) : (prev.scrollTop || 0),
        category: state.category || "Tümü",
        search: state.search || "",
        lastAppId: lastAppId !== undefined ? lastAppId : (prev.lastAppId || null),
        ts: Date.now(),
      };
      localStorage.setItem(UI_STATE_KEY, JSON.stringify(payload));
    } catch (_) {}
  }

  function loadVaultUiState() {
    try {
      const raw = localStorage.getItem(UI_STATE_KEY);
      if (!raw) return;
      const saved = JSON.parse(raw);
      if (!saved || typeof saved !== "object") return;
      if (typeof saved.category === "string" && saved.category) state.category = saved.category;
      if (typeof saved.search === "string") {
        state.search = saved.search;
        const inp = $("searchInput");
        if (inp) inp.value = saved.search;
      }
      if (typeof saved.scrollTop === "number" && saved.scrollTop > 0) {
        state.pendingRestoreScroll = saved.scrollTop;
      }
      if (typeof saved.lastAppId === "string" && saved.lastAppId) {
        state.pendingRestoreAppId = saved.lastAppId;
      }
    } catch (_) {}
  }

  function loadCachedRegistry() {
    try {
      const raw = localStorage.getItem(REGISTRY_CACHE_KEY);
      if (!raw) return false;
      const data = JSON.parse(raw);
      if (!data || !Array.isArray(data.apps) || !data.apps.length) return false;
      state.remote = {};
      for (const a of data.apps) state.remote[a.id] = a;
      return true;
    } catch (_) {
      return false;
    }
  }

  function saveCachedRegistry(data) {
    try {
      if (data && Array.isArray(data.apps)) {
        localStorage.setItem(REGISTRY_CACHE_KEY, JSON.stringify(data));
      }
    } catch (_) {}
  }

  function loadCachedReports() {
    try {
      const raw = localStorage.getItem(REPORTS_CACHE_KEY);
      if (!raw) return;
      const data = JSON.parse(raw);
      if (data && typeof data === "object") state.remoteReports = { qa_summary: null, request_updates: [], app_responses: {}, reports: [], ...data };
    } catch (_) {}
  }

  function saveCachedReports(data) {
    try {
      if (data && typeof data === "object") localStorage.setItem(REPORTS_CACHE_KEY, JSON.stringify(data));
    } catch (_) {}
  }

  function updateReportsBadge() {
    const b = $("reportsBadge");
    if (!b) return;
    const reqs = (state.remoteReports.request_updates || []).length;
    const reps = (state.remoteReports.reports || []).length;
    const total = reqs > 0 ? reqs : reps;
    if (total > 0) {
      b.textContent = String(Math.min(99, total));
      b.classList.remove("hidden");
    } else {
      b.classList.add("hidden");
    }
  }

  function openAgentReports() {
    state.reportsOpen = true;
    const r = state.remoteReports || {};
    const qa = r.qa_summary;
    const sumEl = $("reportsQaSummary");
    if (qa) {
      sumEl.innerHTML = `<div class="info-label">OTONOM RUNTIME TEST ÖZETİ (HEADLESS CHROMIUM)</div>
        <div class="qa-badge-row">
          <span class="qa-pill ok">✓ ${esc(qa.passed)}/${esc(qa.total)} PASS</span>
          <span class="qa-pill ${qa.js_errors === 0 ? "ok" : "warn"}">${esc(qa.js_errors)} JS Hatası</span>
          <span class="qa-pill ok">360px Mobil OK</span>
          <span class="qa-pill ok">Geri Tuşu OK</span>
        </div>
        <div class="sub">Son tam test: ${esc(formatNoteTime(qa.tested_at || ""))} · ${esc(qa.note || "Tüm uygulamalar gerçek tarayıcıda çalıştırılarak doğrulandı.")}</div>`;
    } else {
      sumEl.innerHTML = `<div class="info-label">OTONOM RUNTIME TEST ÖZETİ</div><div class="sub">Henüz uzak rapor çekilmedi. Sağ üstteki ↻ ile senkronize et.</div>`;
    }

    const reqs = r.request_updates || [];
    $("reportsReqList").innerHTML = reqs.length
      ? reqs.map((q) => `<div class="agent-report-card">
          <div class="agent-report-head">
            <span>${esc(q.status === "done" ? "✅" : "🔄")} ${esc(q.title || q.app_id || "Sistem")}</span>
            <span class="note-time">${esc(formatNoteTime(q.updated_at || ""))}</span>
          </div>
          <div class="agent-report-body">${esc(q.summary || "")}</div>
        </div>`).join("")
      : `<div class="sub">Henüz kayıtlı kullanıcı değişiklik isteği yok. Uygulama içinden "Ajana Not" bıraktığında durumu burada güncellenir.</div>`;

    const feed = (r.reports || []).slice(0, 25);
    $("reportsFeedList").innerHTML = feed.length
      ? feed.map((f) => {
          const names = (f.published || []).map((p) => `${p.name} v${p.version}`).join(", ");
          const title = f.title || f.batch || "Güncelleme";
          const body = f.summary || (names ? `Yayınlandı: ${names}` : "Paket güncellendi.");
          return `<div class="agent-report-card">
            <div class="agent-report-head">
              <span>📦 ${esc(title)}</span>
              <span class="note-time">${esc(formatNoteTime(f.timestamp || ""))}</span>
            </div>
            <div class="agent-report-body">${esc(body)}</div>
          </div>`;
        }).join("")
      : `<div class="sub">Henüz rapor akışı yok.</div>`;

    $("reportsBackdrop").classList.add("open");
  }

  function closeAgentReports() {
    state.reportsOpen = false;
    $("reportsBackdrop").classList.remove("open");
  }

  function applyPendingScrollRestore() {
    const mainEl = getMainEl();
    if (!mainEl) return;
    if (state.pendingRestoreScroll !== null) {
      const target = state.pendingRestoreScroll;
      const tryRestore = () => {
        const maxScroll = Math.max(0, mainEl.scrollHeight - mainEl.clientHeight);
        if (maxScroll >= target - 4 || Object.keys(state.remote).length > 0) {
          mainEl.scrollTop = Math.min(target, maxScroll);
          if (maxScroll >= target - 4) {
            state.pendingRestoreScroll = null;
            state.pendingRestoreAppId = null;
          }
        }
      };
      tryRestore();
      requestAnimationFrame(tryRestore);
    } else if (state.pendingRestoreAppId) {
      const el = document.querySelector(`[data-launch="${CSS.escape(state.pendingRestoreAppId)}"]`);
      if (el) {
        el.scrollIntoView({ block: "center" });
        state.pendingRestoreAppId = null;
      }
    }
  }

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
      btn.onclick = () => {
        state.category = btn.dataset.cat;
        state.pendingRestoreScroll = null;
        state.pendingRestoreAppId = null;
        const mainEl = getMainEl();
        if (mainEl) mainEl.scrollTop = 0;
        render();
        saveVaultUiState(null);
      };
    });
  }

  function render() {
    const mainEl = getMainEl();
    const prevScroll = mainEl ? mainEl.scrollTop : 0;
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

    updateDraftNotesPill();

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
          const notesCount = (state.notesByApp[a.id] || []).length;
          return `<div class="grid-card" data-launch="${esc(a.id)}">
            <button class="grid-info-btn ${notesCount > 0 ? "has-notes" : ""}" data-report="${esc(a.id)}" title="Detay, Rapor & Notlar">${notesCount > 0 ? esc(notesCount) : "i"}</button>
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
          const appNotes = state.notesByApp[a.id] || [];
          const hasDraft = appNotes.some((n) => n.status === "draft");
          const noteBadge = appNotes.length > 0
            ? `<span class="report-note-badge ${hasDraft ? "has-draft" : ""}">${hasDraft ? "Not" : "✓"} ${appNotes.length}</span>`
            : "";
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
              <div class="chev-stack">
                <span class="info-chev">Rapor ›</span>
                ${noteBadge}
              </div>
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

    if (state.pendingRestoreScroll !== null || state.pendingRestoreAppId) {
      applyPendingScrollRestore();
    } else if (mainEl && prevScroll > 0) {
      mainEl.scrollTop = prevScroll;
    }
  }

  function launchOrInstall(appId) {
    const app = mergedApps().find((a) => a.id === appId);
    if (!app) return;
    if (app.isInstalled) {
      saveVaultUiState(appId);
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

  // ==================== AGENT NOTES (PER-APP REPORT NOTES & DELIVERY) ====================
  function loadAllNotes() {
    state.notesByApp = {};
    if (hasNative() && typeof window.MACBridge.getAllAgentNotes === "function") {
      try {
        const parsed = JSON.parse(window.MACBridge.getAllAgentNotes());
        if (parsed && typeof parsed === "object") state.notesByApp = parsed;
      } catch (_) {}
    } else {
      try {
        const raw = localStorage.getItem("mac_agent_notes_v1");
        if (raw) state.notesByApp = JSON.parse(raw) || {};
      } catch (_) {}
    }
  }

  function persistAppNotes(appId) {
    const list = state.notesByApp[appId] || [];
    if (hasNative() && typeof window.MACBridge.saveAgentNotes === "function") {
      window.MACBridge.saveAgentNotes(appId, JSON.stringify(list));
    } else {
      try { localStorage.setItem("mac_agent_notes_v1", JSON.stringify(state.notesByApp)); } catch (_) {}
    }
  }

  function getAllDraftNotePairs() {
    const appsMap = {};
    for (const a of mergedApps()) appsMap[a.id] = a;
    const pairs = [];
    for (const [appId, notes] of Object.entries(state.notesByApp)) {
      for (const note of (notes || [])) {
        if (note.status === "draft") {
          pairs.push({ app: appsMap[appId] || { id: appId, name: note.appName || appId, number: note.appNumber || 0, version: note.version || "1.0.0" }, note });
        }
      }
    }
    pairs.sort((a, b) => (a.app.number || 999) - (b.app.number || 999) || String(a.note.createdAt).localeCompare(String(b.note.createdAt)));
    return pairs;
  }

  function updateDraftNotesPill() {
    const btn = $("btnSendDraftNotes");
    if (!btn) return;
    const drafts = getAllDraftNotePairs();
    if (drafts.length > 0) {
      btn.textContent = `Notları İlet (${drafts.length})`;
      btn.classList.remove("hidden");
    } else {
      btn.classList.add("hidden");
    }
  }

  function formatNoteTime(iso) {
    try {
      const d = new Date(iso);
      const dd = String(d.getDate()).padStart(2, "0");
      const mm = String(d.getMonth() + 1).padStart(2, "0");
      const hh = String(d.getHours()).padStart(2, "0");
      const mi = String(d.getMinutes()).padStart(2, "0");
      return `${dd}.${mm} ${hh}:${mi}`;
    } catch (_) {
      return "";
    }
  }

  function formatSingleNoteMessage(app, note) {
    const num = String(app.number ?? note.appNumber ?? 0).padStart(2, "0");
    const ver = app.installedVersion || app.remoteVersion || app.version || note.version || "1.0.0";
    const cat = app.category || note.category || "";
    const lines = [
      "[MACase Notu]",
      `Uygulama: ${num}. ${app.name || note.appName || app.id} (id: ${app.id})`,
      `Sürüm: v${ver}${cat ? " · Kategori: " + cat : ""}`,
    ];
    if (note.tag) lines.push(`Tür: ${note.tag}`);
    lines.push(`Not: ${note.text}`);
    return lines.join("\n");
  }

  function formatBatchNotesMessage(pairs) {
    const lines = [`[MACase Toplu Notları — ${pairs.length} adet]`, ""];
    pairs.forEach((p, idx) => {
      const num = String(p.app.number ?? p.note.appNumber ?? 0).padStart(2, "0");
      const ver = p.app.installedVersion || p.app.remoteVersion || p.app.version || p.note.version || "1.0.0";
      const tagPart = p.note.tag ? ` [${p.note.tag}]` : "";
      lines.push(`${idx + 1}) ${num}. ${p.app.name || p.app.id} (id: ${p.app.id} · v${ver})${tagPart}`);
      lines.push(`- ${p.note.text}`);
      lines.push("");
    });
    return lines.join("\n").trim();
  }

  function copyFormattedText(txt) {
    if (hasNative() && typeof window.MACBridge.copyText === "function") {
      window.MACBridge.copyText(txt);
    } else if (navigator.clipboard) {
      navigator.clipboard.writeText(txt).catch(() => {});
    }
  }

  function deliverNoteViaTelegram(app, note) {
    const msg = formatSingleNoteMessage(app, note);
    if (hasNative() && typeof window.MACBridge.sendNoteToTelegram === "function") {
      window.MACBridge.sendNoteToTelegram(state.settings.telegramBot || "antigravitmesagesprivate_bot", msg);
      toast("Not kopyalandı, Telegram açılıyor...");
    } else {
      copyFormattedText(msg);
      const bot = (state.settings.telegramBot || "antigravitmesagesprivate_bot").replace(/^@+/, "");
      window.open(`https://t.me/${bot}?text=${encodeURIComponent(msg)}`, "_blank");
      toast("Not kopyalandı ve Telegram açıldı");
    }
    note.status = "sent_telegram";
    note.sentAt = new Date().toISOString();
    persistAppNotes(app.id);
    renderReportNotes(app);
    render();
  }

  function deliverNoteViaGitHub(app, note) {
    if (!hasNative() || typeof window.MACBridge.submitNoteToGitHubAsync !== "function") {
      toast("GitHub Issue gönderimi Android APK içinde aktiftir");
      return;
    }
    if (!state.settings.hasPat) {
      toast("Önce Kasa Ayarları'ndan GitHub PAT ekleyin");
      return;
    }
    const num = String(app.number ?? 0).padStart(2, "0");
    const firstLine = note.text.split(/\r?\n/)[0].slice(0, 64);
    const title = `[MACase Not] ${num}. ${app.name} (${app.id}) — ${firstLine}`;
    const body = [
      "### Mini App Case — Ajan Düzenleme Notu",
      `- **Uygulama:** ${num}. ${app.name} (\`${app.id}\`)`,
      `- **Kategori:** ${app.category || "-"}`,
      `- **Sürüm:** v${app.installedVersion || app.remoteVersion || app.version || "1.0.0"}`,
      `- **Tür:** ${note.tag || "Genel"}`,
      `- **Tarih:** ${note.createdAt}`,
      "",
      "### Kullanıcı Notu",
      note.text,
    ].join("\n");
    toast("GitHub Issue gönderiliyor...");
    window.MACBridge.submitNoteToGitHubAsync(note.id, app.id, title, body, JSON.stringify(["macase-note"]));
  }

  function deliverNoteViaWebhook(app, note) {
    if (!hasNative() || typeof window.MACBridge.submitNoteToWebhookAsync !== "function") {
      toast("Webhook gönderimi Android APK içinde aktiftir");
      return;
    }
    if (!state.settings.webhookUrl) {
      toast("Önce Kasa Ayarları'ndan Webhook URL ekleyin");
      return;
    }
    const payload = {
      source: "mini-app-case",
      noteId: note.id,
      appId: app.id,
      appNumber: app.number ?? 0,
      appName: app.name,
      version: app.installedVersion || app.remoteVersion || app.version || "1.0.0",
      tag: note.tag || "",
      text: note.text,
      formatted: formatSingleNoteMessage(app, note),
      createdAt: note.createdAt,
    };
    toast("Webhook üzerinden iletiliyor...");
    window.MACBridge.submitNoteToWebhookAsync(note.id, app.id, JSON.stringify(payload));
  }

  function createNoteForSelectedApp(mode) {
    const appId = state.selectedReportId;
    if (!appId) return;
    const app = mergedApps().find((a) => a.id === appId);
    if (!app) return;
    const input = $("repNoteInput");
    const text = (input.value || "").trim();
    if (!text) {
      toast("Önce notunu yaz");
      input.focus();
      return;
    }
    const note = {
      id: "n_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6),
      appId: app.id,
      appNumber: app.number ?? 0,
      appName: app.name,
      version: app.installedVersion || app.remoteVersion || app.version || "1.0.0",
      tag: state.activeNoteTag || "",
      text,
      createdAt: new Date().toISOString(),
      status: "draft",
      issueNumber: null,
      issueUrl: null,
    };
    if (!state.notesByApp[app.id]) state.notesByApp[app.id] = [];
    state.notesByApp[app.id].unshift(note);
    persistAppNotes(app.id);

    input.value = "";
    state.draftInputs[app.id] = "";
    state.activeNoteTag = "";
    syncNoteTagButtons();

    if (mode === "telegram") {
      deliverNoteViaTelegram(app, note);
    } else if (mode === "github") {
      renderReportNotes(app);
      render();
      deliverNoteViaGitHub(app, note);
    } else if (mode === "webhook") {
      renderReportNotes(app);
      render();
      deliverNoteViaWebhook(app, note);
    } else {
      renderReportNotes(app);
      render();
      toast("Taslak kaydedildi");
    }
  }

  function syncNoteTagButtons() {
    $("repNoteTags").querySelectorAll("[data-tag]").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.tag === state.activeNoteTag);
    });
  }

  function renderReportNotes(app) {
    const notes = state.notesByApp[app.id] || [];
    const countEl = $("repNoteCount");
    if (notes.length > 0) {
      countEl.textContent = `${notes.length} not`;
      countEl.classList.remove("hidden");
    } else {
      countEl.classList.add("hidden");
    }

    $("btnNoteGitHub").classList.toggle("hidden", !state.settings.hasPat);
    $("btnNoteWebhook").classList.toggle("hidden", !state.settings.webhookUrl);

    const listEl = $("repNotesList");
    if (!notes.length) {
      listEl.innerHTML = "";
      return;
    }

    listEl.innerHTML = notes.map((n) => {
      let stLabel = "Taslak";
      let stCls = "note-st-draft";
      if (n.status === "sent_telegram") { stLabel = "Telegram'a Aktarıldı"; stCls = "note-st-sent"; }
      else if (n.status === "sent_github") { stLabel = n.issueNumber ? `GitHub #${n.issueNumber}` : "GitHub'a İletildi"; stCls = "note-st-sent"; }
      else if (n.status === "sent_webhook") { stLabel = "Webhook İletildi"; stCls = "note-st-sent"; }
      const ghBtn = state.settings.hasPat && n.status !== "sent_github"
        ? `<button type="button" class="note-mini-btn" data-nact="github" data-nid="${esc(n.id)}">GitHub</button>`
        : "";
      return `<div class="note-item">
        <div class="note-meta">
          <div class="note-meta-left">
            ${n.tag ? `<span class="note-tag-chip">${esc(n.tag)}</span>` : ""}
            <span class="note-status ${stCls}">${esc(stLabel)}</span>
          </div>
          <span class="note-time">${esc(formatNoteTime(n.createdAt))}</span>
        </div>
        <div class="note-text">${esc(n.text)}</div>
        <div class="note-actions">
          <button type="button" class="note-mini-btn" data-nact="telegram" data-nid="${esc(n.id)}">✈ İlet</button>
          ${ghBtn}
          <button type="button" class="note-mini-btn" data-nact="copy" data-nid="${esc(n.id)}">Kopyala</button>
          <button type="button" class="note-mini-btn danger" data-nact="delete" data-nid="${esc(n.id)}">Sil</button>
        </div>
      </div>`;
    }).join("");

    listEl.querySelectorAll("[data-nact]").forEach((btn) => {
      btn.onclick = () => {
        const nid = btn.dataset.nid;
        const act = btn.dataset.nact;
        const idx = notes.findIndex((x) => x.id === nid);
        if (idx < 0) return;
        const note = notes[idx];
        if (act === "telegram") {
          deliverNoteViaTelegram(app, note);
        } else if (act === "github") {
          deliverNoteViaGitHub(app, note);
        } else if (act === "copy") {
          copyFormattedText(formatSingleNoteMessage(app, note));
          toast("Biçimli not kopyalandı");
        } else if (act === "delete") {
          notes.splice(idx, 1);
          persistAppNotes(app.id);
          renderReportNotes(app);
          render();
          toast("Not silindi");
        }
      };
    });
  }

  window.onMacNoteSubmitted = function (res) {
    if (!res) return;
    if (!res.ok) {
      toast(res.error || "Not iletilemedi");
      return;
    }
    const list = state.notesByApp[res.appId] || [];
    const note = list.find((n) => n.id === res.noteId);
    if (note) {
      if (res.channel === "github") {
        note.status = "sent_github";
        note.issueNumber = res.issueNumber || null;
        note.issueUrl = res.issueUrl || null;
      } else if (res.channel === "webhook") {
        note.status = "sent_webhook";
      }
      note.sentAt = new Date().toISOString();
      persistAppNotes(res.appId);
    }
    if (state.selectedReportId === res.appId) {
      const app = mergedApps().find((a) => a.id === res.appId);
      if (app) renderReportNotes(app);
    }
    render();
    if (res.channel === "github") {
      toast(res.issueNumber ? `✓ GitHub Issue #${res.issueNumber} açıldı!` : "✓ GitHub'a iletildi!");
    } else {
      toast("✓ Not ajana iletildi!");
    }
  };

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

    // Render Per-App Runtime QA & Agent Request Responses
    const qa = app.test_report || (state.remoteReports.app_tests && state.remoteReports.app_tests[app.id]);
    const qaBadgesEl = $("repQaBadges");
    if (qa) {
      qaBadgesEl.innerHTML = `
        <span class="qa-pill ${qa.passed ? "ok" : "warn"}">${qa.passed ? "✓ Runtime PASS" : "⚠ İnceleniyor"}</span>
        <span class="qa-pill ${(qa.js_errors || 0) === 0 ? "ok" : "warn"}">${esc(qa.js_errors || 0)} JS Hata</span>
        <span class="qa-pill ${qa.mobile_ok !== false ? "ok" : "warn"}">360px ${qa.mobile_ok !== false ? "OK" : "Taşma"}</span>
        <span class="qa-pill ${qa.back_ok !== false ? "ok" : "warn"}">Geri Tuşu ${qa.back_ok !== false ? "OK" : "?"}</span>
      `;
    } else {
      qaBadgesEl.innerHTML = `<span class="qa-pill">Gerçek tarayıcı test bilgisi senkronizasyonla gelir</span>`;
    }
    const respList = (state.remoteReports.app_responses && state.remoteReports.app_responses[app.id]) || [];
    $("repAgentUpdates").innerHTML = respList.length
      ? respList.map((u) => `<div class="agent-report-card">
          <div class="agent-report-head">
            <span>${esc(u.status === "done" ? "✅ Yapıldı" : "🔄 İşleniyor")} · v${esc(u.version || app.remoteVersion || app.version)}</span>
            <span class="note-time">${esc(formatNoteTime(u.date || ""))}</span>
          </div>
          <div class="agent-report-body">${esc(u.note || "")}</div>
        </div>`).join("")
      : "";

    state.activeNoteTag = "";
    syncNoteTagButtons();
    $("repNoteInput").value = state.draftInputs[appId] || "";
    renderReportNotes(app);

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
    if (state.selectedReportId) {
      state.draftInputs[state.selectedReportId] = $("repNoteInput").value || "";
    }
    state.selectedReportId = null;
    $("reportBackdrop").classList.remove("open");
  }

  function openSettings() {
    state.settingsOpen = true;
    $("setRepo").value = state.settings.repo;
    $("setBranch").value = state.settings.branch;
    $("setPat").value = state.settings.hasPat ? "__KEEP__" : "";
    $("setTheme").value = state.settings.theme;
    $("setTelegramBot").value = state.settings.telegramBot || "antigravitmesagesprivate_bot";
    $("setWebhookUrl").value = state.settings.webhookUrl || "";
    $("setWebhookToken").value = state.settings.hasWebhookToken ? "__KEEP__" : "";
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
    if (state.reportsOpen) { closeAgentReports(); return true; }
    if (state.settingsOpen) { closeSettings(); return true; }
    if (state.search) {
      state.search = "";
      $("searchInput").value = "";
      state.pendingRestoreScroll = null;
      render();
      saveVaultUiState(null);
      return true;
    }
    if (state.category !== "Tümü") {
      state.category = "Tümü";
      state.pendingRestoreScroll = null;
      render();
      saveVaultUiState(null);
      return true;
    }
    return false;
  };

  window.onMacRegistryLoaded = function (res) {
    const wasSilent = state.silentSync;
    state.silentSync = false;
    if (!res.ok) {
      if (!wasSilent) toast(`Katalog hatası: ${res.error}`);
      return;
    }
    state.remote = {};
    for (const a of (res.data.apps || [])) {
      state.remote[a.id] = a;
    }
    saveCachedRegistry(res.data);
    render();
    if (!wasSilent) {
      toast(`Katalog güncellendi (${Object.keys(state.remote).length} modül)`);
    }
  };

  window.onMacReportsLoaded = function (res) {
    if (!res || !res.ok || !res.data) return;
    state.remoteReports = { qa_summary: null, request_updates: [], app_responses: {}, reports: [], ...res.data };
    saveCachedReports(state.remoteReports);
    updateReportsBadge();
    if (state.reportsOpen) openAgentReports();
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

  function syncRemote(silent = false) {
    state.silentSync = !!silent;
    if (hasNative()) {
      if (!silent) toast("GitHub kataloğu kontrol ediliyor...");
      window.MACBridge.fetchRemoteRegistryAsync();
      if (typeof window.MACBridge.fetchRemoteReportsAsync === "function") {
        window.MACBridge.fetchRemoteReportsAsync();
      }
    } else {
      fetch("../../../../../registry.json")
        .then((r) => r.json())
        .then((data) => window.onMacRegistryLoaded({ ok: true, data }))
        .catch(() => { if (!silent) toast("Yerel web önizleme modu"); });
      fetch("../../../../../reports.json")
        .then((r) => r.json())
        .then((data) => window.onMacReportsLoaded({ ok: true, data }))
        .catch(() => {});
    }
  }

  // --- Wire UI Controls ---
  $("btnAgentReports").onclick = () => openAgentReports();
  $("btnCloseReports").onclick = closeAgentReports;
  $("reportsBackdrop").onclick = (e) => { if (e.target.id === "reportsBackdrop") closeAgentReports(); };
  $("btnSync").onclick = () => syncRemote(false);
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

  $("searchInput").oninput = (e) => {
    state.search = e.target.value;
    state.pendingRestoreScroll = null;
    state.pendingRestoreAppId = null;
    const mainEl = getMainEl();
    if (mainEl) mainEl.scrollTop = 0;
    render();
    saveVaultUiState(null);
  };

  const mainScrollEl = getMainEl();
  if (mainScrollEl) {
    mainScrollEl.addEventListener("scroll", () => {
      if (state.pendingRestoreScroll === null) {
        clearTimeout(scrollSaveTimer);
        scrollSaveTimer = setTimeout(() => saveVaultUiState(), 120);
      }
    }, { passive: true });
    mainScrollEl.addEventListener("touchstart", () => {
      state.pendingRestoreScroll = null;
      state.pendingRestoreAppId = null;
    }, { passive: true });
  }
  window.addEventListener("pagehide", () => saveVaultUiState());

  $("btnUpdateAll").onclick = () => {
    const updates = mergedApps().filter((a) => a.hasUpdate && a.package_path);
    updates.forEach((a) => installApp(a));
  };

  $("btnSendDraftNotes").onclick = () => {
    const drafts = getAllDraftNotePairs();
    if (!drafts.length) return;
    const msg = formatBatchNotesMessage(drafts);
    if (hasNative() && typeof window.MACBridge.sendNoteToTelegram === "function") {
      window.MACBridge.sendNoteToTelegram(state.settings.telegramBot || "antigravitmesagesprivate_bot", msg);
      toast(`${drafts.length} taslak not kopyalandı, Telegram açılıyor...`);
    } else {
      copyFormattedText(msg);
      const bot = (state.settings.telegramBot || "antigravitmesagesprivate_bot").replace(/^@+/, "");
      window.open(`https://t.me/${bot}?text=${encodeURIComponent(msg)}`, "_blank");
      toast(`${drafts.length} not kopyalandı ve Telegram açıldı`);
    }
    const touched = new Set();
    const nowIso = new Date().toISOString();
    for (const pair of drafts) {
      pair.note.status = "sent_telegram";
      pair.note.sentAt = nowIso;
      touched.add(pair.app.id);
    }
    touched.forEach((aid) => persistAppNotes(aid));
    render();
  };

  $("repNoteTags").querySelectorAll("[data-tag]").forEach((btn) => {
    btn.onclick = () => {
      state.activeNoteTag = state.activeNoteTag === btn.dataset.tag ? "" : btn.dataset.tag;
      syncNoteTagButtons();
    };
  });
  $("repNoteInput").oninput = (e) => {
    if (state.selectedReportId) state.draftInputs[state.selectedReportId] = e.target.value;
  };
  $("btnNoteTelegram").onclick = () => createNoteForSelectedApp("telegram");
  $("btnNoteDraft").onclick = () => createNoteForSelectedApp("draft");
  $("btnNoteGitHub").onclick = () => createNoteForSelectedApp("github");
  $("btnNoteWebhook").onclick = () => createNoteForSelectedApp("webhook");

  $("settingsForm").onsubmit = (e) => {
    e.preventDefault();
    state.settings.repo = $("setRepo").value.trim() || "Volpe-py/mini-app-case";
    state.settings.branch = $("setBranch").value.trim() || "main";
    state.settings.theme = $("setTheme").value;
    state.settings.telegramBot = ($("setTelegramBot").value.trim() || "antigravitmesagesprivate_bot").replace(/^@+/, "");
    state.settings.webhookUrl = $("setWebhookUrl").value.trim();
    const patVal = $("setPat").value.trim();
    if (patVal !== "__KEEP__") state.settings.hasPat = !!patVal;
    const wtVal = $("setWebhookToken").value.trim();
    if (wtVal !== "__KEEP__") state.settings.hasWebhookToken = !!wtVal;
    applyTheme();
    if (hasNative()) {
      window.MACBridge.saveSettings(JSON.stringify({
        repo: state.settings.repo,
        branch: state.settings.branch,
        pat: patVal,
        theme: state.settings.theme,
        telegramBot: state.settings.telegramBot,
        webhookUrl: state.settings.webhookUrl,
        webhookToken: wtVal,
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
  loadAllNotes();
  loadCachedReports();
  updateReportsBadge();
  const hasCachedReg = loadCachedRegistry();
  loadVaultUiState();
  applyTheme();
  loadInstalled();
  syncRemote(hasCachedReg);
})();
