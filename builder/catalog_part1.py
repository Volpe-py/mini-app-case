"""Mini App Case Master Catalog — Part 1 (Apps #05 to #36)."""

def _svg(color: str, body: str) -> str:
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32' fill='none'>{body.replace('C', color)}</svg>"

APPS = [
  {
    "number": 5, "id": "heimdall", "name": "Heimdall", "category": "Güvenlik",
    "mythological_meaning": "İskandinav mitolojisinde her şeyi gören ve duyan gök köprüsü nöbetçisi",
    "short_description": "Hareket algılamalı nöbetçi kamera, ses desibel tetikleyicisi, ivmeölçer tuzağı ve caydırıcı siren.",
    "description": "Eski veya mevcut telefonu hareket, ses ve ivmeölçer sensörleriyle akıllı dış çevre güvenlik nöbetçisine dönüştüren komuta paneli.",
    "theme_dna": "Koyu antrasit (#0d1015) güvenlik komuta paneli, yeşil/kehribar/kırmızı LED durum ışıkları, teknik monospaced olay günlüğü.",
    "permissions": ["camera", "audio", "notifications"],
    "icon_svg": _svg("#34d399", "<path d='M16 4L27 9V16C27 22.5 22 27 16 29C10 27 5 22.5 5 16V9L16 4Z' stroke='C' stroke-width='2'/><circle cx='16' cy='16' r='3.5' fill='#eef2f8'/>"),
    "features": [
      "Kamera Hareket Algılama Bölgesi (Motion Zone): Seçili alandaki piksel değişimini izleyip anlık fotoğraf/olay kaydetme",
      "Ses Desibel Eşiği Tetikleyicisi (Web Audio mikrofon seviye grafiği + eşik aşımında alarm)",
      "Caydırıcı Web Audio Siren & Sahte Evde Varlık Işık/Ses Simülasyonu",
      "Kapı/Çekmece İvmeölçer Hareket Tuzağı (DeviceMotion + manuel test tetiği)",
      "Olay Zaman Çizelgesi & OLED Pil Koruma (Karartmalı Nöbet) Modu"
    ]
  },
  {
    "number": 6, "id": "demeter", "name": "Demeter", "category": "Alışveriş",
    "mythological_meaning": "Yunan mitolojisinde bereket, tarım ve hasat tanrıçası",
    "short_description": "Market sepeti, kg/lt birim fiyat dedektifi, tarife göre sepet doldurucu ve bütçe tavan kilidi.",
    "description": "Organik pazar estetiğinde market alışverişi planlama, gizli gramaj oyunlarını yakalayan birim fiyat analizörü ve ev stoğu takipçisi.",
    "theme_dna": "Doğal krem (#f7f4ec), zeytin yeşili (#3f6212) ve taze yaprak kartları, ferah manav/pazar tipografisi.",
    "permissions": [],
    "icon_svg": _svg("#65a30d", "<path d='M16 27V7M16 12C12 12 9 9 9 6C12 6 15 8 16 12ZM16 17C20 17 23 14 23 11C20 11 17 13 16 17Z' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Birim Fiyat (kg/lt) Dedektifi: Farklı gramajlı 2+ ürünü anında kg/lt fiyatına çevirip en kârlısını vurgulama",
      "Tarife Göre Akıllı Sepet: Kişi sayısına göre ölçeklenen hazır yemek tariflerinden tek tıkla sepet doldurma",
      "Akıllı İkame Tercih Kuralları (En ucuz muadil / Aynı marka farklı gramaj / İptal et)",
      "Tazelik & Ev Stoğu Ömür Hatırlatıcısı (süt, yumurta, sebze tüketim geri sayımı)",
      "Bütçe Tavan Kilidi: TL limiti aşıldığında lüks kalemleri işaretleyip alternatif önerme"
    ]
  },
  {
    "number": 7, "id": "hestia", "name": "Hestia", "category": "Yemek",
    "mythological_meaning": "Yunan mitolojisinde ocak, yuva ve sıcak ev yemeği tanrıçası",
    "short_description": "Yemek siparişi, 'Ne Yesem?' karar çarkı, alerjen kalkanı, grup hesap bölücü ve makro şeffaflığı.",
    "description": "Sıcak toprak/terakota tonlarında restoran keşfi, alerjen kalkanı, grup siparişi bölücüsü ve net gerçek maliyet karşılaştırıcısı.",
    "theme_dna": "Sıcak terakota (#c2410c), kırık krem (#faf5ef) ve koyu kahve (#291d18) iştah açıcı sade menü hiyerarşisi.",
    "permissions": [],
    "icon_svg": _svg("#ea580c", "<path d='M16 5C12 10 10 13 10 17C10 20.8 12.7 24 16 24C19.3 24 22 20.8 22 17C22 13 19.5 9.5 16 5Z' stroke='C' stroke-width='2'/><path d='M9 27H23' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "'Ne Yesem?' Karar Çarkı & Ruh Hali/Bütçe/Süre Filtresi (3 saniyede net öneri)",
      "Alerjen & Diyet Kalkanı: Seçili alerjenleri (gluten, fıstık, süt vb.) tüm menüde kırmızı uyarıyla işaretleme",
      "Grup Siparişi & Otomatik Hesap + Kurye/İndirim Payı Bölücü",
      "Sepet Canlı Kalori & Protein/Karbonhidrat/Yağ Makro Özeti",
      "Gerçek Maliyet Sıralayıcı (ürün + getirme ücreti - kupon sonrası net tutar)"
    ]
  },
  {
    "number": 8, "id": "atalanta", "name": "Atalanta", "category": "Yemek",
    "mythological_meaning": "Yunan mitolojisinin en hızlı koşucusu — beklemeden al-git ruhu",
    "short_description": "Sıra beklemeden ön sipariş, tam vaktinde pişirme sayacı, sabah rutini ve sıfır atık termos indirimi.",
    "description": "Kafelerden ve restoranlardan yürüyüş mesafene göre tam vaktinde hazır ön sipariş, yüksek parlaklık QR teslimat kartı ve sabah rutini.",
    "theme_dna": "Dinamik sarı (#eab308) ve mat siyah (#111214) minimal hız şeritleri, büyük teslimat geri sayımı.",
    "permissions": [],
    "icon_svg": _svg("#eab308", "<path d='M7 22L15 8L19 15H25L17 26L14 19H7Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Yürüyüş/Sürüş Süresine Göre 'Tam Vaktinde Pişir' Zamanlama Planlayıcısı",
      "Tek Dokunuşlu Sabah Rutini (Favori kahve/sandviç anında tekrar sipariş)",
      "Canlı Hazırlık Aşaması & Yüksek Kontrastlı QR Teslimat Kartı",
      "Kendi Termosunla Gel (Sıfır Atık İndirimi + kurtarılan plastik bardak sayacı)",
      "Saatlik Yoğunluk Tahmin Barı ve En Hızlı Kafe Filtresi"
    ]
  },
  {
    "number": 9, "id": "vesta", "name": "Vesta", "category": "Emlak",
    "mythological_meaning": "Roma mitolojisinde yuva ve mekan koruyucusu tanrıça",
    "short_description": "AR güneş/cephe pusulası, oda m² hesaplayıcı, ortam gürültü ölçeri ve ev karşılaştırma matrisi.",
    "description": "Mimari çizgili emlak değerlendirme aracı: güneş açısı simülatörü, oda alanı ölçer, ses desibel kaydı, iki evi kıyaslama ve taşınma bütçesi.",
    "theme_dna": "Mimari ozalit mavisi (#0f2942), ince teknik grid çizgileri, cam efektli HUD ölçüm göstergeleri.",
    "permissions": ["camera", "audio"],
    "icon_svg": _svg("#38bdf8", "<path d='M5 15L16 6L27 15V26H5V15Z' stroke='C' stroke-width='2' stroke-linejoin='round'/><rect x='13' y='18' width='6' height='8' stroke='#eef2f8' stroke-width='1.8'/>"),
    "features": [
      "AR Güneş & Cephe Pusulası (Kuzey/Güney/Doğu/Batı cepheye göre yaz-kış güneşlenme saatleri)",
      "Oda Ölçüm & Kat Planı m² Hesaplayıcısı (oda ekle, toplam net/brüt m² çıkar)",
      "Gürültü Desibel & Çekim Gücü Keşif Kaydı (mikrofon desibel testi + ilana ekleme)",
      "İki Evi Yan Yana Objektif Skorlama Matrisi (kira, aidat, ulaşım, güneş, yalıtım)",
      "Taşınma & Tadilat Toplam Bütçe Simülatörü (depozito, emlakçı, nakliye, boya)"
    ]
  },
  {
    "number": 10, "id": "chariot", "name": "Chariot", "category": "Ulaşım",
    "mythological_meaning": "Auriga — Gökyüzündeki araba sürücüsü takımyıldızı",
    "short_description": "Canlı paralel taksimetre doğrulayıcı, gece güvenlik kalkanı, çoklu durak sıralayıcı ve unutulan eşya kartı.",
    "description": "Gece sürüşüne uygun yüksek okunabilirlikli taksi asistanı: canlı taksimetre, plaka/rota güvenlik kartı ve çoklu durak maliyet optimizasyonu.",
    "theme_dna": "Derin gece laciverti (#0c1324) ve taksi kehribarı (#f59e0b), büyük dijital taksimetre rakamları.",
    "permissions": ["location"],
    "icon_svg": _svg("#f59e0b", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><path d='M16 6V16L22 20' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Gerçek Zamanlı Paralel Taksimetre (açılış + km + bekleme tarifesi, canlı kronometre ve mesafe simülasyonu/GPS)",
      "Gece & Yalnız Yolculuk Güvenlik Kalkanı (plaka kaydı, acil rota paylaşım metni, gizli SOS uyarısı)",
      "Çoklu Duraklı Rota & Kişi Başı Ücret Optimize Edici",
      "Havalimanı & Sabit Hat Tarife Rehberi (kayıtlı güzergâh aralıkları)",
      "Unutulan Eşya Hızlı Özet Kartı (son yolculuğun plaka, saat ve güzergâhını tek tıkla kopyala/paylaş)"
    ]
  },
  {
    "number": 11, "id": "iris", "name": "Iris", "category": "Medya",
    "mythological_meaning": "Gökkuşağı ve ışık taşıyıcı haberci tanrıça",
    "short_description": "EXIF konum temizleyici, hedef boyuta akıllı görsel sıkıştırma, filigran damgası ve albüm paketleme.",
    "description": "Fotoğraf ve medya paylaşımını gizlilikle birleştiren kenarlıksız stüdyo: EXIF temizleme, tam MB hedefli sıkıştırma ve filigran ekleme.",
    "theme_dna": "Nötr galeri grisi (#14161b) üzerinde kenarlıksız medya önizleme, yumuşak prizma geçişli ince çizgiler.",
    "permissions": [],
    "icon_svg": _svg("#a78bfa", "<path d='M6 22C6 15.4 10.5 10 16 10C21.5 10 26 15.4 26 22' stroke='C' stroke-width='2.2' stroke-linecap='round'/><path d='M10 22C10 17.6 12.7 14 16 14C19.3 14 22 17.6 22 22' stroke='#38bdf8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "EXIF & GPS Konum Temizleyici (Canvas yeniden kodlama ile tüm gizli kamera/konum verilerini silme)",
      "Hedef Boyuta Akıllı Sıkıştırma (0.5 MB / 1 MB / 2 MB / WhatsApp HD kalite seçici + önce/sonra KB karşılaştırma)",
      "Yarı Saydam İsim/Tarih Filigran Damgası (köşe/çapraz konum + opaklık ayarı)",
      "Etkinlik Ortak Albüm Etiketleyici & Koleksiyon Klasörleri",
      "Doğrudan İndirme / Paylaşım ve Medya Boyut Tasarruf Sayacı"
    ]
  },
  {
    "number": 12, "id": "agora", "name": "Agora", "category": "Alışveriş",
    "mythological_meaning": "Antik Yunan şehir meydanı ve serbest ticaret pazarı",
    "short_description": "İkinci el vitrin, adil fiyat analizörü, yapılandırılmış pazarlık kartı, cihaz kontrol listesi ve takas eşleştirici.",
    "description": "Keskin fiyat etiketli modern ikinci el pazar yeri: objektif kondisyon fiyatlaması, güvenli alım kontrol listeleri ve takas eşleştirme.",
    "theme_dna": "Temiz vitrin beyazı (#f8fafc), keskin siyah (#0f172a) fiyat etiketleri ve zümrüt (#10b981) kondisyon rozetleri.",
    "permissions": [],
    "icon_svg": _svg("#10b981", "<path d='M5 12H27M7 12V24M13 12V24M19 12V24M25 12V24M4 24H28M6 12L16 6L26 12' stroke='C' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Adil İkinci El Fiyat Analizörü (sıfır fiyat, yaş ve A/B/C kondisyona göre önerilen piyasa bandı)",
      "Yapılandırılmış Pazarlık & Karşı Teklif Kartı (tek tıkla teklif geçmişi yönetimi)",
      "Güvenli Buluşma Elektronik/Telefon Kontrol Listesi (IMEI, ekran, pil, kamera, hoparlör adım adım test)",
      "Takas Eşleştirme Panosu ('Elimde var / Arıyorum' çapraz eşleşme bulucu)",
      "İlan Fotoğrafı & Açıklama Hazırlayıcı (kopyalanabilir profesyonel ilan metni üretici)"
    ]
  },
  {
    "number": 13, "id": "plutus", "name": "Plutus", "category": "Finans",
    "mythological_meaning": "Yunan mitolojisinde zenginlik ve adil borç dengesi tanrısı",
    "short_description": "Borç/alacak defteri, enflasyon/altın endeksli değer hesabı, borç sadeleştirici ve kibar hatırlatma üretici.",
    "description": "Arkadaşlar ve aile arası borç ilişkilerini şeffaf ve zarif biçimde yöneten, altın/döviz endeksli borç ve çoklu kişi borç sadeleştirme aracı.",
    "theme_dna": "Sakin koyu orman yeşili (#0f241d), taş grisi (#d6d3cb) yüzeyler ve keskin monospaced bakiye sütunları.",
    "permissions": [],
    "icon_svg": _svg("#34d399", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><path d='M16 10V22M12.5 13.5C12.5 12 14 11 16 11C18 11 19.5 12 19.5 13.5C19.5 15 18 15.8 16 16C14 16.2 12.5 17 12.5 18.5C12.5 20 14 21 16 21C18 21 19.5 20 19.5 18.5' stroke='#eef2f8' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Kibar Ödeme Hatırlatma Mesajı Üretici (Samimi Arkadaş / İş Arkadaşı / Resmi ton seçenekleri + tek tıkla kopyala/paylaş)",
      "Altın / Döviz / Enflasyon Endeksli Borç Hesabı (alındığı günkü gram altın veya kur üzerinden bugünkü güncel değer)",
      "Çoklu Kişi Borç Sadeleştirici (A→B→C borç zincirini minimum transfer sayısına indirgeme algoritması)",
      "Kısmi Ödeme & Taksit Düşüm Çizelgesi",
      "İki Taraflı Onay Makbuzu Özeti (paylaşılabilir temiz metin/ekran makbuzu)"
    ]
  },
  {
    "number": 14, "id": "aether", "name": "Aether", "category": "Araçlar",
    "mythological_meaning": "Gökyüzünü ve görünmez dalgaları dolduran saf hava",
    "short_description": "Anında Wi-Fi QR kartı üretici, canlı ping/hız testi, misafir şifre üretici ve kafe Wi-Fi defteri.",
    "description": "Wi-Fi ağlarını QR ile şıkça paylaşan, gecikme/sinyal notları tutan ve halka açık ağ güvenlik rehberi sunan teknik bağlantı aracı.",
    "theme_dna": "Temiz teknik beyaz (#f3f7f9) ve camgöbeği turkuaz (#0891b2) sinyal dalgası estetiği.",
    "permissions": [],
    "icon_svg": _svg("#06b6d4", "<path d='M6 13C11.5 8 20.5 8 26 13M10 18C13.3 15 18.7 15 22 18M14 23C15.1 22 16.9 22 18 23' stroke='C' stroke-width='2.2' stroke-linecap='round'/>"),
    "features": [
      "Anında Wi-Fi QR Kartı Üretici (saf JS QR çizici + SSID/WPA2/WPA3 misafir kartı)",
      "Canlı Gecikme (Ping) & Oda Bazlı Sinyal Isı Haritası Not Defteri",
      "Güvenli ama Okunabilir Periyodik Misafir Şifresi Üretici",
      "Halka Açık Wi-Fi Güvenlik Kontrol Listesi (HTTPS, DNS, Captive Portal risk skoru)",
      "Kafe & Çalışma Alanı Wi-Fi Defteri (hız, priz puanı ve kayıtlı notlar)"
    ]
  },
  {
    "number": 15, "id": "arachne", "name": "Arachne", "category": "Alışveriş",
    "mythological_meaning": "Yunan mitolojisinin efsanevi usta dokumacısı",
    "short_description": "İkinci el gardırop, giyim başı maliyet hesabı, mezura ölçü kartı, kombin önerici ve su/CO2 tasarrufu.",
    "description": "Moda dergisi zarafetinde gardırop ve ikinci el kıyafet yöneticisi: Cost-Per-Wear analizi, santimetre ölçü kartı ve kumaş bakım çözücü.",
    "theme_dna": "Editorial dergi beji (#f5f0e8), derin antrasit (#1c1917), klasik serif başlıklar ve temiz ölçü çizelgeleri.",
    "permissions": [],
    "icon_svg": _svg("#d6b28c", "<path d='M11 7L16 11L21 7L26 11L23 16L21 15V26H11V15L9 16L6 11L11 7Z' stroke='C' stroke-width='1.8' stroke-linejoin='round'/>"),
    "features": [
      "Giyim Başı Maliyet (Cost-Per-Wear) Analizörü (alış fiyatı, giyilme sayısı ve satış sonrası net maliyet)",
      "Gerçek Santimetre Mezura Ölçü Kartı (göğüs, omuz, boy, bel görsel şablonu)",
      "Kapsül Gardırop & Uyumlu Kombin Önerici (renk/mevsim eşleştirme)",
      "Kumaş & Yıkama Etiketi Sembol Çözücü (tek tıkla ilana bakım notu ekleme)",
      "Sürdürülebilirlik Etkisi Sayacı (ikinci el ile kurtarılan litre su ve kg CO2)"
    ]
  },
  {
    "number": 16, "id": "chiron", "name": "Chiron", "category": "Eğitim",
    "mythological_meaning": "Kahramanları yetiştiren bilge öğretmen",
    "short_description": "Özel ders yönetimi, vektörel beyaz tahta, öğrenci ders paketi defteri, Pomodoro ve konu hakimiyet matrisi.",
    "description": "Öğretmenler ve öğrenciler için dikkat dağıtmayan çalışma odası: çizilebilir beyaz tahta, ders paketi/ücret takibi ve müfredat ilerleme haritası.",
    "theme_dna": "Kırık çalışma kağıdı (#fbfaf6), ince kareli defter kılavuzu, lacivert mürekkep (#1e3a5f) ve fosforlu sarı vurgular.",
    "permissions": [],
    "icon_svg": _svg("#3b82f6", "<rect x='4' y='6' width='24' height='16' rx='2.5' stroke='C' stroke-width='2'/><path d='M10 26L14 22H18L22 26M9 12H18M9 16H15' stroke='#eef2f8' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Dahili Vektörel Beyaz Tahta (kalem, fosforlu kalem, silgi, kareli/çizgili arka plan, PNG indirme)",
      "Öğrenci Ders Saati, Kalan Paket Hakkı & Ücret Defteri",
      "Tek Tıkla Ders Özeti & Ödev Mesajı Üretici (kopyala/paylaş)",
      "Ders İçi 40+10 / 25+5 Senkron Odak Kronometresi",
      "Renkli Konu Hakimiyet Matrisi (Anlaşıldı / Tekrar Gerekli / İşlenmedi)"
    ]
  },
  {
    "number": 17, "id": "kairos", "name": "Kairos", "category": "Verimlilik",
    "mythological_meaning": "Yunan mitolojisinde doğru ve kritik anın tanrısı",
    "short_description": "Türkçe doğal dil ayrıştırıcılı hatırlatıcı, bağlam etiketleri, akıllı erteleme ve ısrarcı kritik uyarı.",
    "description": "Sıfır karmaşalı, hızlı girişli akıllı hatırlatma yöneticisi: 'Yarın akşam 8'de...' metnini otomatik çözer ve erteleme alışkanlığını analiz eder.",
    "theme_dna": "Keskin minimalist zamansal akış (#0e1116 zemin, buzul beyazı kartlar, mercan #fb7185 kritik zaman çizgisi).",
    "permissions": ["notifications"],
    "icon_svg": _svg("#fb7185", "<circle cx='16' cy='17' r='9.5' stroke='C' stroke-width='2'/><path d='M16 12V17L20 19M12 4H20' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Türkçe Doğal Dil Ayrıştırıcı ('Yarın 20:00 su faturası', '2 saat sonra ilaç' ifadelerinden otomatik saat/tarih çıkarma)",
      "Bağlam Bazlı Akıllı Listeler (Eve Varınca, Markette, Bilgisayarda, Dışarıda)",
      "Tek Dokunuşlu Erteleme Profilleri (+15 dk, Bu Akşam, Yarın Sabah, Hafta Sonu)",
      "Israrcı Kritik Uyarı Modu (tamamlanana kadar canlı tekrar hatırlatma + bildirim)",
      "Erteleme Alışkanlığı Analiz Grafiği (en çok hangi saat diliminde erteliyorsun)"
    ]
  },
  {
    "number": 18, "id": "eros", "name": "Eros", "category": "Sosyal",
    "mythological_meaning": "Çekim, sevgi ve anlamlı bağ tanrısı",
    "short_description": "Yavaş tanışma (Slow-Reveal), buz kırıcı ikilem kartları, değer uyumu pusulası ve ilk buluşma güvenlik çek-ini.",
    "description": "Yüzeysel kaydırma yerine ortak değerlere ve derin sohbete odaklanan, güvenli buluşma çek-ini ve 3 aktif sohbet kuralı içeren tanışma uygulaması.",
    "theme_dna": "Sıcak şampanya/gül kurusu (#be185d / #f9f3f0) zarif kartlar, sakin tipografi ve radar uyum grafiği.",
    "permissions": [],
    "icon_svg": _svg("#f472b6", "<path d='M16 26C16 26 6 19.8 6 12.5C6 9 8.7 6.5 11.8 6.5C13.7 6.5 15.2 7.5 16 9C16.8 7.5 18.3 6.5 20.2 6.5C23.3 6.5 26 9 26 12.5C26 19.8 16 26 16 26Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Yavaş Tanışma (Slow-Reveal) Profilleri: Sohbet mesaj sayısı arttıkça profil detaylarının kademeli açılması",
      "Buz Kırıcı Mikro Oyunlar (2 Soru / 1 İkilem — 'Hangisini Seçersin?' etkileşimli kartları)",
      "İlk Buluşma Güvenlik Çek-İn Sayacı (konum/saat + acil kişi paylaşım kartı)",
      "Kırmızı/Yeşil Bayrak Değer Uyumu Radar Grafiği (SVG görsel karşılaştırma)",
      "Ghosting Önleyici Bilinçli 3 Aktif Sohbet Limiti"
    ]
  },
  {
    "number": 19, "id": "symposium", "name": "Symposium", "category": "Sosyal",
    "mythological_meaning": "Antik Yunan'da fikir, felsefe ve derin tartışma şöleni",
    "short_description": "İç içe tartışma forumu, Lehte/Aleyhte Çelik Adam sütunları, kaynak rozeti ve 5 sn soğuma sayacı.",
    "description": "Tipografi merkezli, kutuplaşmayı azaltan akıllı tartışma platformu: argümanları kanıt rozetiyle ve iki sütunlu dengeyle sunar.",
    "theme_dna": "Akademik taş kağıdı (#f4f2ed) ve kömür mürekkebi (#18181b), serif başlıklar, net ağaç girintileri.",
    "permissions": [],
    "icon_svg": _svg("#818cf8", "<path d='M5 8H27M5 14H22M9 20H27M9 26H20' stroke='C' stroke-width='2.2' stroke-linecap='round'/>"),
    "features": [
      "Çelik Adam (Steelman) İki Sütun Modu: Lehte ve Aleyhte en güçlü argümanları yan yana görme",
      "Kaynak & Kanıt Rozeti: URL veya referans eklenen yorumları otomatik doğrulama rozetiyle öne çıkarma",
      "Otomatik TL;DR Tartışma Özeti Kartı (en yüksek oy alan ilk 3 argüman üstte)",
      "5 Saniyelik Soğuma (Cool-down) Gönderim Kilidi (opsiyonel bilinçli yanıt modu)",
      "Çevrimdışı Okuma Arşivi & İç İçe Dallanan Yorum Ağacı"
    ]
  },
  {
    "number": 20, "id": "harmonia", "name": "Harmonia", "category": "Alışveriş",
    "mythological_meaning": "Uyum, denge ve birlikte karar tanrıçası",
    "short_description": "A mı B mi canlı ürün oylaması, ortak hediye kumbarası, fiyat hedefi ve 48 saat pişmanlık rafı.",
    "description": "Arkadaşlarla ortak alışveriş kararları, hediye kumbarası ve dürtüsel harcamayı frenleyen 48 saat soğutma listesi.",
    "theme_dna": "Asimetrik galeri kartları, yumuşak taş beyazı (#f6f5f2) ve adaçayı/mürdüm (#6d28d9) vurgu rozetleri.",
    "permissions": [],
    "icon_svg": _svg("#c084fc", "<circle cx='12' cy='16' r='6.5' stroke='C' stroke-width='2'/><circle cx='20' cy='16' r='6.5' stroke='#eef2f8' stroke-width='2'/>"),
    "features": [
      "İki Ürün Arasında Canlı Oylama (A mı B mi? yan yana fiyat/artı/eksi oylama kartı)",
      "Ortak Hediye Kumbarası (toplam tutar, kişi başı pay ve ödeyenler takibi)",
      "Hedef Fiyat Takipçisi & İndirim Alarmı",
      "Temalı Stil & Ev Kurma Koleksiyon Panoları",
      "48 Saat Pişmanlık Filtresi (dürtüsel alışverişleri 48 saat geri sayımlı bekleme rafına alma)"
    ]
  },
  {
    "number": 21, "id": "nike", "name": "Nike", "category": "Spor",
    "mythological_meaning": "Yunan mitolojisinde zaferin kanatlı tanrıçası",
    "short_description": "Fantezi spor kadro kurucu, xPts form analizörü, kaptanlık risk simülatörü ve mini arkadaş ligi.",
    "description": "Stadyum skorbordu estetiğinde bütçeli fantezi kadro yönetimi, beklenen puan (xPts) ve kaptanlık risk simülasyonu.",
    "theme_dna": "Gece stadyumu koyu zemin (#090d12), çim yeşili (#22c55e) ve skorbord kehribarı (#f59e0b) istatistik barları.",
    "permissions": [],
    "icon_svg": _svg("#22c55e", "<path d='M7 24L13 8L18 17L25 10L21 24H7Z' stroke='C' stroke-width='2' stroke-linejoin='round'/>"),
    "features": [
      "Bütçeli Fantezi Kadro Kurucu (Futbol / Basketbol / E-Spor branş şablonları)",
      "Oyuncu Form & xPts (Beklenen Puan) Analizörü",
      "Kaptanlık Risk Simülatörü (Güvenli Kaptan vs. Sürpriz Differential puan etkisi)",
      "Bütçe Optimizasyon Yardımcısı (en yüksek puan/milyon verimli yedek önerileri)",
      "Mini Arkadaş Ligi & Haftalık Maç Simülasyon Tablosu"
    ]
  },
  {
    "number": 22, "id": "thespis", "name": "Thespis", "category": "Eğlence",
    "mythological_meaning": "Antik Yunan tiyatrosunun ilk oyuncusu ve sahne ruhu",
    "short_description": "Etkinlik bileti, interaktif koltuk görüş açısı haritası, çevrimdışı QR bilet cüzdanı ve anı koçanı.",
    "description": "Fiziksel delikli bilet koçanı estetiğinde etkinlik keşfi, koltuk görüş puanlayıcı ve dijital hatıra arşivi.",
    "theme_dna": "Koyu tiyatro kadifesi (#141118), sıcak fildişi bilet koçanı kartları ve pirinç (#d4a359) sahne vurguları.",
    "permissions": [],
    "icon_svg": _svg("#d4a359", "<path d='M5 10H27V14C25.5 14 25.5 18 27 18V22H5V18C6.5 18 6.5 14 5 14V10Z' stroke='C' stroke-width='2' stroke-linejoin='round'/><path d='M12 10V22' stroke='#eef2f8' stroke-width='1.5' stroke-dasharray='2 2'/>"),
    "features": [
      "İnteraktif Salon Koltuk Haritası & Sahneye Görüş Açısı/Fiyat-Performans Puanlayıcısı",
      "Çevrimdışı Bilet Kasası (tek tıkla tam parlak yüksek kontrastlı QR/Barkod görünümü)",
      "Etkinlik Geri Sayımı & Kapı Açılışına Göre Evden Çıkış Planlayıcısı",
      "Fiyat/Performans En İyi Koltuk Önericisi",
      "Anı Koçanı Arşivi (gidilen konser/tiyatro biletlerine puan ve hatıra notu ekleme)"
    ]
  },
  {
    "number": 23, "id": "odysseus", "name": "Odysseus", "category": "Seyahat",
    "mythological_meaning": "Destansı yolculukların bilge gezgini ve rota ustası",
    "short_description": "Seyahat planlayıcı, iklim bazlı akıllı valiz listesi, çoklu döviz defteri ve acil taksici kartı.",
    "description": "Pasaport damgaları ve harita konturlarından ilham alan eksiksiz gezi yöneticisi: gün gün rota, valiz listesi ve döviz harcama takibi.",
    "theme_dna": "Sıcak seyahat kremi (#f6f1e7), petrol mavisi (#155e75) ve pas turuncusu (#c2410c) pasaport damga estetiği.",
    "permissions": [],
    "icon_svg": _svg("#0e7490", "<circle cx='16' cy='16' r='11' stroke='C' stroke-width='2'/><polygon points='16,8 19,16 16,24 13,16' fill='#eef2f8'/>"),
    "features": [
      "İklim, Gün Sayısı & Aktiviteye Göre Otomatik Akıllı Valiz Checklist'i",
      "Çoklu Para Birimi Harcama Defteri (EUR/USD/GBP -> anında TL bütçe toplamı)",
      "Çevrimdışı Acil Seyahat & Taksiciye Gösterme Kartı (büyük puntolu otel adresi + acil numaralar)",
      "Gün Gün Kronolojik Rota & Durak Zaman Çizelgesi",
      "Gezi Günlüğü & Ziyaret Edilen Şehirler İstatistik Pasaportu"
    ]
  },
  {
    "number": 24, "id": "herakles", "name": "Herakles", "category": "Spor",
    "mythological_meaning": "Güç, dayanıklılık ve 12 görev kahramanı",
    "short_description": "Antrenman & boks raund zamanlayıcısı, kas ısı haritası, 1RM hesaplayıcı, tempo metronomu ve plaka hesabı.",
    "description": "Terli ellerle kolay basılan spor kronometresi estetiğinde ağırlık, vücut ağırlığı ve boks raund antrenman takipçisi.",
    "theme_dna": "Yüksek kontrastlı spor siyahı (#0a0c10), elektrik lime (#84cc16) veya ateş turuncusu (#f97316) iri rakamlar.",
    "permissions": [],
    "icon_svg": _svg("#f97316", "<path d='M6 12V20M9 10V22M23 10V22M26 12V20M9 16H23' stroke='C' stroke-width='2.4' stroke-linecap='round'/>"),
    "features": [
      "Ağırlık + Vücut Ağırlığı + Boks Raund Modu (3 dk çalışma / 1 dk dinlenme Web Audio gong sesiyle)",
      "İnteraktif SVG Kas Grubu Isı Haritası (son 7 günde çalışan vs. dinlenen kaslar)",
      "1RM (Tek Tekrar Maksimum) & Toplam Hacim İlerleme Grafiği",
      "Sesli/Titreşimli Tempo (TUT) Metronomu (3-1-2 ritmi)",
      "Bar Plaka Hesaplayıcısı (hedef kg için her iki yana takılacak 20/15/10/5/2.5 kg plakalar)"
    ]
  },
  {
    "number": 25, "id": "nirvana", "name": "Nirvana", "category": "Sağlık",
    "mythological_meaning": "Shanti / Nirvana — Derin dinginlik, nefes ve iç huzur",
    "short_description": "Çoklu nefes ritmi çemberi, gerçek Web Audio ortam sesi mikseri, zihin boşaltma ve esneme akışları.",
    "description": "Organik formlar ve nefesle genişleyen çember eşliğinde haptik nefes rehberi, katmanlı doğa/gürültü ses mikseri ve yoga esneme akışları.",
    "theme_dna": "Organik adaçayı (#3d5a4c), sıcak kum (#f3efe8) ve yumuşak lavanta geçişleri, dingin nefes çemberi.",
    "permissions": [],
    "icon_svg": _svg("#6ee7b7", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='1.8' stroke-dasharray='4 3'/><circle cx='16' cy='16' r='5' fill='C' opacity='0.35'/><circle cx='16' cy='16' r='2.5' fill='#eef2f8'/>"),
    "features": [
      "Çoklu Nefes Teknikleri (Box 4-4-4-4, 4-7-8 Uyku, Wim Hof) + göz kapalı haptik titreşim sinyali",
      "Gerçek Web Audio Katmanlı Ortam Sesi Mikseri (Yağmur, Kahverengi/Pembe Gürültü, Rüzgâr, Tibet Çanağı)",
      "Zihin Boşaltma (Brain Dump): 3 düşünceyi yazıp süzülerek bırakma animasyonu",
      "Masa Başı / Boyun / Bel Esneme (Asana) 5-10-15 dk Zamanlı Akış Kartları",
      "Öncesi/Sonrası Stres Nabzı & Haftalık Dinginlik Eğrisi"
    ]
  },
  {
    "number": 26, "id": "hebe", "name": "Hebe", "category": "Sağlık",
    "mythological_meaning": "Yunan mitolojisinde gençlik, zindelik ve metabolik denge tanrıçası",
    "short_description": "Türk mutfağı kalori/makro takibi, hareketli ortalama kilo grafiği, aralıklı oruç (16:8) ve esnek bütçe.",
    "description": "Temiz nane ve beyaz halka göstergeli beslenme koçu: porsiyon veritabanı, su/kilo trendi ve kalan makroya göre öğün önerici.",
    "theme_dna": "Ferah nane (#10b981) ve klinik beyaz (#f7faf9), SVG halka makro göstergeleri ve temiz yemek kartları.",
    "permissions": [],
    "icon_svg": _svg("#10b981", "<circle cx='16' cy='16' r='10' stroke='#263238' stroke-width='2.5'/><path d='M16 6A10 10 0 1 1 7.5 21' stroke='C' stroke-width='2.8' stroke-linecap='round'/>"),
    "features": [
      "Türk Mutfağı Porsiyon Veritabanı (kepçe, dilim, kase hızlı giriş + özel yemek ekleme)",
      "Hareketli Ortalama Kilo Trend Grafiği (günlük ödem dalgalanmalarını yumuşatan SVG çizgi)",
      "Aralıklı Oruç (16:8 / 18:6 / 20:4) Canlı Zamanlayıcısı & Metabolik Faz Göstergesi",
      "Kalan Makroya Göre Pratik Öğün Önerici",
      "Esnek Haftalık Kalori Bütçesi & Su Bardak Takibi"
    ]
  },
  {
    "number": 27, "id": "chronos", "name": "Chronos", "category": "Verimlilik",
    "mythological_meaning": "Zamanın, düzenin ve tarihsel kayıtların efendisi",
    "short_description": "Çok amaçlı seyir defteri, otomatik tüketim/birim maliyet hesabı, bakım eşikleri ve CSV/JSON dışa aktarma.",
    "description": "Araç yakıt/km, iş vardiyası, mutfak reçetesi veya 3D baskı deneyleri için özelleştirilebilir teknik seyir defteri.",
    "theme_dna": "Klasik mühendislik kayıt çizelgesi (#111418 zemin, kehribar sütun başlıkları, monospaced sayısal hizalama).",
    "permissions": [],
    "icon_svg": _svg("#f59e0b", "<rect x='6' y='5' width='20' height='22' rx='3' stroke='C' stroke-width='2'/><path d='M10 11H22M10 16H22M10 21H17' stroke='#eef2f8' stroke-width='1.8' stroke-linecap='round'/>"),
    "features": [
      "Çoklu Defter Şablonları (Araç Yakıt/Km, Vardiya Saati, Reçete Denemesi, Özel Defter)",
      "Otomatik Birim Maliyet & Ortalama Tüketim (L/100km, TL/km, saatlik ortalama)",
      "Etiketli & Notlu Kronolojik Giriş + Hızlı Filtreleme",
      "Tek Tıkla CSV / JSON / Markdown Rapor Dışa Aktarma",
      "Sayaç Bazlı Periyodik Bakım Eşiği Uyarıları (ör. her 10.000 km yağ değişimi)"
    ]
  },
  {
    "number": 28, "id": "dionysos", "name": "Dionysos", "category": "Yemek",
    "mythological_meaning": "Ziyafet, gastronomi ve misafirperverlik tanrısı",
    "short_description": "Restoran masa rezervasyonu, interaktif masa konumu seçici, grup RSVP ve gastronomi tadım defteri.",
    "description": "Fine-dining menü zarafetinde masa rezervasyonu, özel gün/alerji kartı, grup katılım onayı ve kişisel tadım günlüğü.",
    "theme_dna": "Krem menü kâğıdı (#f8f3eb), derin şarap bordosu (#7f1d1d), ince pirinç çizgiler ve klasik serif başlıklar.",
    "permissions": [],
    "icon_svg": _svg("#b91c1c", "<path d='M10 6H22L20.5 14C20 17 18.2 19 16 19C13.8 19 12 17 11.5 14L10 6ZM16 19V26M12 26H20' stroke='C' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "İnteraktif SVG Restoran Kroki & Masa Seçici (Pencere, Bahçe, Şef Masası, Sessiz Köşe)",
      "Özel Gün, Alerji & Masa Notu Kartı",
      "Grup Katılım (RSVP) Listesi & Otomatik Kişi Sayısı Güncelleyici",
      "Kişisel Gastronomi Tadım Defteri (Yemek/Servis/Ambiyans/Fiyat 4'lü puanlama)",
      "Esnek Saat (+-30 dk) Boş Masa Alternatif Önerici"
    ]
  },
  {
    "number": 29, "id": "asklepios", "name": "Asklepios", "category": "Sağlık",
    "mythological_meaning": "Antik Yunan tıp ve şifa tanrısı",
    "short_description": "Doktora hazırlık semptom kartı, acil sağlık kimliği (ICE), branş rehberi ve muayene soru defteri.",
    "description": "Klinik netlikte sağlık görüşmesi hazırlık asistanı (bilgilendirme amaçlıdır, tıbbi teşhis yerine geçmez).",
    "theme_dna": "Steril klinik beyaz (#f5f9fc) ve güven veren tıbbi mavi (#0369a1), net acil durum kırmızı şeridi.",
    "permissions": [],
    "icon_svg": _svg("#0ea5e9", "<rect x='5' y='5' width='22' height='22' rx='6' stroke='C' stroke-width='2'/><path d='M16 10V22M10 16H22' stroke='#eef2f8' stroke-width='2.6' stroke-linecap='round'/>"),
    "features": [
      "Tek Sayfalık Doktora Hazırlık Semptom Kartı (başlangıç, 1-10 şiddet, tetikleyiciler, mevcut ilaçlar -> paylaşılabilir özet)",
      "Acil Sağlık Kimliği (ICE): Kan grubu, alerjiler, kronik durumlar ve acil kişi hızlı kartı",
      "Şikâyete Göre Doğru Poliklinik/Branş Yönlendirme Rehberi",
      "Aktif İlaç & Reçete Dozaj Çizelgesi",
      "Muayene Soruları & Doktor Tavsiyeleri Not Defteri"
    ]
  },
  {
    "number": 30, "id": "aphrodite", "name": "Aphrodite", "category": "Yaşam",
    "mythological_meaning": "Güzellik, zarafet ve kişisel bakım tanrıçası",
    "short_description": "Saç/bakım geçmişi günlüğü, sabah-akşam rutin & içerik çakışma uyarısı, ürün PAO (6M/12M) sayacı.",
    "description": "Minimalist spa estetiğinde kişisel bakım asistanı: kesim/boya kodları, kozmetik ömrü takibi ve hizmet bütçe hesaplayıcısı.",
    "theme_dna": "Yumuşak spa kumu (#f7f2ee), gül kurusu (#9d4c65) ve sakin kömür metinler, ferah rutin kartları.",
    "permissions": [],
    "icon_svg": _svg("#ec4899", "<circle cx='16' cy='13' r='6.5' stroke='C' stroke-width='2'/><path d='M16 19.5V27M12.5 23.5H19.5' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "Saç/Sakal/Bakım Geçmişi Günlüğü (kesim numarası, boya kodu, kuaför ve memnuniyet notu)",
      "Sabah/Akşam Cilt Bakım Rutini & Çakışan Aktif İçerik Uyarıcısı (Retinol + AHA/BHA + C Vitamini)",
      "Kozmetik PAO (6M/12M/24M) Kapağı Açılma & Bozulma Tarihi Sayacı",
      "Hizmet Süresi & Paket Bütçe Hesaplayıcısı",
      "Periyodik Bakım Randevu Hatırlatıcı"
    ]
  },
  {
    "number": 31, "id": "bacchus", "name": "Bacchus", "category": "Yemek",
    "mythological_meaning": "Bağbozumu, şarap ve tadım kültürü tanrısı",
    "short_description": "18+ yaş kapılı içecek & yemek eşleştirme sommelieri, ev barı kokteyl rehberi, mahzen defteri ve soğutma sayacı.",
    "description": "Koyu meşe ve bordo mahzen estetiğinde tadım günlüğü, evdeki malzemelere göre kokteyl rehberi ve bilinçli tüketim takipçisi.",
    "theme_dna": "Koyu meşe mahzeni (#181113), şarap bordosu (#9f1239) ve sıcak pirinç (#d4a359) aroma göstergeleri.",
    "permissions": [],
    "icon_svg": _svg("#e11d48", "<circle cx='16' cy='11' r='2.5' fill='C'/><circle cx='12.5' cy='16' r='2.5' fill='C'/><circle cx='19.5' cy='16' r='2.5' fill='C'/><circle cx='16' cy='21' r='2.5' fill='C'/><path d='M16 5V8.5' stroke='#eef2f8' stroke-width='2' stroke-linecap='round'/>"),
    "features": [
      "18+ Yaş Doğrulama Kapısı & Yemek-İçecek Tat Profili Eşleştirme Sommelieri",
      "Aroma Tekerlekli Kişisel Mahzen & Tadım Puanlama Defteri (asidite, gövde, aroma)",
      "Ev Barı Kokteyl & Alkolsüz Mocktail Rehberi (elindeki malzemeleri işaretle, ml/oz tarifi gör)",
      "Bilinçli Tüketim Ünite Sayacı & Su İçme Hatırlatıcısı",
      "İçecek Türüne Göre İdeal Servis Sıcaklığı Soğutma Geri Sayımı"
    ]
  },
  {
    "number": 32, "id": "themis", "name": "Themis", "category": "İş",
    "mythological_meaning": "Adalet, düzen ve meşru karar tanrıçası",
    "short_description": "Çoklu kurumsal oylama, yeter sayı (quorum), SHA-256 oy doğrulama ve otomatik karar tutanağı.",
    "description": "Ekipler, kulüpler ve şirketler için şeffaf oylama ve resmi karar tutanağı üreticisi.",
    "theme_dna": "Kurumsal lacivert (#0f1e36), gümüş gri ızgara ve keskin oran çubukları.",
    "permissions": [],
    "icon_svg": _svg("#60a5fa", "<path d='M16 6V26M9 26H23M7 11H25M7 11L4.5 18H9.5L7 11ZM25 11L22.5 18H27.5L25 11Z' stroke='C' stroke-width='1.8' stroke-linejoin='round' stroke-linecap='round'/>"),
    "features": [
      "Çoklu Oylama Yöntemi (Basit Çoğunluk, Nitelikli 2/3, Ağırlıklı Hisse/Puan, Dereceli Tercih)",
      "Anonim / Açık Oy Modu & Her Oya WebCrypto SHA-256 Doğrulama Kodu",
      "Canlı Yeter Sayı (Quorum) Yüzde Göstergesi",
      "Otomatik Resmi Karar Tutanağı (Markdown/Metin kopyala & paylaş)",
      "Vekâlet (Proxy) & Çekimser Oy Hesaplama Kuralı"
    ]
  },
  {
    "number": 33, "id": "hephaestus", "name": "Hephaestus", "category": "İş",
    "mythological_meaning": "Atölye, üretim ve ustalık tanrısı",
    "short_description": "Depo stok yönetimi, FIFO/FEFO son kullanma kuyruğu, görsel raf haritası ve otomatik sipariş listesi.",
    "description": "Endüstriyel depo rafı estetiğinde hızlı stok giriş/çıkış, raf konum haritası ve kritik stok sipariş listesi.",
    "theme_dna": "Endüstriyel siyah (#121316) ve güvenlik sarısı (#facc15), keskin raf kodları ve barkod sayım tuşları.",
    "permissions": ["camera"],
    "icon_svg": _svg("#facc15", "<path d='M6 10L16 5L26 10V22L16 27L6 22V10ZM6 10L16 15L26 10M16 15V27' stroke='C' stroke-width='1.9' stroke-linejoin='round'/>"),
    "features": [
      "FIFO / FEFO Akıllı Kuyruğu (son kullanma tarihi yaklaşan partileri kırmızı/sarı üstte sıralama)",
      "Hızlı Seri Barkod/SKU Giriş & +1/-1 Sayım Modu",
      "İnteraktif Görsel Raf Haritası (A-01-1 koridor-raf-göz grid seçici)",
      "Stok Hareket Geçmişi & Fire/Zayi Denetim Kaydı",
      "Min-Max Kritik Stok Alarmı & Tek Tıkla Tedarikçi Sipariş Listesi"
    ]
  },
  {
    "number": 34, "id": "atlas", "name": "Atlas", "category": "İş",
    "mythological_meaning": "Dünyayı ve ağır yükleri omuzlayan titan",
    "short_description": "Birleşik kargo takip panosu, çoklu teslimat rota sıralayıcı, desi hesaplayıcı ve dijital imza (POD).",
    "description": "Kargo etiketlerinden ilham alan keskin lojistik konsolu: takip panosu, koli desi hesabı ve ekrana parmakla teslimat imzası.",
    "theme_dna": "Kargo etiketi siyah-beyazı (#f8f9fa / #111827) ve turuncu (#ea580c) rota çizgileri, barkod tipografisi.",
    "permissions": [],
    "icon_svg": _svg("#fb923c", "<circle cx='16' cy='16' r='10' stroke='C' stroke-width='2'/><path d='M6 16H26M16 6C19 10 19 22 16 26M16 6C13 10 13 22 16 26' stroke='#eef2f8' stroke-width='1.5'/>"),
    "features": [
      "Birleşik Kargo & Sevkiyat Takip Panosu (aşamalı kronolojik zaman çizelgesi)",
      "Çoklu Teslimat Adresi Rota Sıralayıcısı (öncelik ve mesafe sırası)",
      "Koli Desi & Hacim Maliyet Hesaplayıcısı (En×Boy×Yükseklik / 3000)",
      "Dijital Teslimat Kanıtı (POD): Canvas parmak imzası + alıcı adı + zaman damgası",
      "Soğuk Zincir & Hassas Yük Kontrol Formu"
    ]
  },
  {
    "number": 35, "id": "minerva", "name": "Minerva", "category": "İş",
    "mythological_meaning": "Roma mitolojisinde strateji, ticaret ve yasa bilgeliği tanrıçası",
    "short_description": "Sektöre özel işletme ruhsat yol haritası, belge yenileme radarı, harç bütçesi ve denetim simülasyonu.",
    "description": "Resmi dosya klasörü düzeninde şirket kuruluşu, ruhsat kontrol listeleri ve süresi yaklaşan belge uyarıları.",
    "theme_dna": "Klasik resmi dosya kremi (#f5f3ee), lacivert sekme başlıkları (#1e293b) ve mühür yeşili onay rozetleri.",
    "permissions": [],
    "icon_svg": _svg("#94a3b8", "<path d='M6 8H14L16 11H26V25H6V8Z' stroke='C' stroke-width='2' stroke-linejoin='round'/><path d='M11 18L14.5 21.5L21 15' stroke='#34d399' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>"),
    "features": [
      "Sektöre Özel Ruhsat Yol Haritaları (Kafe/Restoran, E-Ticaret, Yazılım Şahıs Şirketi, Atölye)",
      "Belge Yenileme & Geçerlilik Radarı (90/30/7 gün kalanlar üstte)",
      "Dijital Evrak & Ruhsat Numarası Kategorili Kasası",
      "Kurulum Maliyeti & Harç Kalem Hesaplayıcısı",
      "Puanlı Öz-Denetim Hazırlık Simülasyonu"
    ]
  },
  {
    "number": 36, "id": "janus", "name": "Janus", "category": "Güvenlik",
    "mythological_meaning": "Roma mitolojisinde geçitlerin, başlangıçların ve anahtarların koruyucusu",
    "short_description": "AES-GCM yerel şifre kasası, dahili 30 sn TOTP (2FA) kod üretici, parola gücü analizörü ve şifreli yedek.",
    "description": "Tamamen çevrimdışı, bulutsuz şifre ve 2FA kasası: ana parolayla WebCrypto AES-256-GCM şifreleme ve canlı TOTP doğrulayıcı.",
    "theme_dna": "Derin kasa gece mavisi (#080e1a), çelik gümüş (#cbd5e1) kilit halkası ve kriptografik monospaced kodlar.",
    "permissions": [],
    "icon_svg": _svg("#38bdf8", "<rect x='7' y='14' width='18' height='12' rx='3' stroke='C' stroke-width='2'/><path d='M11 14V10A5 5 0 0 1 21 10V14' stroke='#eef2f8' stroke-width='2'/><circle cx='16' cy='20' r='1.8' fill='C'/>"),
    "features": [
      "Gerçek WebCrypto PBKDF2 + AES-256-GCM Ana Parola Kasası (sıfır bulut)",
      "Gerçek RFC 6238 TOTP (2FA) 30 Saniyelik Kod Üretici (Base32 secret gir, canlı 6 haneli kod & geri sayım)",
      "Parola & Akılda Kalıcı Passphrase Üretici + Entropi/Kırılma Süresi Analizi",
      "30 Saniye Otomatik Pano Temizleyici Uyarı Sayacı",
      "Tek Parolalı Şifreli JSON Yedekleme (Export / Import)"
    ]
  }
]
