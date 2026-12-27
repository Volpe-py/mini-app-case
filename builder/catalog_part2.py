"""Mini App Case Master Catalog — Part 2 (Apps #37 to #68)."""

def _svg(color: str, body: str) -> str:
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32' fill='none'>{body.replace('C', color)}</svg>"

APPS = [
  {
    "number": 37, "id": "koinonia", "name": "Koinonia", "category": "Sosyal",
    "mythological_meaning": "Antik Yunanca'da samimi topluluk ve derin paylaşım bağı",
    "short_description": "Algoritmasız 15 gönderi limitli sakin akış, yakın çevre katmanları, günün tek sorusu ve zaman kapsülü.",
    "description": "Ekran bağımlılığı yaratmayan bilinçli sosyal ağ: kronolojik yakın çevre akışı, gizli beğeni modu ve geleceğe kilitlenen zaman kapsülü.",
    "theme_dna": "Sakin fildişi (#f8f7f4) veya yumuşak gece arduvazı, geniş satır aralıklı sakin günlük estetiği.",
    "permissions": [],
    "icon_svg": _svg("#60a5fa", "<circle cx='16' cy='10' r='3.5' stroke='C' stroke-width='2'/><circle cx='9' cy='21' r='3.5' stroke='#eef2f8' stroke-width='2'/><circle cx='23' cy='21' r='3.5' stroke='#eef2f8' stroke-width='2'/><path d='M13.5 13L11 18M18.5 13L21 18M12.5 21H19.5' stroke='C' stroke-width='1.5'/>"),
    "features": [
      "Sıfır Sonsuz Kaydırma (Günlük 15 Gönderi Sınırı & 'Hepsini Gördün' Bitiş Kartı)",
      "Yakın Çevre Çemberleri (Aile / Yakın Dostlar / Okul-İş ayrı akışlar)",
      "Günün Tek Sorusu Ortak Yanıt Panosu",
      "Beğeni Sayısı Gizli Modu (kıyaslamasız sakin etkileşim)",
      "Gelecek Tarihe Kilitlenen Kişisel Zaman Kapsülü Gönderileri"
    ]
  },
  {
    "number": 38, "id": "mercurius", "name": "Mercurius", "category": "Alışveriş",
    "mythological_meaning": "Roma mitolojisinde ticaret ve alışverişin koruyucu tanrısı",
    "short_description": "Akıllı ürün karşılaştırıcı, taksit vade farkı hesaplayıcı, 14 gün iade/2 yıl garanti cüzdanı ve bütçe koruması.",
    "description": "Bilinçli e-ticaret merkezi: yalnızca farklılaşan özellikleri vurgulayan kıyaslama tablosu, gerçek taksit maliyeti ve garanti kasası.",
    "theme_dna": "Net vitrin beyazı (#ffffff), keskin kömür tipografi ve çivit mavisi (#4f46e5) aksiyon butonları.",
    "permissions": [],
    "icon_svg": _svg("#6366f1", "<path d='M6 8H9L11.5 20H23.5L26 11H10.5' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/><circle cx='13' cy='25' r='1.8' fill='#eef2f8'/><circle cx='22' cy='25' r='1.8' fill='#eef2f8'/>"),
    "features": [
      "Akıllı 3'lü Ürün Karşılaştırma Tablosu (sadece farklılaşan satırları vurgulama toggle'ı)",
      "Peşin vs. 3/6/9/12 Taksit Vade Farkı & Gerçek Faiz Hesaplayıcısı",
      "14 Gün İade & 2 Yıl Garanti Bitiş Takip Cüzdanı",
      "Aylık Alışveriş Limiti & Dürtü Koruması Sepet Uyarıcısı",
      "Kişisel Satıcı/Mağaza Güven & Kara Liste Notları"
    ]
  },
  {
    "number": 39, "id": "daedalus", "name": "Daedalus", "category": "Tasarım",
    "mythological_meaning": "Efsanevi mimar, mühendis ve labirent ustası",
    "short_description": "2D sürükle-bırak oda planlayıcı, 60-30-10 renk paleti çıkarıcı, ergonomi hesaplayıcı ve mobilya bütçesi.",
    "description": "Mimari taslak estetiğinde iç mekân tasarım stüdyosu: gerçek cm ölçekli 2D kuşbakışı oda planlama ve ergonomi denetimi.",
    "theme_dna": "Mimari çizim masası (#101826), ince ızgara çizgileri, beyaz teknik ölçüm okları ve sıcak meşe mobilya blokları.",
    "permissions": ["camera"],
    "icon_svg": _svg("#38bdf8", "<rect x='5' y='5' width='22' height='22' rx='2' stroke='C' stroke-width='2'/><path d='M5 15H17V27M17 5V11' stroke='#eef2f8' stroke-width='1.8'/>"),
    "features": [
      "Ölçekli 2D Kuşbakışı Oda Planlayıcı (en/boy cm gir, koltuk/masa/yatak sürükle, döndür ve geçiş boşluğu ölç)",
      "60-30-10 İç Mekân Duvar/Mobilya Renk Paleti Önizleyici & Uyum Üretici",
      "Altın Oran & Ergonomi Hesaplayıcısı (TV izleme mesafesi, masa-sandalye yüksekliği, halı oranı)",
      "Kamera / Fotoğraf Üzeri Sanal Tablo & Çerçeve Yerleşim Önizleyici",
      "Oda Bazlı Mobilya Alışveriş & Toplam Bütçe Listesi"
    ]
  },
  {
    "number": 40, "id": "vulcan", "name": "Vulcan", "category": "İş",
    "mythological_meaning": "Bağımsız zanaatkâr ve üretici ateş tanrısı",
    "short_description": "Freelancer stüdyo panosu, gerçek saatlik ücret hesabı, teklif/fatura üretici, kapsam kayması kalkanı ve kronometre.",
    "description": "Serbest çalışanlar için kârlılık ve proje yönetim konsolu: canlı kronometre, revizyon sayacı ve tek tıkla profesyonel teklif özeti.",
    "theme_dna": "Modern atölye antrasiti (#121318), kor turuncusu (#ea580c) kronometre vurgusu ve temiz proje kartları.",
    "permissions": [],
    "icon_svg": _svg("#f97316", "<path d='M6 18H26L23 25H9L6 18ZM10 18V11H22V18M16 5V8' stroke='C' stroke-width='2' stroke-linejoin='round' stroke-linecap='round'/>"),
    "features": [
      "Gerçek Saatlik Ücret Hesaplayıcı (hedef gelir, vergi, giderler ve tatil günlerine göre minimum saatlik/proje ücreti)",
      "Tek Tıkla KDV'li Profesyonel Teklif & Fatura Metni/Yazdırılabilir Özet Üretici",
      "Kapsam Kayması (Scope Creep) Ek İş & Ek Ücret Kalkanı",
      "Canlı Proje Kronometresi & Gerçek Kârlılık (Teklif / Harcanan Saat) Göstergesi",
      "Müşteri Revizyon Hakkı Sayacı (örn. 2/3 kullanıldı)"
    ]
  },
  {
    "number": 41, "id": "charon", "name": "Charon", "category": "Ulaşım",
    "mythological_meaning": "Kıyıdan kıyıya taşıyan mitolojik geçiş rehberi",
    "short_description": "Metro/otobüs hat rehberi, çevrimdışı sefer saatleri, abonman kârlılık hesabı, durak alarmı ve son sefer sayacı.",
    "description": "Metro haritası sadeliğinde toplu taşıma asistanı: internetsiz sefer kitapçığı, sonraki araç geri sayımı ve ulaşım kartı bütçesi.",
    "theme_dna": "Vignelli metro haritası estetiği: net beyaz zemin (#f8fafc), canlı renkli hat çizgileri ve kalın durak düğümleri.",
    "permissions": ["location", "notifications"],
    "icon_svg": _svg("#ef4444", "<path d='M6 22L12 10H20L26 22' stroke='C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/><circle cx='12' cy='10' r='2.5' fill='#eef2f8'/><circle cx='20' cy='10' r='2.5' fill='#eef2f8'/><path d='M8 17H24' stroke='#38bdf8' stroke-width='2'/>"),
    "features": [
      "Çevrimdışı Kişisel Sefer Saatleri Cep Kitapçığı + 'Sonraki Araca Kaç Dakika Var?' Canlı Sayacı",
      "'Durağımı Kaçırma' Süre/Durak Yaklaşma Alarmı (titreşim + bildirim)",
      "Ulaşım Kartı Bakiye & Abonman vs. Tek Biniş Kârlılık Hesaplayıcısı",
      "En Hızlı / En Az Yürümeli / En Ucuz Rota Karşılaştırıcısı",
      "Gece Dönüşü Son Sefer Geri Sayım Uyarısı"
    ]
  },
  {
    "number": 42, "id": "aegis-vault", "name": "Aegis Vault", "category": "Medya",
    "mythological_meaning": "Koruyucu kalkan ve güvenli görsel arşivi",
    "short_description": "PIN korumalı gizli fotoğraf kasası, WebP boyut küçültücü, belge/fiş etiketleyici ve depolama analizi.",
    "description": "Minimalist koyu fotoğraf kasası: görselleri cihazda sıkıştırır, PIN arkasında izole saklar ve belge/anı olarak ayırır.",
    "theme_dna": "Derin galeri siyahı (#090b0f), ince gümüş kasa çizgileri ve net MB tasarruf çubuğu.",
    "permissions": [],
    "icon_svg": _svg("#a855f7", "<rect x='5' y='7' width='22' height='18' rx='3' stroke='C' stroke-width='2'/><circle cx='12' cy='13' r='2' fill='#eef2f8'/><path d='M7 22L13 17L17 20L21 15L25 22' stroke='C' stroke-width='1.8' stroke-linejoin='round'/>"),
    "features": [
      "PIN Korumalı Yerel Gizli Fotoğraf & Belge Kasası (izole depolama)",
      "Canvas WebP/JPEG Akıllı Boyut Küçültücü (%60-80 yer tasarrufu + KB kıyaslama)",
      "Belge / Fiş / Ekran Görüntüsü / Anı Hızlı Kategori Ayrıştırıcı",
      "Büyük Boyutlu & Benzer Görsel Temizlik Analizi",
      "Seçili Anıları Tarihli JSON/Görsel Paket Olarak Dışa Aktarma"
    ]
  },
  {
    "number": 43, "id": "calliope", "name": "Calliope", "category": "Eğitim",
    "mythological_meaning": "Destansı edebiyat ve söz sanatının baş ilham perisi",
    "short_description": "E-mürekkep okuyucu, Bionic Reading odak modu, sesli okuyucu (TTS), alıntı kartı ve karakter rehberi.",
    "description": "Sıcak sepya kağıt estetiğinde dikkat dağıtmayan metin/Markdown/kitap okuyucu, okuma hızı hesaplayıcı ve alıntı defteri.",
    "theme_dna": "Göz yormayan sıcak e-mürekkep sepyası (#f5efe2) + gece mürekkebi modu, kusursuz serif satır aralığı.",
    "permissions": [],
    "icon_svg": _svg("#d97706", "<path d='M6 7C10 7 14 8.5 16 11C18 8.5 22 7 26 7V24C22 24 18 25 16 27C14 25 10 24 6 24V7Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Bionic Reading (Kalın İlk Harf Odak) & Ayarlanabilir Punto/Satır Aralığı/Sepya-Gece Temaları",
      "Doğal Sesli Okuyucu (SpeechSynthesis TTS) + Hız Ayarı & Uyku Zamanlayıcısı",
      "Alıntı Defteri & Paylaşılabilir Şık Alıntı Kartı (Canvas PNG indir)",
      "Okuma Hızı (WPM) Ölçer & Kalan Okuma Dakikası Tahmini",
      "Kitap Bazlı Karakter & Terim Sözlüğü + Yerel TXT/MD Dosya Yükleme"
    ]
  },
  {
    "number": 44, "id": "terpsichore", "name": "Terpsichore", "category": "Medya",
    "mythological_meaning": "Ritim, dans ve hareketli sahnenin ilham perisi",
    "short_description": "9:16 dikey klip oynatıcı, A-B döngü & 0.5x inceleme, bilinçli izleme sayacı ve zaman damgalı notlar.",
    "description": "Eğitim ve mikro-bilgi odaklı tam ekran dikey video oynatıcı: belirli 5 saniyeyi A-B döngüsüne alma ve saniye bazlı not düşme.",
    "theme_dna": "Tam ekran sinematik siyah (#060709), yarı saydam ince yan aksiyon kapsülleri ve parlak beyaz kontroller.",
    "permissions": [],
    "icon_svg": _svg("#ec4899", "<rect x='9' y='4' width='14' height='24' rx='3' stroke='C' stroke-width='2'/><polygon points='14,12 20,16 14,20' fill='#eef2f8'/>"),
    "features": [
      "Mikro-Bilgi 9:16 Dikey Akış + Cihazdan Yerel Video Yükleyip Oynatma",
      "A-B Döngü (Loop) & 0.25x / 0.5x / 1x / 1.5x Kare İnceleme Kontrolü",
      "Bilinçli İzleme Sınırı (X video sonra mola hatırlatma kilidi)",
      "Videonun Belirli Saniyesine Zaman Damgalı Kişisel Not Ekleme",
      "Konu Etiketli Koleksiyon Klasörleri & 9:16 Kapak Karesi Yakalama"
    ]
  },
  {
    "number": 45, "id": "eirene", "name": "Eirene", "category": "Sosyal",
    "mythological_meaning": "Barış, toplumsal dayanışma ve ortak fayda tanrıçası",
    "short_description": "Mikro-gönüllülük panosu, somut ihtiyaç eşleştirici, gönüllülük saat günlüğü ve çevrimdışı afet rehberi.",
    "description": "Sivil toplum ve dayanışma projeleri için şeffaf görev, malzeme koordinasyonu ve gönüllülük sertifika günlüğü.",
    "theme_dna": "Umut veren sıcak yeşil (#15803d), temiz beyaz kartlar ve şeffaf etki metrik çubukları.",
    "permissions": [],
    "icon_svg": _svg("#22c55e", "<path d='M16 27C16 27 7 22 7 14C7 9.5 11 6 16 6C21 6 25 9.5 25 14C25 22 16 27 16 27Z' stroke='C' stroke-width='2'/><path d='M12 15L15 18L21 12' stroke='#eef2f8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "15-30 Dakikalık Mikro-Gönüllülük Görev Panosu (çeviri, tasarım, veri, yerel destek)",
      "Şeffaf Somut İhtiyaç & Malzeme Eşleştirici (kitap, koli, kıyafet canlı ilerleme)",
      "Kişisel Gönüllülük Saati & CV İçin Özet Sertifika Günlüğü",
      "Çevrimdışı Afet & Acil Dayanışma Kontrol Listesi",
      "Topluluk Etki & Ulaşılan Kişi Sayacı Panosu"
    ]
  },
  {
    "number": 46, "id": "penates", "name": "Penates", "category": "Yaşam",
    "mythological_meaning": "Roma mitolojisinde ev, bina ve komşuluk koruyucuları",
    "short_description": "Apartman/site aidat bütçesi, arıza bileti, komşu ödünç alet kütüphanesi ve ortak alan rezervasyonu.",
    "description": "Modern apartman ve yurt panosu: şeffaf gelir-gider dağılımı, ortak alan sıra sistemi ve acil bina rehberi.",
    "theme_dna": "Temiz mimari pano (#f4f6f8), arduvaz başlıklar (#334155) ve net durum etiketleri.",
    "permissions": [],
    "icon_svg": _svg("#64748b", "<rect x='6' y='5' width='20' height='22' rx='2' stroke='C' stroke-width='2'/><path d='M11 10H14M18 10H21M11 15H14M18 15H21M14 27V21H18V27' stroke='#eef2f8' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Şeffaf Aidat & Gelir-Gider Dağılım Grafiği (elektrik, temizlik, asansör)",
      "Durum Takipli Arıza & Bakım Bilet Sistemi (Açık / İnceleniyor / Çözüldü)",
      "Komşu Ödünç Alet Kütüphanesi (matkap, merdiven, ütü masası ödünç durumu)",
      "Çakışmasız Ortak Alan (Çamaşırhane / Bahçe / Toplantı) Saat Rezervasyonu",
      "Sessiz Saat Kuralı & Acil Tesisatçı/Elektrikçi/Yönetici Rehberi"
    ]
  },
  {
    "number": 47, "id": "panacea", "name": "Panacea", "category": "Sağlık",
    "mythological_meaning": "Yunan mitolojisinde her derde deva şifa tanrıçası",
    "short_description": "Ev ecza dolabı & SKT alarmı, görsel dozaj takvimi, bitmeden temin uyarısı ve aile profilleri.",
    "description": "Steril eczane düzeninde ilaç stoğu, son kullanma tarihi kontrolü ve sabah-öğle-akşam dozaj takipçisi.",
    "theme_dna": "Steril beyaz (#f6fbf9), eczane yeşili (#059669) ve net dozaj zaman kapsülleri.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#10b981", "<rect x='7' y='11' width='18' height='10' rx='5' transform='rotate(-35 16 16)' stroke='C' stroke-width='2'/><path d='M13 12L19 20' stroke='#eef2f8' stroke-width='2'/>"),
    "features": [
      "Ev Ecza Dolabı Envanteri & Son Kullanma Tarihi (SKT) Kırmızı Alarmı",
      "Sabah-Öğle-Akşam Tok/Aç Dozaj Takvimi ('Aldım / Atladım' kayıtlı)",
      "Kalan Hap Sayısına Göre 5 Gün Önceden Reçete Yenileme Hatırlatıcısı",
      "Reçete Kodu & Yakın Nöbetçi Eczane Hızlı Not Kartı",
      "Çoklu Aile Üyesi Profili (Kendim / Anne-Baba / Çocuk ayrı takvim)"
    ]
  },
  {
    "number": 48, "id": "pygmalion", "name": "Pygmalion", "category": "Tasarım",
    "mythological_meaning": "Eserlerine hayat veren efsanevi heykeltraş ve sanatçı",
    "short_description": "Katmanlı mobil grafik tasarım stüdyosu, hazır oran şablonları, WCAG kontrast denetçisi ve PNG/SVG çıktı.",
    "description": "Koyu nötr tuval üzerinde katmanlı metin/şekil ekleme, hizalama ızgarası, renk uyumu ve yüksek çözünürlüklü dışa aktarma.",
    "theme_dna": "Profesyonel nötr koyu gri stüdyo (#141519), katman çekmecesi, hassas kaydırıcılar ve sade ikon araç çubuğu.",
    "permissions": [],
    "icon_svg": _svg("#38bdf8", "<rect x='6' y='6' width='14' height='14' rx='2' stroke='C' stroke-width='2'/><circle cx='20' cy='20' r='7' stroke='#eef2f8' stroke-width='2' fill='#141519'/>"),
    "features": [
      "Tam Katman (Layer) Yönetimi (Metin, Dikdörtgen, Daire, Çizgi; boyut, renk, opaklık, yukarı/aşağı sıralama, silme)",
      "Altın Oran & Merkez Hizalama Kılavuz Izgarası (Toggle)",
      "Hazır Tuval Oranları (1:1 Post, 4:5 Dikey, 9:16 Story, 16:9 Thumbnail)",
      "Otomatik Renk Uyumu & WCAG Metin Kontrast Oranı Denetçisi",
      "Yüksek Çözünürlüklü PNG & Şeffaf Arka Plan Dışa Aktarma"
    ]
  },
  {
    "number": 49, "id": "clio", "name": "Clio", "category": "Medya",
    "mythological_meaning": "Tarihi ve hikâyeleri kaydedip yaşatan ilham perisi",
    "short_description": "BPM ritim senkronlu slayt videosu, Ken Burns hareket efekti, kinetik başlık, storyboard ve WebM render.",
    "description": "Yatay zaman çizelgeli hikâye/slayt video stüdyosu: fotoğraflardan Ken Burns hareketli ve başlık animasyonlu WebM klip üretir.",
    "theme_dna": "Koyu kurgu stüdyosu (#0f1117), zaman çizelgesi blokları ve sinematik kehribar oynatma imleci.",
    "permissions": [],
    "icon_svg": _svg("#f59e0b", "<rect x='4' y='7' width='24' height='18' rx='3' stroke='C' stroke-width='2'/><path d='M9 7V25M23 7V25M14 13L19 16L14 19V13Z' stroke='#eef2f8' stroke-width='1.7' stroke-linejoin='round'/>"),
    "features": [
      "BPM Ritim Senkronlu Slayt Zaman Çizelgesi (fotoğraf/renk kartı ekle, süre ve geçiş ayarla)",
      "Ken Burns Akıllı Yakınlaştırma & Kaydırma Hareket Efekti",
      "Kinetik Tipografi Başlık & Altyazı Katmanı",
      "Storyboard (Sahne Taslağı) Metin & Seslendirme Planlayıcı",
      "Gerçek Canvas + MediaRecorder WebM Video Render & İndirme"
    ]
  },
  {
    "number": 50, "id": "thoth", "name": "Thoth", "category": "Eğitim",
    "mythological_meaning": "Mısır mitolojisinde dil, yazı ve bilgeliğin tanrısı",
    "short_description": "SM-2 aralıklı tekrar kartları, bağlam boşluk testi (Cloze), TTS telaffuz gölgeleme ve metinden kelime çıkarıcı.",
    "description": "Bilimsel SM-2 algoritmalı sofistike dil öğrenme sistemi: kendi makalenden kelime destesi çıkar ve sesli gölgeleme çalış.",
    "theme_dna": "Zarif akademik koyu zümrüt/krem kartlar, net telaffuz dalga düğmesi ve öğrenme eğrisi çubuğu.",
    "permissions": ["audio"],
    "icon_svg": _svg("#34d399", "<path d='M7 25L12 7L17 25M9 19H15M19 13H26M22.5 10V22M19 22C21 20 24 17 26 13' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Gerçek SM-2 Aralıklı Tekrar (Spaced Repetition) Motoru (Zor/Orta/Kolay ile sonraki tekrar günü hesabı)",
      "Bağlam İçinde Cümle Boşluk Doldurma (Cloze) Alıştırması",
      "Web Speech TTS Telaffuz Dinleme & Hız Ayarı (0.7x / 1.0x)",
      "Kendi Metninden Otomatik Kelime Çıkarıcı (yabancı metni yapıştır, bilmediğin kelimeleri tek tıkla desteye ekle)",
      "Seviye Bazlı (A1-C1) Mikro Diyalog Okuma & Dokun-Çevir Kartları"
    ]
  },
  {
    "number": 51, "id": "oracle", "name": "Oracle", "category": "Yapay Zeka",
    "mythological_meaning": "Delphoi kâhini Pythia — soru, analiz ve diyalog merkezi",
    "short_description": "Çoklu API (BYOK: Gemini/Groq/OpenRouter) sohbet, persona kütüphanesi, sohbet dallandırma ve çevrimdışı araç modu.",
    "description": "Kendi API anahtarlarınla veya tamamen çevrimdışı yerel bilgi/hesaplama komutlarıyla çalışan çok yönlü kişisel asistan.",
    "theme_dna": "Dingin derin lacivert (#0c101a), sol sohbet çekmecesi, net Markdown/kod blokları ve persona rozeti.",
    "permissions": [],
    "icon_svg": _svg("#a78bfa", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='4' stroke='#eef2f8' stroke-width='2'/><path d='M16 3V6M16 26V29M3 16H6M26 16H29' stroke='C' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "BYOK Çoklu API Desteği (Gemini, Groq, OpenRouter — anahtarlar yalnızca yerel cihazda saklanır)",
      "Özel Persona Kütüphanesi (Sokratik Öğretmen, Kod Denetçisi, Şef, Sert Editör + özel persona ekle)",
      "Sohbet Dallandırma (Branching): Herhangi bir mesajdan alternatif dal açma",
      "Tam Çevrimdışı Akıllı Komut Modu (/hesap, /not, /özet, /şifre, /çevir — internetsiz çalışır)",
      "Değişkenli Prompt Şablonları & Tek Tıkla Kod Kopyalama"
    ]
  },
  {
    "number": 52, "id": "bricolage", "name": "Bricolage", "category": "Yaşam",
    "mythological_meaning": "Ev onarımı, pratik çözüm ve ustalık sanatı",
    "short_description": "Arıza teşhis sihirbazı, mevsimsel bakım takvimi, usta defteri, teklif kıyaslama ve vana/sigorta haritası.",
    "description": "Evdeki tesisat, elektrik ve tadilat işlerini kontrol altına alan teknik bakım rehberi ve güvenilir usta arşivi.",
    "theme_dna": "Teknik servis mavisi (#1d4ed8) ve temiz açık gri (#f1f5f9) kontrol kartları.",
    "permissions": [],
    "icon_svg": _svg("#3b82f6", "<path d='M21 7A5 5 0 0 0 14 14L7 21L11 25L18 18A5 5 0 0 0 25 11L22 14L18 10L21 7Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Adım Adım Arıza Teşhis Sihirbazı (sigorta atması, kombi basıncı, tıkanıklık, su sızıntısı güvenli ön kontrol)",
      "Mevsimsel Ev Bakım Takvimi (kombi, klima filtresi, pencere fitili, gider kontrolü)",
      "Güvenilir Usta & İş Geçmişi Defteri (tarih, ücret, telefon, puan)",
      "3 Usta Tadilat Teklif Karşılaştırma Tablosu (malzeme + işçilik)",
      "Acil Su/Doğalgaz Vanası & Sigorta Kutusu Etiket Haritası"
    ]
  },
  {
    "number": 53, "id": "apollo", "name": "Apollo", "category": "Eğlence",
    "mythological_meaning": "Sanat, kültür, müzik ve ışığın tanrısı",
    "short_description": "Birleşik film/dizi/kitap/oyun kuyruğu, bölüm takibi, 4 kriterli eleştirmen puanı ve yıllık Wrapped özeti.",
    "description": "Tüm kültür-sanat tüketimini tek sinematik rafta toplayan kişisel arşiv, ortak izleme kesişimi ve yıllık özet panosu.",
    "theme_dna": "Sinematik antrasit (#101116), sıcak altın (#eab308) puan yıldızları ve rafine poster kartları.",
    "permissions": [],
    "icon_svg": _svg("#eab308", "<circle cx='16' cy='16' r='5.5' stroke='C' stroke-width='2'/><path d='M16 4V8M16 24V28M4 16H8M24 16H28M7.5 7.5L10.5 10.5M21.5 21.5L24.5 24.5M24.5 7.5L21.5 10.5M10.5 21.5L7.5 24.5' stroke='C' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Birleşik 'Sırada Ne Var?' Rafı (Film, Dizi, Kitap, Oyun tek yerde)",
      "Dizi Sezon/Bölüm & Kitap Sayfa İlerleme Takibi (+ Spoiler Gizli Not)",
      "4 Kriterli Eleştirmen Puan Kartı (Senaryo, Atmosfer, Oyunculuk/Oynanış, Tekrar Değeri)",
      "Kişisel Yıllık Kültür Özeti (Wrapped — toplam saat, tür dağılımı)",
      "İki Kişilik Ortak İzleme Kesişimi Karşılaştırıcı"
    ]
  },
  {
    "number": 54, "id": "orpheus", "name": "Orpheus", "category": "Müzik",
    "mythological_meaning": "Liriyle tüm doğayı büyüleyen efsanevi müzisyen",
    "short_description": "Yerel ses oynatıcı, gerçek 10-bant Web Audio ekolayzır, A-B döngü/hız kontrolü, akor/söz notu ve uyku sayacı.",
    "description": "Plak/kaset sadeliğinde çalışan, gerçek 10-bant ekolayzırlı ve müzisyenler için A-B döngü destekli yerel müzik oynatıcısı.",
    "theme_dna": "Sıcak analog vinil siyahı (#111114), turuncu/bakır VU çizgileri ve temiz kaydırmalı ekolayzır.",
    "permissions": [],
    "icon_svg": _svg("#f59e0b", "<path d='M12 22V9L24 6V19' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/><circle cx='9.5' cy='22' r='2.8' stroke='#eef2f8' stroke-width='2'/><circle cx='21.5' cy='19' r='2.8' stroke='#eef2f8' stroke-width='2'/>"),
    "features": [
      "Cihazdan Yerel MP3/WAV/OGG/FLAC Dosyaları Yükleyip Çalma + Çalma Listesi & Demo Sentez Parça",
      "Gerçek 10-Bant Web Audio BiquadFilter Ekolayzır (Rock, Metal, Akustik, Bas, Düz profiller)",
      "Müzisyen A-B Döngü (Loop) & 0.5x–1.5x Hız Kontrolü",
      "Şarkıya Özel Söz (.lrc) & Gitar Akor Notu Alanı",
      "Yumuşak Fade-Out Uyku Zamanlayıcısı & Dinleme Sayacı"
    ]
  },
  {
    "number": 55, "id": "janus-tempo", "name": "Janus Tempo", "category": "Verimlilik",
    "mythological_meaning": "Zaman geçitleri, takvim ve düzenli yaşam döngüleri",
    "short_description": "Zaman bloklamalı takvim, enerji haritası, sınav/hedef geri sayımı, .ics içe/dışa aktarma ve yıllık ısı haritası.",
    "description": "İsviçre tipografisi netliğinde günlük/aylık takvim, 30 dakikalık zaman bloklama ve yıllık yoğunluk ısı haritası.",
    "theme_dna": "İsviçre ızgara beyazı (#fcfcfd), keskin siyah rakamlar ve tek kırmızı (#dc2626) güncel gün çizgisi.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#ef4444", "<rect x='5' y='7' width='22' height='20' rx='3' stroke='C' stroke-width='2'/><path d='M5 13H27M11 4V9M21 4V9' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Aylık Takvim + Günlük Zaman Bloklama (Time-Blocking) Renkli Programı",
      "Doğal Enerji Haritası (Derin Çalışma / Rutin / Dinlenme saat blokları)",
      "Üst Şeritte Sabit Geri Sayım Kilometre Taşları (sınav, teslim, tatil)",
      "Gerçek .ics (iCalendar) Dosyası İçe & Dışa Aktarma",
      "12 Aylık Kuşbakışı Yoğunluk Isı Haritası"
    ]
  },
  {
    "number": 56, "id": "midas", "name": "Midas", "category": "Finans",
    "mythological_meaning": "Değeri dönüştüren ve finansal disiplini simgeleyen dokunuş",
    "short_description": "50/30/20 denge çubuğu, 'Kaç saatime mal oluyor?' dönüştürücü, acil fon (Runway) ve sıfır harcama zinciri.",
    "description": "Keskin siyah-beyaz + zümrüt estetiğinde kişisel nakit akışı, emek-saat dönüştürücü ve kredi kartı vade zekâsı.",
    "theme_dna": "Yüksek kontrastlı finans siyahı (#0b0f13), zümrüt yeşili (#10b981) ve keskin monospaced rakamlar.",
    "permissions": [],
    "icon_svg": _svg("#10b981", "<path d='M5 23L12 15L17 19L26 9M21 9H26V14' stroke='C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "50/30/20 (İhtiyaç/İstek/Birikim) Canlı Denge Çubuğu & Harcama Kaydı",
      "'Bu Bana Kaç Saatime Mal Oluyor?' Saatlik Emek Maliyeti Dönüştürücüsü",
      "Acil Durum Fonu (Runway) Hesaplayıcısı (gelirsiz kaç ay yaşanır)",
      "Kredi Kartı Kesim Günü Zekâsı (bugün hangi kartla alırsan en uzun vade kazanırsın)",
      "Sıfır Harcama (No-Spend) Gün Zinciri Takvimi"
    ]
  },
  {
    "number": 57, "id": "iris-atelier", "name": "Iris Atelier", "category": "Medya",
    "mythological_meaning": "Işık, renk ve fotoğraf düzenleme atölyesi",
    "short_description": "Gerçek Canvas fotoğraf düzenleyici, analog film presetleri, basılı tut Öncesi/Sonrası ve Polaroid damga.",
    "description": "Renk algısını bozmayan nötr gri fotoğraf stüdyosu: ışık/renk kaydırıcıları, analog film profilleri ve özel reçete kaydı.",
    "theme_dna": "Nötr fotoğrafçı koyu grisi (#18181b), hassas tek satır kaydırıcılar ve sade beyaz vurgu.",
    "permissions": [],
    "icon_svg": _svg("#f4f4f5", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='4' stroke='#38bdf8' stroke-width='2'/><path d='M16 6L19 12M26 16L20 19M16 26L13 20M6 16L12 13' stroke='C' stroke-width='1.5'/>"),
    "features": [
      "Gerçek HTML5 Canvas Piksel İşleme (Pozlama, Kontrast, Sıcaklık, Doygunluk, Vinyet, Sepya, Siyah-Beyaz)",
      "Analog Film Presetleri (Portra Sıcak, Velvia Canlı, Ilford Mono, Sinematik Teal-Orange)",
      "Özel Düzenleme Reçetesi (Preset) Kaydetme & Tek Tıkla Uygulama",
      "Basılı Tutarak Anında 'Öncesi / Sonrası' Kıyaslama + Oran Kırpma (1:1, 4:5, 16:9)",
      "Beyaz Galeri / Polaroid Çerçevesi + Tarih İmzası ile PNG İndirme"
    ]
  },
  {
    "number": 58, "id": "kino", "name": "Kino", "category": "Medya",
    "mythological_meaning": "Aion / Kino — Hareketli zamanın sanatsal kurgusu",
    "short_description": "Video kırpma & kesit kurgu, 0.25x-4x hız kontrolü, renk filtresi, 9:16 oran ve milisaniye kare yakalama.",
    "description": "Koyu kurgu ekranında cihazdaki videoları kırpma, hız değiştirme, renk tonlama ve yüksek kaliteli kare (Frame Grab) çıkarma aracı.",
    "theme_dna": "Koyu kurgu masası (#0d0f14), hassas sarı/turkuaz kırpma tutamaçları ve canlı önizleme penceresi.",
    "permissions": [],
    "icon_svg": _svg("#38bdf8", "<rect x='4' y='8' width='18' height='16' rx='3' stroke='C' stroke-width='2'/><path d='M22 13L28 9.5V22.5L22 19V13Z' stroke='#eef2f8' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Cihazdan Video Yükleme + Başlangıç/Bitiş Kesit (Trim) Zaman Çizelgesi",
      "0.25x Ağır Çekimden 4x Hızlandırmaya Hassas Oynatma & Sesi Kısma Kontrolü",
      "Canlı Video Renk Derecelendirme Filtreleri (Kontrast, Sıcaklık, Mono, Sinematik)",
      "Akıllı Kadraj Oran Dönüştürücü Önizlemesi (16:9 / 9:16 / 1:1)",
      "Milisaniye Hassasiyetli Kare Yakalama (Frame Grab -> yüksek çözünürlüklü PNG kaydet)"
    ]
  },
  {
    "number": 59, "id": "echo", "name": "Echo", "category": "Araçlar",
    "mythological_meaning": "Sesi berrakça saklayan ve geri getiren yankı perisi",
    "short_description": "Canlı dalga formlu ses kaydedici, kayıt anında bayrak (bookmark), vokal/ders profilleri ve etiketli arşiv.",
    "description": "Braun / Teenage Engineering esintili minimalist ses kayıt cihazı: canlı frekans dalgası ve saniye damgalı işaretleme.",
    "theme_dna": "Endüstriyel mat gümüş/antrasit (#141518), keskin turuncu (#f97316) kayıt noktası ve canlı Canvas dalga formu.",
    "permissions": ["audio"],
    "icon_svg": _svg("#f97316", "<rect x='12' y='5' width='8' height='14' rx='4' stroke='C' stroke-width='2'/><path d='M8 15A8 8 0 0 0 24 15M16 23V27M12 27H20' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Gerçek MediaRecorder Ses Kaydı + Canlı Canvas Dalga Formu (Waveform) Göstergesi",
      "Kayıt Esnasında Tek Tuşla Zaman Damgalı Bayrak (Bookmark) Ekleme & Direkt O Saniyeye Atlama",
      "Vokal / Ders / Müzik Mikrofon Profilleri (echoCancellation & noiseSuppression toggle)",
      "Hız Ayarlı Oynatıcı (0.8x–2.0x) & Baş/Son Kırpma İşaretçisi",
      "Etiketli, Aranabilir Sesli Fikir Notu Arşivi"
    ]
  },
  {
    "number": 60, "id": "aureus", "name": "Aureus", "category": "Finans",
    "mythological_meaning": "Antik Roma'nın saf altın sikkesi — finansal güven ve disiplin",
    "short_description": "IBAN kasası & QR üretici, net varlık panosu, fatura ödeme takvimi ve tek tuşla gizlilik (Blur) modu.",
    "description": "Özel bankacılık zarafetinde çoklu hesap, IBAN, döviz/altın net varlık ve otomatik ödeme takip konsolu.",
    "theme_dna": "Mat siyah (#0a0b0e), şampanya altını (#d4af37) ince çerçeveler ve ferah varlık kartları.",
    "permissions": [],
    "icon_svg": _svg("#d4af37", "<rect x='4' y='8' width='24' height='16' rx='3' stroke='C' stroke-width='2'/><path d='M4 13H28M9 19H15' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Tek Dokunuşlu IBAN & Hesap Kasası ('IBAN + Ad Soyad' formatlı tek tık kopyala + TR IBAN doğrulama)",
      "Net Varlık (Net Worth) Panosu (Vadesiz, Vadeli, Altın, Döviz - Kart Borçları)",
      "Dekont & Önemli Transfer Not Arşivi",
      "Otomatik Ödeme & Fatura Takvimi (yaklaşan çekim + bakiye yeterlilik uyarısı)",
      "Anlık Gizlilik (Blur) Modu (tek dokunuşla tüm tutarları bulanıklaştırma)"
    ]
  },
  {
    "number": 61, "id": "zephyrus", "name": "Zephyrus", "category": "Yaşam",
    "mythological_meaning": "Yunan mitolojisinde batı rüzgârı ve gökyüzünün habercisi",
    "short_description": "Canlı Open-Meteo hava durumu, 'Ne Giymeliyim?' rehberi, Altın Saat, UV/AQI ve dış mekan aktivite skoru.",
    "description": "Anahtarsız gerçek Open-Meteo hava verisi + çevrimdışı önbellek ile saatlik/7 günlük tahmin ve pratik yaşam rehberi.",
    "theme_dna": "Gökyüzü tonlarına göre yumuşak değişen minimalist tipografik hava ekranı, büyük ince rakamlar.",
    "permissions": ["location"],
    "icon_svg": _svg("#38bdf8", "<path d='M7 18H21A4 4 0 1 0 18 11.2A5.5 5.5 0 0 0 7.5 14A3.5 3.5 0 0 0 7 18Z' stroke='C' stroke-width='2' stroke-linejoin='round'/><path d='M6 23H22M10 26H18' stroke='#eef2f8' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Gerçek Open-Meteo Canlı Veri (şehir seç veya GPS al) + Çevrimdışı Son Önbellek",
      "'Ne Giymeliyim?' Akıllı Katman Rehberi (sıcaklık, rüzgâr ve yağışa göre pratik giyim tavsiyesi)",
      "Fotoğrafçılar İçin Altın Saat (Golden Hour) & Mavi Saat Hesaplayıcı",
      "İki Şehri Yan Yana Canlı Hava Karşılaştırması",
      "Dış Mekan Aktivite Uygunluk Skorları (Koşu, Çamaşır, Bisiklet, Yıldız İzleme)"
    ]
  },
  {
    "number": 62, "id": "vocation", "name": "Vocation", "category": "İş",
    "mythological_meaning": "Minerva Career — Meslek, çağrı ve kariyer pusulası",
    "short_description": "Kanban başvuru boru hattı, ATS CV yapılandırıcı, STAR mülakat provası ve iki teklif net değer kıyaslayıcı.",
    "description": "İş ve staj arayışını düzene sokan sade kariyer konsolu: başvuru aşamaları, mülakat kartları ve brüt-net teklif analizi.",
    "theme_dna": "Temiz editöryal kartlar (#f7f8fa), lacivert Kanban sütunları ve net aşama etiketleri.",
    "permissions": [],
    "icon_svg": _svg("#4f46e5", "<rect x='5' y='9' width='22' height='17' rx='3' stroke='C' stroke-width='2'/><path d='M12 9V6.5C12 5.7 12.7 5 13.5 5H18.5C19.3 5 20 5.7 20 6.5V9M5 15H27' stroke='#eef2f8' stroke-width='1.8'/>"),
    "features": [
      "Kanban İş/Staj Başvuru Boru Hattı (İncelenecek → Başvuruldu → Mülakat → Teklif → Arşiv)",
      "ATS Dostu Sade CV & Ön Yazı Yapılandırıcı (kopyalanabilir/yazdırılabilir temiz çıktı)",
      "Mülakat STAR Yöntemi (Durum-Görev-Eylem-Sonuç) Prova Kartları & Süre Sayacı",
      "İki İş Teklifini Objektif Kıyaslama (Maaş + Yemek + Yol + Uzaktan Çalışma Net Değeri)",
      "7 Gün Sonrası Kibar Takip Mesajı Şablonları"
    ]
  },
  {
    "number": 63, "id": "iris-live", "name": "Iris Live", "category": "İletişim",
    "mythological_meaning": "Görüntülü ve berrak canlı iletişim köprüsü",
    "short_description": "Ayna & ses kontrol lobisi, ekran dolgu ışığı (Ring Light), canlı toplantı notu ve WebRTC oda hazırlayıcı.",
    "description": "Görüntülü görüşme öncesi ve sırası için profesyonel kontrol lobisi, yüz aydınlatma çerçevesi ve entegre toplantı tutanağı.",
    "theme_dna": "Çerçevesiz sinematik koyu zemin (#090b10), alt kapsül kontrolleri ve ayarlanabilir sıcak beyaz dolgu çerçevesi.",
    "permissions": ["camera", "audio"],
    "icon_svg": _svg("#38bdf8", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='4.5' fill='#eef2f8'/><circle cx='24' cy='8' r='2.5' fill='#ef4444'/>"),
    "features": [
      "Canlı Kamera Ayna & Mikrofon VU Seviye Kontrol Lobisi (getUserMedia)",
      "Ekran Dolgu Işığı (Ring Light) Modu (karanlık ortamda yüzü aydınlatan sıcak/soğuk beyaz çerçeve)",
      "Görüşme İçi Hızlı Toplantı Notu & Aksiyon Maddeleri (tek tıkla paylaş)",
      "Düşük Bant 'Sadece Ses' Hızlı Geçişi & Manuel WebRTC Oda Kodu Paylaşımı",
      "Verimli Toplantı Geri Sayım Zamanlayıcısı"
    ]
  },
  {
    "number": 64, "id": "musa", "name": "Musa", "category": "Tasarım",
    "mythological_meaning": "Güzel sanatlar ve yaratıcı estetik ilham perisi",
    "short_description": "Çoklu fırçalı eskiz defteri, radyal simetri/mandala çizimi, fotoğraftan renk paleti çıkarıcı ve günlük çizim istemi.",
    "description": "Sanat galerisi sadeliğinde mobil çizim defteri: kurşun kalem/mürekkep/suluboya uçları, 4-8 eksen simetri ve ilham panosu.",
    "theme_dna": "Sanat galerisi temizliği (#f8f7f5 tuval + mat koyu araç çubuğu), geniş nefes alan çizim alanı.",
    "permissions": [],
    "icon_svg": _svg("#ec4899", "<path d='M6 25L10 17L21 6L26 11L15 22L6 25Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Çoklu Fırça Eskiz Motoru (Kalem, Mürekkep, Fosforlu, Sprey; boyut, opaklık, Undo/Redo, PNG kaydet)",
      "Yatay, Dikey ve 4/6/8 Eksenli Radyal Simetri & Mandala Çizim Modu",
      "Fotoğraftan Anında 5'li Baskın HEX/RGB Renk Paleti Çıkarıcı",
      "Kişisel Renk Kartelası & İlham Notu Panosu (Moodboard)",
      "Yaratıcı Tıkanıklık Açan Günlük 5 Dakikalık Rastgele Tema + Renk Kısıtı İstemi"
    ]
  },
  {
    "number": 65, "id": "pegasus", "name": "Pegasus", "category": "Ulaşım",
    "mythological_meaning": "Kanatlı güç ve sadık yolculuk arkadaşı",
    "short_description": "Çoklu araç garajı, gösterge ikaz ışıkları rehberi, muayene/sigorta/bakım takvimi ve yakıt verimliliği.",
    "description": "Modern araç kokpiti estetiğinde otomobil/motosiklet bakım, sigorta, yakıt tüketimi ve arıza anı protokolü.",
    "theme_dna": "Kokpit mat siyahı (#0c0e12), hız göstergesi beyaz/kırmızı çizgileri ve net ikaz kartları.",
    "permissions": [],
    "icon_svg": _svg("#ef4444", "<path d='M5 20A11 11 0 1 1 27 20' stroke='C' stroke-width='2.2' stroke-linecap='round'/><path d='M16 19L21 12' stroke='#eef2f8' stroke-width='2.2' stroke-linecap='round'/><circle cx='16' cy='19' r='2' fill='C'/>"),
    "features": [
      "Çoklu Araç Garajı (Otomobil/Motosiklet/Bisiklet ayrı profil ve toplam sahip olma maliyeti)",
      "Araç Gösterge İkaz Işıkları Rehberi (Kırmızı=Hemen Dur / Sarı=Servise Git aciliyet koduyla)",
      "Km ve Tarih Bazlı Çift Tetiklemeli Bakım/Muayene/Sigorta/MTV Takvimi",
      "Pompa Fişi Yakıt Girişi -> Canlı L/100km ve TL/km Verimlilik Grafiği",
      "Kaza / Arıza Anı Adım Adım Protokol & Çekici Bilgi Kartı"
    ]
  },
  {
    "number": 66, "id": "hygeia", "name": "Hygeia", "category": "Sağlık",
    "mythological_meaning": "Koruyucu sağlık ve bütünsel zindelik tanrıçası",
    "short_description": "Adımsayar, 90 dk REM sirkadiyen uyku hesaplayıcı, günlük hazırlık skoru, VKİ/BMR ve 20-20-20 göz molası.",
    "description": "Adım, uyku, su ve vücut metriklerini tek bir bütünsel zindelik puanında birleştiren kişisel sağlık panosu.",
    "theme_dna": "Ferah beyaz (#f8fafc) üzerinde hayati renk kodları (kalp mercanı #f43f5e, uyku çiviti #6366f1, adım yeşili #10b981).",
    "permissions": [],
    "icon_svg": _svg("#f43f5e", "<path d='M4 16H10L13 9L17 23L20 16H28' stroke='C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "İvmeölçer Destekli Yerel Adımsayar (+ manuel ekleme, mesafe km & yakılan kalori)",
      "Sirkadiyen 90 Dakikalık Uyku Döngüsü Hesaplayıcısı ('07:30'da dinç uyanmak için yatış saatleri')",
      "Günlük Hazır Oluş (Readiness) Skoru (uyku, su, adım ve stres verisinden 0-100 puan)",
      "Vücut Metrikleri Laboratuvarı (VKİ, Bel/Boy Oranı, BMR Bazal Metabolizma)",
      "Ekran Çalışanları İçin 20-20-20 Göz & Duruş Mola Zamanlayıcısı"
    ]
  },
  {
    "number": 67, "id": "ariadne", "name": "Ariadne", "category": "Ulaşım",
    "mythological_meaning": "Labirentte doğru yolu gösteren efsanevi ip",
    "short_description": "İnternetsiz pusula & kuş uçuşu hedef oku, kişisel yerler atlası, çoklu nokta mesafe/alan ölçer ve GPS hız/rakım.",
    "description": "İnternet çekmeyen doğa yürüyüşü veya şehir keşiflerinde çalışan koordinat pusulası, kişisel yer defteri ve Haversine mesafe ölçer.",
    "theme_dna": "Topoğrafik harita koyu zeytin/lacivert (#0e171e), ince eşyükselti çizgileri ve parlak pusula iğnesi.",
    "permissions": ["location"],
    "icon_svg": _svg("#34d399", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><path d='M16 6V9M16 23V26M6 16H9M23 16H26' stroke='#8b9ab2' stroke-width='1.6'/><polygon points='16,10 19,17 16,15.5 13,17' fill='#ef4444'/>"),
    "features": [
      "İnternetsiz Pusula & 'Kuş Uçuşu' Hedef Oku (DeviceOrientation + kayıtlı koordinata mesafe & yön açısı)",
      "Renkli Etiketli Kişisel Yerler Atlası (Kahveciler, Kamp, Manzara, Otopark — GPS ile anında kaydet)",
      "Çoklu Koordinat Noktası Haversine Mesafe (km) & Poligon Alan (m²) Ölçer",
      "Rota İzini GPX XML Formatında Dışa Aktarma",
      "Anlık GPS Hız Göstergesi (km/sa) & Rakım (Altimetre)"
    ]
  },
  {
    "number": 68, "id": "sideros", "name": "Sideros", "category": "Ulaşım",
    "mythological_meaning": "Demir yollar, istasyonlar ve kesintisiz hatların simgesi",
    "short_description": "Tren/YHT sefer tablosu, vagon/güneş koltuk stratejisi, aktarma tampon hesabı, iniş alarmı ve demiryolu pasaportu.",
    "description": "Klasik tren istasyonu kalkış panosu estetiğinde YHT/banliyö planlama, koltuk yönü rehberi ve çevrimdışı sefer defteri.",
    "theme_dna": "Split-flap tren istasyonu siyahı (#111317), sarı kalkış harfleri (#fbbf24) ve net hat diyagramı.",
    "permissions": ["notifications"],
    "icon_svg": _svg("#fbbf24", "<rect x='8' y='5' width='16' height='18' rx='4' stroke='C' stroke-width='2'/><path d='M8 14H24M11 23L8 27M21 23L24 27' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/><circle cx='12' cy='18.5' r='1.3' fill='C'/><circle cx='20' cy='18.5' r='1.3' fill='C'/>"),
    "features": [
      "Çevrimdışı YHT & Banliyö Sefer Tablosu Defteri (kendi sık hatlarını kaydet + sonraki tren geri sayımı)",
      "Vagon & Koltuk Stratejisi Rehberi (gidiş yönüne ve saate göre güneş almayan taraf + sessiz/prizli koltuk notu)",
      "Aktarma Tampon Süresi Risk Hesaplayıcısı (gecikme payı güvenliği)",
      "İstasyon Yaklaşma & Gece İniş Geri Sayım Alarmı",
      "Kişisel Demiryolu Pasaportu (toplam kat edilen km ve geçilen istasyon günlüğü)"
    ]
  }
]
