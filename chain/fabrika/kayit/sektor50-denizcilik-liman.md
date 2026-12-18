# Sektör 50: Denizcilik ve liman

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cii-rating | 40 | Elde edilen CII = Σ(yakıt × Cf) / (kapasite × mesafe); gerekli CII = a × kapasite^(−c) × (100 − z)/100; oran = elde / gerekli; d1–d4 sınırlarıyla A–E. Bütün katsayılar istekte (sabit yok). Kuvvet Decimal prec 50, HALF_EVEN; yazım half_up. Kaynak: MARPOL Ek VI Kural 28 ve MEPC kararlarındaki yöntemin genel yapısı, kendi sözlerimizle; IMO metni ya da tablosu yok |
| demurrage-charge | 40 | Ücretli gün = max(0, kullanılan − serbest); kademeli blok ücret (up_to birikimli); serbest gün istekte sabit ya da sütunda. Kaynak: 46 CFR 545.5 (ABD hükümeti, kamu malı) ve genel blok tarifesi aritmetiği |
| laytime-calc | 40 | İzinli saat = yük / günlük oran × 24; sayım NOR + turn time'dan başlar, bitişe kadar, hariç saat düşülür; durum kesin bakiyeden (demurrage / despatch / exact). Zaman YYYY-MM-DDTHH:MM. Kaynak: oran bazlı laytime'ın genel tanımı, kendi sözlerimizle; BIMCO ya da çarter formu metni yok |
| ship-fuel-speed | 40 | Günlük tüketim = ref × (hız / ref hız)^üs (üs 2–4); mesafe, gün ve sefer sütunları hep birlikte ya da hiç; sefer tüketimi kesin değerlerin çarpımı. Kaynak: pervane yasası / kübik kural (genel mühendislik bilgisi) |

## Zincirler

050-01 demuraj ücreti, 050-02 laytime hesabı, 050-03 hıza göre yakıt, 050-04 gemi takip, 050-05 liman ücret tarifesi, 050-06 rıhtım doluluğu,
050-07 varış tahmini, 050-08 CII derecesi, 050-09 konteyner bekleme, 050-10 TEU özeti: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: yok. 050-10 iki girdi tablosu olduğu için iki csv-table-read adımı kullanıyor. 050-06'da dönem gün sayısı (40) istekte sabit; 050-07'de bölme 0 basamaklı, çünkü date-add-days yalnız tam gün alıyor.

## Bozuk veri durdurma

- 050-02 NOR zamanı "2026-05-04 06:00" (T yerine boşluk) → `laytime` (laytime-calc).
- 050-03 hız "12kn" → `yakit` (ship-fuel-speed).
- 050-08 kapasite (dwt) 0 → `cii` (cii-rating).

Kalite kapısı GECTI (runs/050-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- laytime-calc kaynak satırı genel tanımdır; doğrulanmış bir kamu belgesi yok. Usta gözden geçirmeli.
- cii-rating'deki MEPC karar numaraları Tasarım rolünün belleğinden yazıldı, doğrulanmadı. Sözleşme Örnek 1 c = 0.5 kullanıyor ("hesap kolaylığı için").
- cii-rating'de G'nin yazımı tam kare olmayan kapasitede Decimal kuvvet yuvarlamasına bağlı; 050-08 verisinde yalnız tam kare DWT var.
- Deniz mili yarıçapı sözleşmede yok: 050-04'te 3440.065, 050-07'de 3440.0695 kullanıldı (iki ayrı zincir ajanı). Tek değer seçilmesi usta kararı.
- 050-01 gün sayısı kalkış − geliş (uçlar birlikte sayılmaz); demurajda "geliş günü dahil" geleneği kapsam dışı.
- 050-10'da tip kodu harf duyarlı ("t40" eşleşmez) ve eşleşmeyen satırlar düşer (yalnız iç birleştirme).
- 32 tam basamak sınırı dört becerinin hepsinde yuvarlanmış yazılı değere uygulanıyor; iki rol de böyle okudu.
- decimals için JSON 2.0 sözleşmeye göre geçersiz ama JCS vektörde 2 yazdığı için sınanamadı.
- Bütün gemi, liman, yakıt, tarih ve katsayı verileri uydurmadır.
