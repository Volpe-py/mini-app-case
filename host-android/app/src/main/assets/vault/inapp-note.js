/* Mini App Case — Universal Floating Vault & Agent Note Overlay (injected into every mini-app) */
(function () {
  if (document.getElementById("mac-float-bar")) return;
  if (typeof window.MACBridge === "undefined") return;

  let meta = { id: "unknown", number: 0, name: "Mini App", version: "1.0.0", category: "" };
  try {
    const parsed = JSON.parse(window.MACBridge.getActiveMiniAppMeta());
    if (parsed && parsed.id) meta = parsed;
  } catch (_) {}

  let settings = { telegramBot: "antigravitmesagesprivate_bot", hasPat: false, webhookUrl: "" };
  try {
    settings = { ...settings, ...JSON.parse(window.MACBridge.getSettings()) };
  } catch (_) {}

  let notes = [];
  let activeTag = "";

  function loadNotes() {
    try {
      notes = JSON.parse(window.MACBridge.getAgentNotes(meta.id)) || [];
      if (!Array.isArray(notes)) notes = [];
    } catch (_) {
      notes = [];
    }
  }

  function saveNotes() {
    try {
      window.MACBridge.saveAgentNotes(meta.id, JSON.stringify(notes));
    } catch (_) {}
    updateNoteBtnBadge();
  }

  function esc(s) {
    return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  function formatMsg(note) {
    const num = String(meta.number ?? 0).padStart(2, "0");
    const lines = [
      "[MACase Notu]",
      `Uygulama: ${num}. ${meta.name} (id: ${meta.id})`,
      `Sürüm: v${meta.version || "1.0.0"}${meta.category ? " · Kategori: " + meta.category : ""}`,
    ];
    if (note.tag) lines.push(`Tür: ${note.tag}`);
    lines.push(`Not: ${note.text}`);
    return lines.join("\n");
  }

  function formatTime(iso) {
    try {
      const d = new Date(iso);
      return `${String(d.getDate()).padStart(2, "0")}.${String(d.getMonth() + 1).padStart(2, "0")} ${String(d.getHours()).padStart(2, "0")}:${String(d.getMinutes()).padStart(2, "0")}`;
    } catch (_) {
      return "";
    }
  }

  // Scoped Styles
  const style = document.createElement("style");
  style.id = "mac-note-overlay-style";
  style.textContent = `
    #mac-float-bar {
      position: fixed; top: 10px; right: 10px; z-index: 2147483645;
      display: flex; align-items: center; gap: 6px;
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    #mac-float-bar button {
      padding: 5px 10px; border-radius: 999px;
      border: 1px solid rgba(148, 163, 184, 0.35);
      background: rgba(13, 17, 25, 0.78); color: #f1f5f9;
      font: 600 11px/1.1 system-ui, sans-serif;
      backdrop-filter: blur(8px); cursor: pointer;
      display: inline-flex; align-items: center; gap: 4px;
    }
    #mac-float-bar button:active { transform: scale(0.96); }
    #mac-note-btn.has-draft { border-color: rgba(251, 191, 36, 0.7); color: #fde68a; }
    #mac-note-overlay {
      position: fixed; inset: 0; z-index: 2147483647;
      background: rgba(4, 7, 13, 0.75); backdrop-filter: blur(4px);
      display: none; align-items: flex-end; justify-content: center;
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      color: #eef2f8; text-align: left;
    }
    #mac-note-overlay.open { display: flex; }
    #mac-note-sheet {
      width: min(540px, 100%); max-height: 82vh; overflow-y: auto;
      background: #131822; border-top: 1px solid rgba(255,255,255,0.12);
      border-top-left-radius: 20px; border-top-right-radius: 20px;
      padding: 12px 15px 18px; display: grid; gap: 10px; box-sizing: border-box;
    }
    #mac-note-sheet * { box-sizing: border-box; font-family: inherit; }
    .mac-nh { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .mac-ntitle { font-size: 14.5px; font-weight: 800; color: #eef2f8; }
    .mac-nsub { font-size: 11px; color: #8b9ab2; margin-top: 2px; }
    .mac-nclose {
      width: 30px; height: 30px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.1);
      background: #1a2130; color: #eef2f8; font-size: 13px; font-weight: 700; cursor: pointer;
    }
    .mac-ntags { display: flex; flex-wrap: wrap; gap: 6px; }
    .mac-ntag {
      padding: 4px 9px; border-radius: 999px; font-size: 11px; font-weight: 600;
      background: #1a2130; color: #9fb0c9; border: 1px solid rgba(255,255,255,0.09); cursor: pointer;
    }
    .mac-ntag.active { background: #dce5f2; color: #0b0e14; border-color: transparent; }
    #mac-note-ta {
      width: 100%; min-height: 76px; padding: 10px 12px; border-radius: 12px;
      background: #0b0e14; color: #eef2f8; border: 1px solid rgba(255,255,255,0.12);
      font-size: 13px; line-height: 1.45; resize: vertical;
    }
    #mac-note-ta:focus { outline: none; border-color: #7dd3fc; }
    .mac-nbtns { display: flex; flex-wrap: wrap; gap: 6px; }
    .mac-nbtn-p {
      flex: 1.3; min-width: 120px; padding: 10px 12px; border-radius: 11px; border: none;
      background: #dce5f2; color: #0b0e14; font-size: 12.5px; font-weight: 800; cursor: pointer;
    }
    .mac-nbtn-s {
      flex: 1; min-width: 90px; padding: 10px; border-radius: 11px;
      background: #1a2130; color: #eef2f8; border: 1px solid rgba(255,255,255,0.1);
      font-size: 12px; font-weight: 700; cursor: pointer;
    }
    #mac-note-status-msg { font-size: 11.5px; color: #34d399; min-height: 0; }
    #mac-note-status-msg:empty { display: none; }
    #mac-note-list { display: grid; gap: 7px; }
    #mac-note-list:empty { display: none; }
    .mac-nitem {
      background: #1a2130; border: 1px solid rgba(255,255,255,0.08);
      border-radius: 11px; padding: 8px 10px; display: grid; gap: 5px;
    }
    .mac-nmeta { display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 10px; color: #8b9ab2; }
    .mac-nbadge { padding: 1px 6px; border-radius: 999px; font-weight: 700; }
    .mac-nbadge.draft { background: rgba(251,191,36,0.16); color: #fbbf24; }
    .mac-nbadge.sent { background: rgba(52,211,153,0.16); color: #34d399; }
    .mac-ntxt { font-size: 12.5px; color: #eef2f8; white-space: pre-wrap; word-break: break-word; line-height: 1.4; }
    .mac-nacts { display: flex; gap: 6px; flex-wrap: wrap; }
    .mac-nmini {
      padding: 4px 8px; border-radius: 8px; font-size: 11px; font-weight: 700;
      background: #131822; color: #eef2f8; border: 1px solid rgba(255,255,255,0.1); cursor: pointer;
    }
    .mac-nmini.del { color: #f87171; }
  `;
  document.head.appendChild(style);

  // Floating Bar: [✎ Not] [← Kasa]
  const bar = document.createElement("div");
  bar.id = "mac-float-bar";

  const noteBtn = document.createElement("button");
  noteBtn.id = "mac-note-btn";
  noteBtn.type = "button";
  noteBtn.setAttribute("aria-label", "Bu uygulama için ajana not düş");
  noteBtn.textContent = "✎ Not";

  const vaultBtn = document.createElement("button");
  vaultBtn.id = "mac-vault-pill";
  vaultBtn.type = "button";
  vaultBtn.setAttribute("aria-label", "Mini App Case Kasasına Dön");
  vaultBtn.textContent = "← Kasa";
  vaultBtn.onclick = function () { window.MACBridge.returnToVault(); };

  bar.appendChild(noteBtn);
  bar.appendChild(vaultBtn);
  document.body.appendChild(bar);

  // Overlay Drawer
  const overlay = document.createElement("div");
  overlay.id = "mac-note-overlay";
  const numStr = String(meta.number ?? 0).padStart(2, "0");
  overlay.innerHTML = `
    <div id="mac-note-sheet">
      <div class="mac-nh">
        <div>
          <div class="mac-ntitle">Ajana Not · ${esc(numStr)}. ${esc(meta.name)}</div>
          <div class="mac-nsub">id: ${esc(meta.id)} · v${esc(meta.version || "1.0.0")}${meta.category ? " · " + esc(meta.category) : ""}</div>
        </div>
        <button type="button" class="mac-nclose" id="mac-note-close">✕</button>
      </div>
      <div class="mac-ntags" id="mac-note-tags">
        <button type="button" class="mac-ntag" data-tag="Hata">Hata</button>
        <button type="button" class="mac-ntag" data-tag="Tasarım">Tasarım</button>
        <button type="button" class="mac-ntag" data-tag="Özellik">Özellik</button>
        <button type="button" class="mac-ntag" data-tag="Metin">Metin</button>
        <button type="button" class="mac-ntag" data-tag="Performans">Performans</button>
      </div>
      <textarea id="mac-note-ta" placeholder="Bu uygulamada ne değişsin / düzeltilsin?"></textarea>
      <div class="mac-nbtns">
        <button type="button" class="mac-nbtn-p" id="mac-note-send-tg">✈ Ajana İlet</button>
        <button type="button" class="mac-nbtn-s" id="mac-note-save-draft">Taslak Kaydet</button>
        ${settings.hasPat ? '<button type="button" class="mac-nbtn-s" id="mac-note-send-gh">GitHub Issue</button>' : ""}
        ${settings.webhookUrl ? '<button type="button" class="mac-nbtn-s" id="mac-note-send-wh">Webhook</button>' : ""}
      </div>
      <div id="mac-note-status-msg"></div>
      <div id="mac-note-list"></div>
    </div>
  `;
  document.body.appendChild(overlay);

  const ta = document.getElementById("mac-note-ta");
  const statusMsg = document.getElementById("mac-note-status-msg");
  const listEl = document.getElementById("mac-note-list");
  let msgTimer = null;

  function showMsg(txt) {
    statusMsg.textContent = txt;
    clearTimeout(msgTimer);
    msgTimer = setTimeout(() => { statusMsg.textContent = ""; }, 2800);
  }

  function updateNoteBtnBadge() {
    const drafts = notes.filter((n) => n.status === "draft").length;
    if (notes.length > 0) {
      noteBtn.textContent = `✎ Not (${notes.length})`;
      noteBtn.classList.toggle("has-draft", drafts > 0);
    } else {
      noteBtn.textContent = "✎ Not";
      noteBtn.classList.remove("has-draft");
    }
  }

  function syncTags() {
    document.querySelectorAll("#mac-note-tags .mac-ntag").forEach((b) => {
      b.classList.toggle("active", b.dataset.tag === activeTag);
    });
  }

  function sendTelegram(note) {
    const msg = formatMsg(note);
    window.MACBridge.sendNoteToTelegram(settings.telegramBot || "antigravitmesagesprivate_bot", msg);
    note.status = "sent_telegram";
    note.sentAt = new Date().toISOString();
    saveNotes();
    renderList();
    showMsg("Not kopyalandı, Telegram açılıyor...");
  }

  function sendGitHub(note) {
    const firstLine = note.text.split(/\r?\n/)[0].slice(0, 64);
    const title = `[MACase Not] ${numStr}. ${meta.name} (${meta.id}) — ${firstLine}`;
    const body = [
      "### Mini App Case — Ajan Düzenleme Notu",
      `- **Uygulama:** ${numStr}. ${meta.name} (\`${meta.id}\`)`,
      `- **Kategori:** ${meta.category || "-"}`,
      `- **Sürüm:** v${meta.version || "1.0.0"}`,
      `- **Tür:** ${note.tag || "Genel"}`,
      `- **Tarih:** ${note.createdAt}`,
      "",
      "### Kullanıcı Notu",
      note.text,
    ].join("\n");
    showMsg("GitHub Issue gönderiliyor...");
    window.MACBridge.submitNoteToGitHubAsync(note.id, meta.id, title, body, JSON.stringify(["macase-note"]));
  }

  function sendWebhook(note) {
    const payload = {
      source: "mini-app-case-inapp",
      noteId: note.id,
      appId: meta.id,
      appNumber: meta.number ?? 0,
      appName: meta.name,
      category: meta.category || "",
      version: meta.version || "1.0.0",
      tag: note.tag || "",
      text: note.text,
      formatted: formatMsg(note),
      createdAt: note.createdAt,
    };
    showMsg("Webhook üzerinden iletiliyor...");
    window.MACBridge.submitNoteToWebhookAsync(note.id, meta.id, JSON.stringify(payload));
  }

  function renderList() {
    if (!notes.length) {
      listEl.innerHTML = "";
      return;
    }
    listEl.innerHTML = notes.map((n) => {
      const isDraft = n.status === "draft";
      const label = isDraft
        ? "Taslak"
        : n.status === "sent_github"
          ? (n.issueNumber ? `GitHub #${n.issueNumber}` : "GitHub")
          : n.status === "sent_webhook"
            ? "Webhook"
            : "Telegram";
      return `<div class="mac-nitem">
        <div class="mac-nmeta">
          <div>
            ${n.tag ? `<span style="color:#7dd3fc;font-weight:700;margin-right:6px;">${esc(n.tag)}</span>` : ""}
            <span class="mac-nbadge ${isDraft ? "draft" : "sent"}">${esc(label)}</span>
          </div>
          <span>${esc(formatTime(n.createdAt))}</span>
        </div>
        <div class="mac-ntxt">${esc(n.text)}</div>
        <div class="mac-nacts">
          <button type="button" class="mac-nmini" data-act="tg" data-id="${esc(n.id)}">✈ İlet</button>
          <button type="button" class="mac-nmini" data-act="cp" data-id="${esc(n.id)}">Kopyala</button>
          <button type="button" class="mac-nmini del" data-act="rm" data-id="${esc(n.id)}">Sil</button>
        </div>
      </div>`;
    }).join("");

    listEl.querySelectorAll("[data-act]").forEach((btn) => {
      btn.onclick = function () {
        const idx = notes.findIndex((x) => x.id === btn.dataset.id);
        if (idx < 0) return;
        const note = notes[idx];
        if (btn.dataset.act === "tg") {
          sendTelegram(note);
        } else if (btn.dataset.act === "cp") {
          window.MACBridge.copyText(formatMsg(note));
          showMsg("Biçimli not kopyalandı");
        } else if (btn.dataset.act === "rm") {
          notes.splice(idx, 1);
          saveNotes();
          renderList();
          showMsg("Not silindi");
        }
      };
    });
  }

  function addNote(mode) {
    const text = (ta.value || "").trim();
    if (!text) {
      showMsg("Önce notunu yaz");
      ta.focus();
      return;
    }
    const note = {
      id: "n_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6),
      appId: meta.id,
      appNumber: meta.number ?? 0,
      appName: meta.name,
      category: meta.category || "",
      version: meta.version || "1.0.0",
      tag: activeTag || "",
      text,
      createdAt: new Date().toISOString(),
      status: "draft",
      issueNumber: null,
      issueUrl: null,
    };
    notes.unshift(note);
    saveNotes();
    ta.value = "";
    activeTag = "";
    syncTags();
    renderList();

    if (mode === "telegram") sendTelegram(note);
    else if (mode === "github") sendGitHub(note);
    else if (mode === "webhook") sendWebhook(note);
    else showMsg("Taslak kaydedildi (Kasada da görünür)");
  }

  function openOverlay() {
    loadNotes();
    renderList();
    overlay.classList.add("open");
  }

  function closeOverlay() {
    overlay.classList.remove("open");
  }

  noteBtn.onclick = openOverlay;
  document.getElementById("mac-note-close").onclick = closeOverlay;
  overlay.onclick = function (e) { if (e.target === overlay) closeOverlay(); };

  document.querySelectorAll("#mac-note-tags .mac-ntag").forEach((b) => {
    b.onclick = function () {
      activeTag = activeTag === b.dataset.tag ? "" : b.dataset.tag;
      syncTags();
    };
  });

  document.getElementById("mac-note-send-tg").onclick = function () { addNote("telegram"); };
  document.getElementById("mac-note-save-draft").onclick = function () { addNote("draft"); };
  const ghBtn = document.getElementById("mac-note-send-gh");
  if (ghBtn) ghBtn.onclick = function () { addNote("github"); };
  const whBtn = document.getElementById("mac-note-send-wh");
  if (whBtn) whBtn.onclick = function () { addNote("webhook"); };

  window.MACNoteOverlayBack = function () {
    if (overlay.classList.contains("open")) {
      closeOverlay();
      return true;
    }
    return false;
  };

  window.onMacNoteSubmitted = function (res) {
    if (!res || res.appId !== meta.id) return;
    if (!res.ok) {
      showMsg(res.error || "İletilemedi");
      return;
    }
    const note = notes.find((n) => n.id === res.noteId);
    if (note) {
      if (res.channel === "github") {
        note.status = "sent_github";
        note.issueNumber = res.issueNumber || null;
        note.issueUrl = res.issueUrl || null;
      } else if (res.channel === "webhook") {
        note.status = "sent_webhook";
      }
      note.sentAt = new Date().toISOString();
      saveNotes();
      renderList();
    }
    showMsg(res.issueNumber ? `✓ GitHub Issue #${res.issueNumber} açıldı!` : "✓ Not ajana iletildi!");
  };

  loadNotes();
  updateNoteBtnBadge();
})();
