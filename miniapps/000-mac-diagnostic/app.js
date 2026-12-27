(function () {
  const APP_ID = "mac-diagnostic";
  const B = window.MACBridge;
  const $ = (id) => document.getElementById(id);
  let torchOn = false;
  let stack = ["main"];
  let modalOpen = false;

  function logOut(msg) { $("testOut").textContent = `[${new Date().toLocaleTimeString("tr-TR")}] ${msg}`; }

  function storeGet(k) {
    return B ? B.storageGet(APP_ID, k) : localStorage.getItem(`${APP_ID}:${k}`);
  }
  function storeSet(k, v) {
    if (B) B.storageSet(APP_ID, k, v);
    else localStorage.setItem(`${APP_ID}:${k}`, v);
  }

  function renderNav() {
    const top = stack[stack.length - 1];
    $("pageMain").classList.toggle("hidden", top !== "main");
    $("pageSub").classList.toggle("hidden", top !== "sub");
    $("testModal").classList.toggle("hidden", !modalOpen);
  }

  window.MACAppBack = function () {
    if (modalOpen) { modalOpen = false; renderNav(); return true; }
    if (stack.length > 1) { stack.pop(); renderNav(); return true; }
    return false;
  };

  $("bridgeBadge").textContent = B ? "NATIVE BRIDGE OK" : "WEB FALLBACK";
  if (B) {
    try { $("devInfo").textContent = JSON.stringify(JSON.parse(B.getDeviceInfo()), null, 2); }
    catch (e) { $("devInfo").textContent = String(e); }
  } else {
    $("devInfo").textContent = JSON.stringify({ platform: "web-preview", userAgent: navigator.userAgent.slice(0, 80) }, null, 2);
  }

  const saved = storeGet("note");
  if (saved) $("kvResult").textContent = `Kalıcı veri okundu: ${saved}`;

  $("btnTorch").onclick = () => {
    torchOn = !torchOn;
    const ok = B ? B.setTorch(torchOn) : false;
    logOut(`Fener ${torchOn ? "AÇIK" : "KAPALI"} -> ${ok ? "OK" : "Desteklenmiyor/Web"}`);
  };
  $("btnVib").onclick = () => {
    if (B) B.vibrate(80); else if (navigator.vibrate) navigator.vibrate(80);
    logOut("80ms haptik titreşim gönderildi.");
  };
  $("btnNotif").onclick = () => {
    if (B) { B.requestPermission("notifications"); B.notify("Aegis Probe", "MACBridge yerel bildirimi başarıyla çalıştı!"); }
    logOut("Yerel bildirim tetiklendi.");
  };
  $("btnClip").onclick = () => {
    const txt = `MiniAppCase OK @ ${new Date().toISOString()}`;
    if (B) B.copyText(txt); else navigator.clipboard?.writeText(txt);
    logOut(`Panoya kopyalandı: ${txt}`);
  };
  $("btnLoc").onclick = () => {
    if (!B) { logOut("Konum köprüsü Android APK içinde aktiftir."); return; }
    B.requestPermission("location");
    logOut(`Konum yanıtı: ${B.getLocation()}`);
  };
  $("btnSaveKv").onclick = () => {
    const val = $("kvInput").value.trim() || "Test OK";
    storeSet("note", val);
    $("kvResult").textContent = `Kaydedildi (kalıcı): ${storeGet("note")}`;
  };
  $("btnSubPage").onclick = () => { stack.push("sub"); renderNav(); };
  $("btnBackSub").onclick = () => { window.MACAppBack(); };
  $("btnOpenModal").onclick = () => { modalOpen = true; renderNav(); };
  $("btnCloseModal").onclick = () => { modalOpen = false; renderNav(); };
})();
