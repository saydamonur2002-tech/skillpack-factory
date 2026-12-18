# Sektör 68: Diş klinikleri

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| tooth-number-convert | 40 (pytest 40 passed) | Diş numarasını bildirilen gösterimden (`source_system`: fdi, universal, palmer) okuyup FDI, Universal ve Palmer karşılıklarını üç yeni sütun olarak ekler; 52 dişlik tek eşleme tablosu (32 kalıcı, 20 süt). Palmer boşluksuz yazılır ("UR8", "LLC"). Kırpma yok; geçersiz bir hücre bütün girdiyi geçersiz yapar. `source_system` §3 kip değildir: görev her değerde aynı, yalnız hücrenin yazım biçimini bildirir (aynı "11" iki sistemde farklı diştir). Kaynak: FDI iki haneli sistem (ISO 3950), ADA Universal, Palmer (Zsigmondy) kadran gösterimi; yapısal olgular, atıf bellekten, doğrulanmadı |
| dmft-index | 40 (pytest 40 passed) | Hasta başına D (çürük), M (eksik), F (dolgulu) sayısı ve DMFT = D + M + F; hasta başına bir satır. Etiketler istekte, birebir ve harf duyarlı; `sound_label` yok, etiket dışı durum sayılmaz. Aynı hastada aynı diş iki kez geçerse bütün girdi geçersiz. Beceri bir sayımdır, tanı değildir. Kaynak: Klein, Palmer, Knutson 1938 DMF tanımı ve WHO Oral Health Surveys genel yaklaşımı; atıf bellekten, doğrulanmadı |

## Zincirler

068-01 koltuk doluluğu, 068-02 tedavi planı maliyeti, 068-03 periodontal ölçüm, 068-04 klinik gideri, 068-05 diş şeması (FDI kaynaklı), 068-06 randevuya gelmeme oranı, 068-07 koltuk çakışması, 068-08 diş numaralama (Universal kaynaklı), 068-09 taksit planı, 068-10 DMFT indeksi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 068-01'de `kapasite_dk` grup toplama anahtarı olarak kullanıldı. 068-06'da iki grup sayımı ve join; "gelmedi" satırı olmayan hekim (DH-03) join'de düşer. 068-03'te standart sapma sayı sütunlarına alınmadı. 068-02'de ücret tablosunda eşi olmayan işlem kodu (D-999) join'de düşer ve yalnız o kaleme sahip hasta (H-047) sonuçta görünmez.

## Bozuk veri durdurma

- 068-05 FDI "19" (kalıcı kadranda diş 9 yok) → `cevir` (tooth-number-convert).
- 068-08 Universal "33" (1–32 dışı) → `cevir` (tooth-number-convert).
- 068-10 aynı hastada aynı diş iki satırda (H-104, 16) → `dmft` (dmft-index).

Kalite kapısı GECTI (runs/068-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- İç birleştirmede sessiz düşme 068-02 ve 068-06'da da sürüyor; eşi olmayan satır uyarısız kayboluyor.
- İki yeni becerinin kaynak atıfları bellekten; ISO 3950 eşlemesi ve DMF tanımı yayınla karşılaştırılmadı.
- dmft-index etiket dışı durumu (ör. "saglam" ya da yazım hatası) sessizce saymıyor; bu tasarım kararı, yazım hatası da sağlam sayılmış gibi görünür.
- Hiçbir çıktı tıbbi tanı ya da tedavi planı değildir; ücret ve randevu verileri örnek değerdir.
