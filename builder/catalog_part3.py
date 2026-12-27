"""Mini App Case Master Catalog — Part 3 (Apps #69 to #100)."""

def _svg(color: str, body: str) -> str:
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32' fill='none'>{body.replace('C', color)}</svg>"

APPS = [
  {
    "number": 69, "id": "babel", "name": "Babel", "category": "İletişim",
    "mythological_meaning": "Diller arası köprü ve karşılıklı anlayış kulesi",
    "short_description": "180° dönebilen yüz yüze çeviri ekranı, çevrimdışı sesli hayatta kalma kartları ve resmi/samimi ton seçici.",
    "description": "Masaya konduğunda iki kişinin kendi dilinde okuyabildiği 180° bölünmüş ekranlı konuşma çevirmeni ve seyahat ifade kılavuzu.",
    "theme_dna": "İkiye bölünmüş yüksek kontrastlı diyalog kartları (koyu üst 180° dönebilen + açık alt panel), net konuşma butonları.",
    "permissions": ["audio"],
    "icon_svg": _svg("#38bdf8", "<path d='M5 9H17M11 6V9M8 9C8.5 14 11 17 15 19M14 9C13 13 10.5 16 7 18M17 24L21 14L25 24M18.5 20.5H23.5' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "180° Dönebilen Yüz Yüze Bölünmüş Konuşma Ekranı (masada karşılıklı diyalog)",
      "Çevrimdışı Sesli Hayatta Kalma Kartları (Restoran, Acil, Yön, Alışveriş, Alerji — TR/EN/DE/FR/ES/AR)",
      "Resmi / Samimi Ton Varyasyonları Gösterici",
      "0.7x Tane Tane Yavaşlatılmış Web Speech TTS Telaffuz Okuyucu",
      "Favori Kişisel Seyahat Cümleleri Sabitleme Defteri"
    ]
  },
  {
    "number": 70, "id": "veritas", "name": "Veritas", "category": "İletişim",
    "mythological_meaning": "Roma mitolojisinde sözün doğruluğu ve kaydı tanrıçası",
    "short_description": "Görüşme ses kayıt arşivi, aksiyon/söz kartı, kritik 15 sn klip işaretleme ve 30 gün otomatik temizlik.",
    "description": "Telefon ve iş görüşmelerinden sonra verilen sözleri, önemli anları ve yasal bilgilendirmeyi düzenli saklayan arşiv.",
    "theme_dna": "Temiz kayıt defteri (#10131a), dalga önizlemeli kartlar ve etiketli arama çubuğu.",
    "permissions": ["audio"],
    "icon_svg": _svg("#10b981", "<path d='M8 7H24V25H8V7ZM12 12H20M12 16H20M12 20H16' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Hoparlör/Mikrofon Görüşme Ses Kaydı + Kişi & Etiket Bazlı Arşiv (Müşteri/Kira/Mülakat)",
      "Görüşme Özeti & 'Ne Söz Verildi / Son Tarih' Aksiyon Maddeleri",
      "Kayıt İçi Kritik Anları Pinleme (saniye damgalı önemli kesitler)",
      "Yasal Bilgilendirme & Karşı Taraf Rıza Kontrol Şablonu",
      "Önemli İşaretlenmeyen Kayıtlar İçin 30 Gün Depolama Temizlik Kuralı"
    ]
  },
  {
    "number": 71, "id": "archimedes", "name": "Archimedes", "category": "Araçlar",
    "mythological_meaning": "Antik çağın büyük matematik ve mekanik dehası",
    "short_description": "Braun ET66 tuş takımlı hesap makinesi, canlı metin defteri, malzeme bazlı mutfak/birim dönüştürücü, HEX/BIN ve f(x) grafik.",
    "description": "Sıfır gecikmeli dokunsal hesap makinesi + satır satır doğal metin hesaplayıcısı ('Kira 12000 + %18 KDV') ve fonksiyon grafiği.",
    "theme_dna": "Dieter Rams / Braun ET66 estetiği: mat antrasit gövde (#1b1d20), keskin yuvarlak tuşlar, sarı eşittir (#eab308) ve yeşil LCD ekran.",
    "permissions": [],
    "icon_svg": _svg("#eab308", "<rect x='6' y='4' width='20' height='24' rx='3' stroke='C' stroke-width='2'/><rect x='9' y='7' width='14' height='5' rx='1' fill='#34d399' opacity='0.8'/><circle cx='11' cy='16.5' r='1.3' fill='#eef2f8'/><circle cx='16' cy='16.5' r='1.3' fill='#eef2f8'/><circle cx='21' cy='16.5' r='1.3' fill='C'/><circle cx='11' cy='22' r='1.3' fill='#eef2f8'/><circle cx='16' cy='22' r='1.3' fill='#eef2f8'/><circle cx='21' cy='22' r='1.3' fill='C'/>"),
    "features": [
      "Braun ET66 Bilimsel & Standart Dokunsal Tuş Takımı (sıfır gecikme, haptik tık, sürükle-kullan geçmiş)",
      "Canlı Metin Defteri Hesaplayıcı ('Kira 12000 + Elektrik 850 + %18 KDV' -> satır satır sonuç & genel toplam)",
      "Akıllı Birim & Malzeme Bazlı Mutfak Dönüştürücü (1 su bardağı un=120g vs. su=200g, uzunluk, veri, KDV)",
      "Programcı Modu (DEC/HEX/BIN/OCT) & Canvas y=f(x) Fonksiyon Grafik Çizici",
      "Bileşik Faiz & Hesap/Bahşiş Bölüşüm Modülü"
    ]
  },
  {
    "number": 72, "id": "lyra", "name": "Lyra", "category": "Müzik",
    "mythological_meaning": "Orpheus'un çalgısı — müzikal kulak, akort ve ritim rehberi",
    "short_description": "Canlı mikrofon kromatik akort (Gitar/Bağlama), aksak 5/8-7/8-9/8 metronom, gitar akor kütüphanesi ve kulak oyunu.",
    "description": "Sıcak ahşap/abanoz estetiğinde gerçek zamanlı otokorelasyon akort cihazı, Türk aksak usullü metronom ve sentezli akor rehberi.",
    "theme_dna": "Sıcak abanoz/ceviz (#17120e), pirinç akort ibresi (#d4a359) ve yüksek kontrastlı sap/klavye diyagramları.",
    "permissions": ["audio"],
    "icon_svg": _svg("#d4a359", "<path d='M9 8C9 17 11 24 16 26C21 24 23 17 23 8M7 10H25M13 10V23M16 10V25M19 10V23' stroke='C' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Gerçek Zamanlı Mikrofon Kromatik Akort Cihazı (Web Audio pitch detection + Gitar Standart/Drop D & Bağlama Düzeni referans tonları)",
      "Web Audio Hassas Metronom (30-260 BPM, Tap-Tempo ve 4/4, 3/4, 5/8, 7/8, 9/8 aksak Türk usulleri)",
      "İnteraktif Gitar Akor & Gam Diyagramı (gerçekçi Web Audio sentezle akoru dinleme)",
      "Kulak Eğitimi Oyunu (Aralık / Majör-Minör Akor Tanıma skoru)",
      "Günlük Enstrüman Pratik Kronometresi & Hedef Günlüğü"
    ]
  },
  {
    "number": 73, "id": "pinakotheke", "name": "Pinakotheke", "category": "Medya",
    "mythological_meaning": "Antik Yunan'da seçkin resim ve sanat galerisi",
    "short_description": "Sola/sağa kaydırarak galeri temizleme, baskın renk filtresi, yan yana netlik kıyaslama ve EXIF/histogram.",
    "description": "Çerçevesiz saf fotoğraf deneyimi: cihaz görsellerini hızla ayıkla, iki benzer kareyi yan yana yakınlaştırarak kıyasla.",
    "theme_dna": "Çerçevesiz galeri siyahı (#07080a), temiz keskin fotoğraf ızgarası ve akıcı kaydırma kartları.",
    "permissions": [],
    "icon_svg": _svg("#eef2f8", "<rect x='4' y='6' width='10' height='10' rx='2' stroke='C' stroke-width='1.8'/><rect x='18' y='6' width='10' height='10' rx='2' stroke='#38bdf8' stroke-width='1.8'/><rect x='4' y='18' width='10' height='8' rx='2' stroke='#8b9ab2' stroke-width='1.8'/><rect x='18' y='18' width='10' height='8' rx='2' stroke='C' stroke-width='1.8'/>"),
    "features": [
      "'Kaydırarak Temizle' (Sola Çöp / Sağa Sakla hızlı ayıklama modu)",
      "Canvas RGB Histogram & Çözünürlük/Boyut Bilgi Dedektifi",
      "Baskın Renk Tonu & Özel Etiketlere Göre Anında Filtreleme",
      "İki Benzer Fotoğrafı Yan Yana Kıyaslama & Yakınlaştırma Modu",
      "Albüm Klasörleri & Tam Ekran Slayt Gösterisi"
    ]
  },
  {
    "number": 74, "id": "melpomene", "name": "Melpomene", "category": "Eğlence",
    "mythological_meaning": "Tiyatro, sinema ve dram sanatının ilham perisi",
    "short_description": "'90 Dakikam Var' ruh hali motoru, iki kişilik ortak film seçici (Swipe Match), kült arşiv ve Top 10 listesi.",
    "description": "Ne izleyeceğine 10 saniyede karar verdiren çevrimdışı küratör sinema rehberi ve iki kişilik ortak eşleştirme modu.",
    "theme_dna": "Gece sineması kadife grisi (#121016), sıcak kırmızı sinema perdesi (#e11d48) ve şık afiş kartları.",
    "permissions": [],
    "icon_svg": _svg("#e11d48", "<rect x='4' y='7' width='24' height='18' rx='3' stroke='C' stroke-width='2'/><path d='M8 7V25M24 7V25M4 13H8M4 19H8M24 13H28M24 19H28' stroke='#eef2f8' stroke-width='1.6'/>"),
    "features": [
      "'90 Dakikam Var' Süre + Mikro-Vibe Filtresi (Ters Köşe, Beynimi Yormasın, Yağmurlu Gece, Bilimkurgu, Psikolojik)",
      "İki Kişilik Ortak Film Seçici (Sırayla Kişi 1 & Kişi 2 beğen/geç -> ortak eşleşen ilk filmi bul!)",
      "Zengin Gömülü 40+ Kült & Gizli Cevher Film Veritabanı (tam çevrimdışı)",
      "'Bunu Sevdim, Buna Benzer Ne Var?' Tema DNA Eşleştiricisi",
      "Kişisel İzleme Günlüğü & Paylaşılabilir Top 10 Listesi"
    ]
  },
  {
    "number": 75, "id": "aoidos", "name": "Aoidos", "category": "Müzik",
    "mythological_meaning": "Antik çağın sesli hikâye anlatıcısı ve destan ozanı",
    "short_description": "RSS & yerel MP3 podcast oynatıcı, ses güçlendirici (Voice Boost), zaman damgalı alıntı ve kaldığın yer hafızası.",
    "description": "Tek elle erişilen 15 sn ileri/geri tuşlu, her bölümün tam saniyesini hatırlayan ve zaman damgalı not alan podcast oynatıcısı.",
    "theme_dna": "Sıcak mat koyu tema (#141210), iri kapak kartı ve tek el başparmak kontrol kemeri.",
    "permissions": [],
    "icon_svg": _svg("#f59e0b", "<circle cx='16' cy='14' r='4' stroke='C' stroke-width='2'/><path d='M10 21C11.5 18.5 20.5 18.5 22 21M7 14A9 9 0 0 1 25 14M16 18V27' stroke='#eef2f8' stroke-width='1.9' stroke-linecap='round'/>"),
    "features": [
      "RSS Feed Ekleme & Cihazdan Yerel MP3/Sesli Kitap/Ders Kaydı Oynatma",
      "Web Audio Ses Güçlendirici (Voice Boost) & 0.8x–2.5x Hız + 15sn İleri/Geri",
      "Tek Tuşla Zaman Damgalı Alıntı & Fikir Yakalama Not Defteri",
      "Çoklu Yayın İçin Otomatik Kaldığın Saniye Hafızası",
      "Intro/Outro Otomatik Atlama Kuralı & Uyku Zamanlayıcısı"
    ]
  },
  {
    "number": 76, "id": "rhapsode", "name": "Rhapsode", "category": "Müzik",
    "mythological_meaning": "Sesli anlatı ve yayın yapımcılığının antik ustası",
    "short_description": "Kayan teleprompter, canlı soundboard ses panosu, bölüm akış zamanlayıcısı ve Chapter/açıklama üretici.",
    "description": "Yayın masası sadeliğinde cep podcast stüdyosu: teleprompter okurken kaydet, ses efekti bas ve bölüm zaman damgaları çıkar.",
    "theme_dna": "Yayın masası koyu grisi (#101218), yeşil/sarı/kırmızı VU seviye çubuğu ve büyük ses panosu pedleri.",
    "permissions": ["audio"],
    "icon_svg": _svg("#ef4444", "<circle cx='16' cy='15' r='5' stroke='C' stroke-width='2'/><path d='M9 15A7 7 0 0 0 23 15M16 22V27M11 27H21' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Ayarlanabilir Hızlı Kayan Teleprompter (kayıt sırasında konuşma metnini akıtma)",
      "Canlı Web Audio Soundboard Pedleri (Intro Jingle, Geçiş Zili, Alkış, Ding, Dramatik Bas)",
      "Bölüm Yapısı Zamanlayıcılı Akış Kartları (Giriş → Ana Konu → Örnekler → Kapanış)",
      "Gerçek Ses Kayıt + Canlı VU Metre + Bölüm Arşivi",
      "Otomatik Bölüm Açıklaması & Zaman Damgalı Chapter (00:00...) Metin Üretici"
    ]
  },
  {
    "number": 77, "id": "sisyphus-breaker", "name": "Sisyphus Breaker", "category": "Verimlilik",
    "mythological_meaning": "Boş döngüyü kıran, somut iş bitirici odak gücü",
    "short_description": "Eisenhower 4'lü matris, günün en önemli 3 işi (MIT), 'Kurbağayı Ye', alt görevler ve entegre Pomodoro.",
    "description": "Kâğıt defter sadeliğinde görev yöneticisi: 50 madde arasında boğulmadan günün 3 kritik işine kilitlen ve bitir.",
    "theme_dna": "Kâğıt defter beyazı (#faf9f5), mürekkep siyahı (#18181b), tatmin edici haptik tik ve ince kırmızı MIT şeridi.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#ef4444", "<rect x='5' y='5' width='22' height='22' rx='5' stroke='C' stroke-width='2'/><path d='M10 16L14 20L22 11' stroke='#eef2f8' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Eisenhower Acil/Önemli 4 Kadran Görünümü (Hemen Yap / Planla / Devret / Ele)",
      "'Günün En Önemli 3 İşi' (MIT) Odak Kilidi",
      "2 Dakika Kuralı Hızlı Temizleyici & 'Kurbağayı Ye' (En Zor İlk İş) Sabitleyici",
      "Alt Görev İlerleme Çubuğu & Görev İçi 25 dk Pomodoro Sayacı",
      "Gece Kapanışı: Bitmeyen İşleri Yarına Devret veya Bilinçli Sil"
    ]
  },
  {
    "number": 78, "id": "cerberus", "name": "Cerberus", "category": "Finans",
    "mythological_meaning": "Gizli harcama sızıntılarını ve kapıyı bekleyen üç başlı bekçi",
    "short_description": "Abonelik takipçisi, deneme süresi 48s alarmı, 5 yıllık maliyet şoku, kullanım başı maliyet ve döviz hesabı.",
    "description": "Küçük aylık aboneliklerin yarattığı büyük yıllık sızıntıyı yakalayan, marka renkli şeritli abonelik bekçisi.",
    "theme_dna": "Keskin finansal koyu tema (#0e1015), her abonelik için marka renkli sol şerit ve kırmızı 48s deneme alarmı.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#f43f5e", "<path d='M16 4L26 9V16C26 22 21.5 26.5 16 28C10.5 26.5 6 22 6 16V9L16 4Z' stroke='C' stroke-width='2'/><path d='M16 11V17M16 21V21.5' stroke='#eef2f8' stroke-width='2.4' stroke-linecap='round'/>"),
    "features": [
      "Ücretsiz Deneme (Free Trial) 48 Saat Kala Kırmızı İptal Radarı",
      "Aylık, Yıllık ve 5 Yıllık Gizli Toplam Maliyet Şoku Hesaplayıcısı",
      "'Değer mi?' Kullanım Başı Maliyet Puanlayıcı (aylık tutar / kullanım adedi)",
      "USD/EUR Döviz Bazlı Aboneliklerin Otomatik TL Karşılığı",
      "Ortak Aile Planı Kişi Payı & Ödeme İşaretleyici"
    ]
  },
  {
    "number": 79, "id": "selene", "name": "Selene", "category": "Sağlık",
    "mythological_meaning": "Yunan mitolojisinde ay döngüleri ve doğal ritim tanrıçası",
    "short_description": "%100 cihaz içi PIN korumalı döngü/ovülasyon takipçisi, faz rehberi, semptom korelasyonu ve doktor özeti.",
    "description": "Sıfır bulut mahremiyetli, şefkatli ve modern sağlık tasarımıyla döngü tahmini, faz bazlı enerji/beslenme rehberi.",
    "theme_dna": "Yumuşak ay ışığı kremi (#f8f5f2) ve sıcak mercan/lavanta (#b4536b), yargısız sakin sağlık kartları.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#f472b6", "<path d='M21 19.5A8.5 8.5 0 0 1 12.5 7A8.5 8.5 0 1 0 21 19.5Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "%100 Yerel Depolama + İsteğe Bağlı 4 Haneli PIN Gizlilik Kilidi (sıfır bulut)",
      "Döngü, Ovülasyon & Verimli Pencere Takvimi Tahmini",
      "4 Faz Rehberi (Menstrüel / Foliküler / Ovülasyon / Luteal enerji, beslenme ve egzersiz önerileri)",
      "Semptom & Ruh Hali Korelasyon Grafiği (son 6 döngü uzunluğu trendi)",
      "Kilit Ekranı İçin Gizli Bildirim Metni & Doktor Kontrolü Metin Özeti"
    ]
  },
  {
    "number": 80, "id": "argos", "name": "Argos", "category": "Güvenlik",
    "mythological_meaning": "Yüz gözlü kesintisiz iç mekân ve cihaz gözetleyicisi",
    "short_description": "'Telefonuma Dokunma' hareket/şarj kalkanı, manyetik/IR tarama yardımcısı, oda güvenlik denetçisi ve SOS düdüğü.",
    "description": "Yurt, masa başı ve oda içi fiziksel güvenlik koruyucusu: PIN'siz hareket algılandığında siren çalar ve olay günlüğü tutar.",
    "theme_dna": "Gece görüşü mat siyah (#070a09), fosfor yeşili (#22c55e) radar halkaları ve büyük zırh kilidi.",
    "permissions": ["camera", "audio"],
    "icon_svg": _svg("#22c55e", "<path d='M4 16C7 10 11 8 16 8C21 8 25 10 28 16C25 22 21 24 16 24C11 24 7 22 4 16Z' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='3.5' fill='#eef2f8'/>"),
    "features": [
      "'Telefonuma/Çantama Dokunma' Anti-Theft Kalkanı (hareket/ivmeölçer veya test tetiği -> PIN girilmezse yüksek Web Audio siren)",
      "Gizli Elektronik & Kızılötesi (IR) Kontrol Yardımcısı (kamera filtresi + manyetik sapma rehberi)",
      "Puanlı Oda/Ev Güvenlik Zafiyet Denetim Listesi (kilit, priz, duman, yedek anahtar)",
      "Yüksek Frekanslı Acil Yardım Düdüğü & Mors SOS Fener Sinyali (MACBridge.setTorch)",
      "Saat-Dakika Damgalı Sessiz Sensör Olay Günlüğü"
    ]
  },
  {
    "number": 81, "id": "mentor", "name": "Mentor", "category": "Eğitim",
    "mythological_meaning": "Odysseus'un oğluna yol gösteren efsanevi bilge rehber",
    "short_description": "Öğrenme stili eşleştirme testi, eğitmen kıyaslama kartı, deneme dersi formu ve sınav bütçesi planlayıcısı.",
    "description": "Akademik güven veren koyu yeşil/krem arayüzde doğru eğitmeni seçme, müfredat sözleşmesi ve eğitim bütçesi yönetimi.",
    "theme_dna": "Akademik orman yeşili (#14332a) ve kâğıt kremi (#f7f4ec), net yetkinlik rozetleri.",
    "permissions": [],
    "icon_svg": _svg("#34d399", "<path d='M4 13L16 7L28 13L16 19L4 13ZM8 15.5V22C8 23.5 11.6 25 16 25C20.4 25 24 23.5 24 22V15.5' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Kısa Öğrenme Stili Testi (Görsel / Pratik / Sınav Odaklı / Sohbet -> uyumlu eğitmen filtresi)",
      "2-3 Eğitmeni Yan Yana Karşılaştırma Kartı (ücret, deneyim, müsaitlik, yöntem)",
      "İlk Deneme Dersi Puanlama Formu (iletişim, anlatım netliği, motivasyon)",
      "Ortak Hedef & Müfredat Sözleşmesi Takip Listesi",
      "Sınav Tarihine Kadar Toplam Ders Sayısı & Bütçe Planlayıcısı"
    ]
  },
  {
    "number": 82, "id": "prometheus", "name": "Prometheus", "category": "Ulaşım",
    "mythological_meaning": "Ateşi ve enerjiyi insanlığa getiren titan",
    "short_description": "Kalan yakıt menzili, 'Uzak Ucuz İstasyon Değer mi?' analizi, EV şarj süresi/maliyeti ve yol yakıt bütçesi.",
    "description": "Endüstriyel turuncu-antrasit yakıt ve EV enerji konsolu: depo menzili, net istasyon kârı ve elektrikli araç dolum hesabı.",
    "theme_dna": "Endüstriyel antrasit (#131519) ve enerji turuncusu (#f97316), doluluk çubuğu ve keskin litre rakamları.",
    "permissions": [],
    "icon_svg": _svg("#f97316", "<path d='M7 26V8C7 6.8 8 6 9 6H18C19 6 20 6.8 20 8V26M5 26H22M10 10H17V15H10V10ZM20 12H23L25 15V22A2 2 0 0 1 21 22V17' stroke='C' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Kalan Depo Litresi & Güvenli Ulaşım Menzili Hesaplayıcısı",
      "'Daha Ucuz Uzak İstasyon Değer mi?' Net Kâr Analizörü (gidiş-dönüş yakıt maliyetini düşer)",
      "Elektrikli Araç (EV) %20→%80 AC/DC Şarj Süresi & kWh Maliyet Hesaplayıcısı",
      "Aile/Filo Çoklu Araç Yakıt Türü Hızlı Kartı (Benzin/Dizel/LPG/EV karışıklığını önler)",
      "Yolculuk Mesafesi & Kişi Başı Yakıt Bütçesi Simülatörü"
    ]
  },
  {
    "number": 83, "id": "plouton", "name": "Plouton", "category": "Finans",
    "mythological_meaning": "Değerli hazinelerin, kartların ve geçişlerin koruyucusu",
    "short_description": "Katmanlı sadakat/barkod kart cüzdanı, hediye çeki SKT alarmı, QR vCard kartvizit ve 2 sn nakit fişi.",
    "description": "Fiziksel deri kartlık hissiyatında üst üste dizilen kart destesi, kasada tam parlaklık barkod/QR ve nakit harcama fişi.",
    "theme_dna": "Fiziksel mat deri siyahı (#0e1015), renkli katmanlı (stacked) kart destesi ve dokununca öne çıkan kartlar.",
    "permissions": [],
    "icon_svg": _svg("#a78bfa", "<rect x='4' y='7' width='24' height='18' rx='4' stroke='C' stroke-width='2'/><path d='M20 14H28V18H20A2 2 0 0 1 20 14Z' stroke='#eef2f8' stroke-width='1.8'/>"),
    "features": [
      "Katmanlı Renkli Sadakat/Üyelik Kartı Destesi (Code128/Barkod çizici + kasada tek tık tam parlak görünüm)",
      "Hediye Çeki & Puan Son Kullanma Tarihi Hatırlatıcısı",
      "Kişisel Dijital vCard (Ad/Tel/Mail -> okutulabilir QR Kartvizit)",
      "2 Saniyede Hızlı Nakit Harcama Fişi & Günlük Cep Özeti",
      "Özelleştirilebilir Kart Renkleri & Kategori Etiketleri"
    ]
  },
  {
    "number": 84, "id": "argus-eye", "name": "Argus Eye", "category": "Araçlar",
    "mythological_meaning": "Anında gören ve her kodu çözen keskin göz",
    "short_description": "Canlı QR/barkod tarayıcı (BarcodeDetector), oltalama link kontrolü, SVG/PNG QR üretici ve toplu tarama CSV.",
    "description": "Sıfır gecikmeli kamera vizörü ve güçlü çok amaçlı QR üreticisi: şüpheli URL'leri açmadan alan adını analiz eder.",
    "theme_dna": "Saf siyah vizör (#07090d), keskin köşe tarama çerçevesi (#38bdf8), tek dokunuş fener ve üretici sekmesi.",
    "permissions": ["camera"],
    "icon_svg": _svg("#38bdf8", "<path d='M5 11V6H10M22 6H27V11M27 21V26H22M10 26H5V21' stroke='C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/><rect x='11' y='11' width='4' height='4' fill='#eef2f8'/><rect x='17' y='11' width='4' height='4' fill='C'/><rect x='11' y='17' width='4' height='4' fill='C'/><rect x='17' y='17' width='4' height='4' fill='#eef2f8'/>"),
    "features": [
      "Canlı Kamera QR/Barkod Tarayıcı (BarcodeDetector + manuel/görsel giriş & fener anahtarı MACBridge.setTorch)",
      "Güvenli Link & Oltalama (Phishing) Ön Denetleyici (alan adı, HTTP/HTTPS, punycode/kısaltma uyarısı)",
      "Tam Çevrimdışı Saf JS QR Kod Üretici (Link, Wi-Fi, WhatsApp, vCard, Metin -> PNG indir)",
      "Toplu Envanter Tarama (Batch Scan) & Tek Tıkla CSV Dışa Aktarma",
      "Aranabilir, Favorilenebilir Tarama Geçmişi"
    ]
  },
  {
    "number": 85, "id": "hermes-ledger", "name": "Hermes Ledger", "category": "Finans",
    "mythological_meaning": "Merkeziyetsiz değer, hız ve şeffaf işlem defteri",
    "short_description": "Kripto portföy & DCA ortalama maliyet, işlem günlüğü (FOMO kalkanı), Market Cap gerçekçilik testi ve hedef alarm.",
    "description": "Koyu terminal zarafetinde kripto portföy, DCA başabaş hesabı ve duygusal işlemi frenleyen strateji günlüğü.",
    "theme_dna": "Koyu borsa terminali (#080c12), yeşil/kırmızı monospaced PnL sütunları ve keskin çizgi grafik.",
    "permissions": [],
    "icon_svg": _svg("#22c55e", "<polygon points='16,4 27,10.5 27,21.5 16,28 5,21.5 5,10.5' stroke='C' stroke-width='2'/><path d='M11 19L15 14L18 17L22 12' stroke='#eef2f8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Kripto Portföy & Canlı/Önbellekli Fiyat Panosu (CoinGecko public API + çevrimdışı manuel fiyat girişi)",
      "DCA (Ortalama Maliyet) & Başabaş (Break-Even) PnL Hesaplayıcısı",
      "FOMO Kalkanı İşlem Günlüğü (her alımda 'Neden aldım / Hedef / Stop-Loss' kuralı)",
      "Market Cap Gerçekçilik Karşılaştırıcısı ('X coini BTC piyasa değerine ulaşsa fiyatı ne olur?')",
      "Güvenlik & Seed Phrase Eğitim Kontrol Listesi (asla gerçek seed istemez!)"
    ]
  },
  {
    "number": 86, "id": "hygieia-shield", "name": "Hygieia Shield", "category": "Sağlık",
    "mythological_meaning": "Halk sağlığı, salgın koruması ve hijyen kalkanı",
    "short_description": "Ateş & semptom günlüğü, izolasyon sayacı, aşı/test arşivi ve kapalı ortam havalandırma hesaplayıcı.",
    "description": "COVID-19, grip ve mevsimsel solunum riskleri için sakin, paniksiz kişisel takip ve kapalı alan havalandırma aracı.",
    "theme_dna": "Temiz epidemiyoloji beyazı (#f5f8fb), düşük/orta/yüksek sakin risk rozetleri ve ateş trend grafiği.",
    "permissions": [],
    "icon_svg": _svg("#0ea5e9", "<path d='M16 4L26 8V16C26 22 21.5 26.5 16 28C10.5 26.5 6 22 6 16V8L16 4Z' stroke='C' stroke-width='2'/><path d='M16 11V21M11 16H21' stroke='#eef2f8' stroke-width='2.2' stroke-linecap='round'/>"),
    "features": [
      "Saatlik Ateş (°C), Nabız & Semptom Günlüğü + SVG İyileşme Trend Grafiği",
      "İzolasyon / İyileşme Gün Sayacı & Ev İçi Bulaş Önleme Kontrol Listesi",
      "Aşı, Test & Bağışıklık Tarihli Kişisel Kayıt Kartı",
      "Kapalı Ortam Havalandırma Hesaplayıcısı (oda m², kişi sayısı -> kaç dakikada bir pencere açılmalı)",
      "Kanıta Dayalı Pratik Hijyen & Korunma Kılavuzu"
    ]
  },
  {
    "number": 87, "id": "aegis", "name": "Aegis", "category": "Finans",
    "mythological_meaning": "Zeus ve Athena'nın sarsılmaz koruyucu kalkanı",
    "short_description": "Poliçe kasası (Sağlık/Kasko/DASK/Trafik), bitiş radarı, 3 maddelik teminat özeti ve acil hasar dosyası.",
    "description": "Tüm sigorta poliçelerini tek güvenli kasada toplayan, bitiş tarihlerini izleyen ve kaza/hasar anında adım adım rehberlik eden araç.",
    "theme_dna": "Güven veren derin lacivert (#0f1d36) ve saf beyaz kartlar, kırmızı acil hasar şeridi.",
    "permissions": [],
    "icon_svg": _svg("#3b82f6", "<path d='M16 4L27 8.5V16C27 22.4 22.3 27 16 29C9.7 27 5 22.4 5 16V8.5L16 4Z' stroke='C' stroke-width='2'/><path d='M11 16.5L14.5 20L21.5 12.5' stroke='#eef2f8' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Poliçe Bitiş & Yenileme Radarı (30/15/3 gün kala üstte uyarı)",
      "Karmaşık Poliçeler İçin 3 Maddelik Sade Özet (Neyi Kapsar / Kapsamaz / Limit)",
      "Acil Hasar & Kaza Dosyası Rehberi (çekilecek fotoğraflar, tutanak adımları, tek tık çağrı/not)",
      "Yenileme Dönemi 3 Şirket Teklif & Kapsam Puanlayıcı",
      "Çevrimdışı Poliçe Numarası & Acente Kasası"
    ]
  },
  {
    "number": 88, "id": "athena", "name": "Athena", "category": "Eğitim",
    "mythological_meaning": "Yunan mitolojisinde bilgelik, strateji ve bilimin tanrıçası",
    "short_description": "Feynman tekniği, kendi kurs müfredatını kurma, Cornell not şablonu, aktif hatırlama kartları ve beceri haritası.",
    "description": "Bilimsel öğrenme yöntemlerini (Feynman, Cornell, Active Recall) tek sade akademi çalışma alanında birleştiren öğrenme sistemi.",
    "theme_dna": "Modern akademi beyazı (#f9f8f5), zeytin/çivit vurgular ve temiz bölünmüş Cornell not sütunları.",
    "permissions": [],
    "icon_svg": _svg("#6366f1", "<path d='M16 6L27 11.5L16 17L5 11.5L16 6ZM9 14V22C9 24 12 26 16 26C20 26 23 24 23 22V14' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Feynman Tekniği Modülü ('10 yaşındaki birine 3 cümlede anlat' anlama doğrulaması)",
      "Kendi Kurs & Kaynak Müfredatını İnşa Et (video/kitap/makale maddeleri + % ilerleme halkası)",
      "Aktif Hatırlama (Active Recall) Soru-Cevap Kartı Üreticisi",
      "Klasik Bilimsel Cornell Not Alma Şablonu (Anahtar Kelimeler / Notlar / Sayfa Özeti)",
      "Haftalık Öğrenme Isı Haritası & Beceri Seviyesi"
    ]
  },
  {
    "number": 89, "id": "arete", "name": "Arete", "category": "Eğitim",
    "mythological_meaning": "Antik Yunanca'da mükemmellik, disiplin ve erdem",
    "short_description": "Optik form sınav simülatörü, hata defteri (yanlış soru kütüphanesi), zayıf konu radarı ve net artış grafiği.",
    "description": "DGS, YKS, KPSS ve üniversite sınavları için optik form kronometresi, net analizi ve yanlış soru tekrar sistemi.",
    "theme_dna": "Optik form temizliğinde keskin beyaz (#ffffff) ve antrasit (#111827), kırmızı yanlış/yeşil doğru daireleri.",
    "permissions": [],
    "icon_svg": _svg("#ef4444", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='5' stroke='#eef2f8' stroke-width='1.8'/><circle cx='16' cy='16' r='1.8' fill='C'/>"),
    "features": [
      "Gerçekçi Sınav Kronometresi & Optik Form Simülatörü (4Y=1D kuralı ayarlı, anında net & soru başı saniye)",
      "Hata Defteri (Yanlış Sorular: 'Bilgi Eksiği / Dikkat Hatası / Zaman Yetmedi' sınıflandırması & tekrar modu)",
      "Konu Bazlı Zayıf Halka Radarı (en çok puan kaybettiren ilk 3 konuyu öne çıkarır)",
      "Sınav Günü Geri Sayımı & Deneme Net Artış Çizgi Grafiği",
      "Hızlı Formül & Kritik Bilgi Özet Çekmecesi"
    ]
  },
  {
    "number": 90, "id": "libra", "name": "Libra", "category": "Finans",
    "mythological_meaning": "Finansal denge, ölçüm ve adil değerlendirme terazisi",
    "short_description": "Borç/Gelir (DTI) sağlık ölçeri, erken kapama/ara ödeme tasarruf simülatörü, APR kıyaslama ve amortisman tablosu.",
    "description": "Kredi kararlarını şeffaflaştıran finansal terazi: ay ay anapara/faiz dökümü ve ara ödemenin faiz tasarrufunu hesaplar.",
    "theme_dna": "Şeffaf finansal tablo beyazı (#f8fafc), yeşil/sarı/kırmızı DTI kadranı ve monospaced taksit satırları.",
    "permissions": [],
    "icon_svg": _svg("#10b981", "<path d='M16 6V26M9 26H23M6 12H26M9 12L6 19H12L9 12ZM23 12L20 19H26L23 12Z' stroke='C' stroke-width='1.9' stroke-linejoin='round' stroke-linecap='round'/>"),
    "features": [
      "Borç/Gelir Oranı (DTI) Güvenli/Riskli Sağlık Kadranı",
      "Erken Kapama & Ara Ödeme Faiz Tasarruf Simülatörü",
      "İki Kredi Teklifini Yan Yana Kıyaslama (faiz, dosya masrafı, sigorta ve efektif maliyet)",
      "Ay Ay Anapara vs. Faiz Amortisman Döküm Tablosu",
      "Kredi Notu Güçlendirme Kontrol Listesi"
    ]
  },
  {
    "number": 91, "id": "plutus-growth", "name": "Plutus Growth", "category": "Finans",
    "mythological_meaning": "Uzun vadeli bileşik büyüme ve sabırlı servet yönetimi",
    "short_description": "Enflasyon arındırmalı bileşik getiri makinesi, portföy rebalancing hesaplayıcı, pasif gelir ve yatırım tezi.",
    "description": "Hisse, fon, altın ve mevduat yatırımlarında reel alım gücünü ve hedef oran dengelemesini gösteren sakin varlık panosu.",
    "theme_dna": "Minimalist varlık yönetimi koyu laciverti (#0c1420), zümrüt/altın alan grafikleri ve sakin tipografi.",
    "permissions": [],
    "icon_svg": _svg("#34d399", "<path d='M5 25H27M7 21L13 15L18 18L26 7' stroke='C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/><circle cx='26' cy='7' r='2' fill='#eef2f8'/>"),
    "features": [
      "Bileşik Getiri Gelecek Makinesi (aylık birikim + yıllık getiri + enflasyon -> 5/10/20 yıl nominal vs. REEL değer SVG grafiği)",
      "Varlık Dağılımı & Yeniden Dengeleme (Rebalancing) Al/Sat Tutar Hesaplayıcısı",
      "Enflasyondan Arındırılmış Reel Getiri Analizörü",
      "Temettü & Aylık Ortalama Pasif Gelir Takvimi",
      "Varlık Bazlı Yatırım Tezi Günlüğü ('Neden aldım / Hangi şartta satarım?')"
    ]
  },
  {
    "number": 92, "id": "asclepia", "name": "Asclepia", "category": "Sağlık",
    "mythological_meaning": "Uzaktan şifa, sağlık verisi ve berrak doktor iletişimi",
    "short_description": "Kan tahlili trend defteri (B12/D Vit/Demir), 'Doktora Göster' 1 sayfa özeti, tansiyon/şeker günlüğü.",
    "description": "Uzaktan veya yüz yüze doktor görüşmelerine tüm tahlil trendlerini ve ölçümlerini tek temiz kartta hazırlayan dijital sağlık dosyası.",
    "theme_dna": "Sakinleştirici klinik buz mavisi (#f2f8fc), temiz grafik kartları ve yüksek okunabilirlikli tahlil etiketleri.",
    "permissions": [],
    "icon_svg": _svg("#0284c7", "<rect x='6' y='5' width='20' height='22' rx='4' stroke='C' stroke-width='2'/><path d='M16 10V18M12 14H20M11 22H21' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Tahlil & Kan Değeri Trend Defteri (D Vitamini, B12, Ferritin, HbA1c, TSH -> zaman grafiği & referans aralığı)",
      "Tek Sayfalık 'Doktora Göster' Profesyonel Sağlık Özeti (kopyala/paylaş)",
      "Sabah-Akşam Tansiyon, Nabız & Kan Şekeri Ortalama Günlüğü",
      "Görüşme Öncesi Soru Listesi & Işık/Ses Hazırlık Kontrolü",
      "Ameliyat / İyileşme Süreci Ağrı Skoru & Kontrol Takibi"
    ]
  },
  {
    "number": 93, "id": "hera", "name": "Hera", "category": "Sosyal",
    "mythological_meaning": "Evlilik, sadakat ve uzun vadeli hayat ortaklığı tanrıçası",
    "short_description": "100 kritik yaşam/evlilik sorusu, değer uyumu matrisi, evlilik hazırlık bütçesi ve iletişim rehberi.",
    "description": "Yüzeysel beğeni yerine derin hayat vizyonu uyumuna odaklanan ciddi ilişki ve evlilik planlama rehberi.",
    "theme_dna": "Zarif fildişi (#faf7f2) ve asil gece laciverti (#172554), sade pirinç çizgiler ve okunaklı soru kartları.",
    "permissions": [],
    "icon_svg": _svg("#d4af37", "<circle cx='12.5' cy='16' r='6' stroke='C' stroke-width='2'/><circle cx='19.5' cy='16' r='6' stroke='#eef2f8' stroke-width='2'/>"),
    "features": [
      "Kategorili Kritik Yaşam & Evlilik Soruları Kütüphanesi (Finans, Aile Sınırları, Kariyer, Yaşam Tarzı, Kriz Yönetimi)",
      "İki Kişilik Değer & Yaşam Vizyonu Uyum Matrisi (1-5 puanlama + uyum yüzdesi)",
      "Önemli Günler & Ortak Plan Notları Defteri",
      "Evlilik & Ev Kurma Adım Adım Bütçe Yol Haritası",
      "Sağlıklı Çatışma Çözme & İletişim Kontrol Kartları"
    ]
  },
  {
    "number": 94, "id": "euphrosyne", "name": "Euphrosyne", "category": "Eğlence",
    "mythological_meaning": "Yunan mitolojisinde neşe, şenlik ve zarafet perisi",
    "short_description": "Kişi başı yemek/içecek miktar hesaplayıcı, RSVP & diyet tablosu, kim ne getirecek listesi ve dijital davetiye.",
    "description": "Doğum günü, piknik ve ev buluşmalarını sıfır stresle organize eden, miktar hesaplayıcılı ve davetiyeli parti planlayıcı.",
    "theme_dna": "Dengeli neşeli kartlar (#141522 zemin, sıcak mercan/altın/turkuaz vurgular ve geri sayım başlığı).",
    "permissions": [],
    "icon_svg": _svg("#fbbf24", "<path d='M7 25L13 9L23 19L7 25ZM19 7L21 9M24 11L26 12M16 4V6' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Kişi Başı Yemek, İçecek & Buz Miktar Hesaplayıcı (kişi sayısı ve saat -> pizza, litre içecek, kg atıştırmalık)",
      "Davetli Listesi, RSVP Onayı & Vejetaryen/Alerji Diyet Kısıtları Tablosu",
      "'Kim Ne Getirecek?' Görev Paylaşımı & Ortak Maliyet Bölüşümü",
      "Paylaşılabilir Dijital Davetiye Kartı Üretici (Canvas PNG indir veya metin paylaş)",
      "Saat Saat Etkinlik Akışı & Buz Kırıcı Parti Oyunları Rehberi"
    ]
  },
  {
    "number": 95, "id": "helios", "name": "Helios", "category": "Araçlar",
    "mythological_meaning": "Güneş ve saf ışığın titan tanrısı",
    "short_description": "Endüstriyel fener anahtarı, Mors kodu/SOS flaşörü, kırmızı gece ekran feneri, bisiklet strobe ve oto-kapanma.",
    "description": "Karanlıkta göz almayan endüstriyel mat siyah el feneri: gerçek Camera2 Torch, Mors çevirici ve gece görüşü koruyan ekran ışığı.",
    "theme_dna": "Mat siyah endüstriyel gövde (#08090b), dev dokunsal şalter, kehribar/kırmızı gece ekranı ve pil yüzdesi.",
    "permissions": ["camera"],
    "icon_svg": _svg("#facc15", "<circle cx='16' cy='16' r='6' stroke='C' stroke-width='2.2'/><path d='M16 4V7M16 25V28M4 16H7M25 16H28M7.5 7.5L10 10M22 22L24.5 24.5M24.5 7.5L22 10M10 22L7.5 24.5' stroke='C' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Tek Dokunuşlu Gerçek El Feneri (MACBridge.setTorch + haptik klik hissi & pil yüzdesi)",
      "Uluslararası SOS & Serbest Metinden Mors Kodu Işık Yayınlayıcı",
      "Gece Görüşü Koruyan Kırmızı / Kehribar / Sıcak Beyaz Tam Ekran Feneri (parlaklık kaydırıcılı)",
      "Ayarlanabilir Strobe Frekansı & Bisiklet Arka Güvenlik Işığı Modu",
      "Pil Koruyucu 2/5/15 Dakika Otomatik Kapanma Zamanlayıcısı"
    ]
  },
  {
    "number": 96, "id": "tabula", "name": "Tabula", "category": "Verimlilik",
    "mythological_meaning": "Temiz zihin ve saf yazı levhası (Tabula Rasa)",
    "short_description": "Markdown not defteri, [[Not]] çift yönlü bağlantı & bilgi grafiği, hızlı yakalama, PIN kilidi ve sürüm geçmişi.",
    "description": "Obsidian/Zettelkasten ruhunda, sıcak kâğıt ve koyu mürekkep temalı, çift yönlü bağlantılı kişisel bilgi kasası.",
    "theme_dna": "Sıcak kâğıt (#f9f6ef) ve saf koyu mürekkep (#0f1115) çift mod, pürüzsüz tipografi ve SVG bilgi grafiği.",
    "permissions": [],
    "icon_svg": _svg("#e2e8f0", "<path d='M7 5H21L25 9V27H7V5ZM11 13H21M11 18H21M11 23H17' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "[[Not Adı]] Çift Yönlü Bağlantılar (Backlinks) & İnteraktif SVG Mini Bilgi Grafiği",
      "Tek Satırlık Hızlı Fikir Yakalama (Quick Capture) Kutusu",
      "Canlı Markdown Önizleme (başlık, liste, kod, kontrol listesi) & .md Dışa Aktarma",
      "PIN Korumalı Gizli Not Kilidi & Sabitleme",
      "Kelime/Karakter Sayacı, Tahmini Okuma Süresi & Eski Sürüm Geçmişi"
    ]
  },
  {
    "number": 97, "id": "eos", "name": "Eos", "category": "Verimlilik",
    "mythological_meaning": "Yunan mitolojisinde yeni güne uyandıran şafak tanrıçası",
    "short_description": "Erteleme savar matematik/sallama görevli alarm, şafak aydınlatma, Power Nap (15/26/90 dk) ve 5'li paralel sayaç.",
    "description": "OLED başucu saati estetiğinde güvenilir alarm: uyanma görevleri, yumuşak şafak ışığı ve çoklu mutfak/çalışma zamanlayıcısı.",
    "theme_dna": "OLED gece siyahı (#050608), iri kısık kehribar/kırmızı rakamlar ve gün doğumu gradyan uyandırma ekranı.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#fb923c", "<path d='M6 22H26M9 22A7 7 0 0 1 23 22M16 8V11M8.5 13L10.5 15M23.5 13L21.5 15' stroke='C' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Erteleme Savar Uyanma Görevleri (Alarmı kapatmak için 2 matematik sorusu çözme veya 10 kez sallama/dokunma)",
      "Yumuşak Şafak (Fade-In) Ekran Aydınlatma & Kademeli Artan Web Audio Alarm Melodisi",
      "Tek Dokunuşlu Power Nap (15 dk Zihin, 26 dk NASA, 90 dk Tam Döngü) Hazır Alarmları",
      "5 Dakika Sonra 'Gerçekten Uyandın mı?' Wake-Up Check Teyidi",
      "İsimlendirilebilir 5 Paralel Geri Sayım Zamanlayıcısı (Fırın, Çay, Mola vb.)"
    ]
  },
  {
    "number": 98, "id": "cadmus", "name": "Cadmus", "category": "Araçlar",
    "mythological_meaning": "Alfabeyi ve yazıyı insanlığa getiren kurucu kahraman",
    "short_description": "Metin genişletici (@mail/@iban), 50 kayıtlı pano yöneticisi, özel sembol klavyesi, WPM hız testi ve metin araçları.",
    "description": "Mekanik tuş estetiğinde mobil yazım stüdyosu: kısayol şablonları, aranabilir pano geçmişi ve özel Unicode karakter panosu.",
    "theme_dna": "Minimalist mekanik klavye grisi (#15171c), dokunsal tuş gölgeleri ve net araç üst şeridi.",
    "permissions": [],
    "icon_svg": _svg("#94a3b8", "<rect x='4' y='8' width='24' height='16' rx='3' stroke='C' stroke-width='2'/><path d='M8 13H10M13 13H15M18 13H20M23 13H24M10 19H22' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Kısayol Metin Genişletici (Text Expander: @mail, @iban, @adres yaz -> anında uzun metne dönüşsün)",
      "50 Kayıtlı Aranabilir & Sabitlenebilir Pano Geçmişi (tek tıkla MACBridge.copyText)",
      "Özel Tipografi, Matematik, Bilim & Kaomoji Sembol Panosu (→ ≠ ≈ ± ° ™ • —)",
      "Türkçe/İngilizce Mobil WPM Yazım Hızı & Doğruluk Testi Arenası",
      "Metin Dönüştürücü Araç Çubuğu (BÜYÜK / küçük / Başlık / Boşluk Temizle / Kelime Say)"
    ]
  },
  {
    "number": 99, "id": "fama", "name": "Fama", "category": "Eğlence",
    "mythological_meaning": "Clio Brief / Fama — Gündem, haber ve doğrulanmış bilgi akışı",
    "short_description": "Özgür RSS okuyucu, reklamsız Reader View, 'Sabah 5 Dakika' sakin bülten, Sonra Oku arşivi ve kaynak kıyas.",
    "description": "Kaliteli gazete/dergi tipografisinde tık tuzağından uzak RSS haber okuyucu ve çevrimdışı 'Sonra Oku' arşivi.",
    "theme_dna": "Kaliteli gazete kâğıdı (#f8f6f1), derin siyah serif manşetler ve sıfır görsel gürültü.",
    "permissions": [],
    "icon_svg": _svg("#e2e8f0", "<rect x='5' y='6' width='22' height='20' rx='2' stroke='C' stroke-width='2'/><path d='M9 11H23M9 16H16M9 20H16M19 16H23V21H19V16Z' stroke='#9fb8c6' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Kategori Bazlı RSS & Küratör Bülten Akışı (Teknoloji, Bilim, Kültür, Gastronomi + kendi RSS kaynağını ekle)",
      "Dikkat Dağıtmayan Sade Okuma Modu (Reader View — punto & tema ayarlı)",
      "'Sabah 5 Dakika' Günlük Sakin Özet Akışı (sonsuz kaydırma yerine öz 5 başlık)",
      "Çevrimdışı 'Sonra Oku' (Read-it-Later) Kişisel Makale Arşivi",
      "Bilgi Kirliliği & Kaynak Doğrulama 5 Adımlı Kontrol Kartı"
    ]
  },
  {
    "number": 100, "id": "ludus", "name": "Ludus", "category": "Oyun",
    "mythological_meaning": "Latince'de oyun, strateji, ustalık ve saf keyif meydanı",
    "short_description": "5'li tam oynanabilir 60 FPS mini oyun koleksiyonu: Aegis Reflex, Chrono Grid (2048), Sözcük Labirenti, Orbital Bounce ve Gölge Kararları.",
    "description": "Web Audio prosedürel ses efektli, yüksek skorlu, 100% çevrimdışı 5 farklı tam oynanabilir mobil arcade ve strateji oyunu tek çatıda!",
    "theme_dna": "Modern indie arcade koyu zemin (#090b12), keskin geometrik neon-dengeli 60 FPS Canvas ve tatmin edici haptik ses efektleri.",
    "permissions": [],
    "icon_svg": _svg("#38bdf8", "<rect x='4' y='9' width='24' height='14' rx='7' stroke='C' stroke-width='2'/><path d='M10 13V19M7 16H13' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/><circle cx='20' cy='14.5' r='1.3' fill='#f43f5e'/><circle cx='23' cy='17.5' r='1.3' fill='#34d399'/>"),
    "features": [
      "Oyun 1 — Aegis Reflex: 60 FPS dokunmatik roguelike hayatta kalma arenası + seviye atlayınca 3 güçlendirme seçimi",
      "Oyun 2 — Chrono Grid: Geri alma (Undo) ve Günlük Sabit Tohum (Daily Seed) destekli 2048 taktik bulmacası",
      "Oyun 3 — Sözcük Labirenti: 6 denemeli 5 harfli Türkçe gizli kelime bulma oyunu",
      "Oyun 4 — Orbital Bounce: Açı nişanlayıp toplarla blokları zincirleme kıran fizik tabanlı arcade",
      "Oyun 5 — Gölge Kararları: 4 kaynağı (Halk/Hazine/Ordu/Bilim) dengede tutmaya çalıştığın sola/sağa karar oyunu",
      "Ortak Sistem: Web Audio prosedürel ses efektleri (aç/kapa), yerel yüksek skor tablosu ve haptik geri bildirim"
    ]
  }
]
