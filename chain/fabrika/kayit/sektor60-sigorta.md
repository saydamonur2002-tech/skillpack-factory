# Sektör 60: Sigorta

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| unearned-premium | 40 (pytest 40 passed) | Gün esaslı kazanılmamış prim: süre = bitiş − başlangıç, kalan = bitiş − değerleme (0 ile süre arasına kırpılır), kazanılmamış = prim × kalan / süre; kazanılmış = prim − yuvarlanmış kazanılmamış. Prim 10^−decimals katı olmalı (Tasarım'ın koyduğu kural). 1/24, 1/8 yöntemleri ve komisyon kapsam dışı. Kaynak: genel sigorta muhasebesi; 26 U.S.C. §832(b)(4) (kamu malı; günlük yöntemi tarif etmez) |
| chain-ladder | 40 (pytest 40 passed) | Uzun biçimli kümülatif üçgen; hacim ağırlıklı gelişim faktörleri, kuyruk faktörü, köken başına son dönem, cdf, nihai ve rezerv; çıkış köken başına yeni tablo, girdi sütunları taşınmaz. BF, Mack standart hatası ve faktör eleme kapsam dışı. Kaynak: Mack (1993), ASTIN Bulletin 23(2) (kamuya açık yayın, kamu malı değil) |
| life-annuity-pv | 40 (pytest 40 passed) | Mortalite tablosundan lx, dx, ömür boyu peşin anüite ä ve ömür boyu sigorta A (geriye özyineleme); kesin değerlerde A = 1 − d·ä. Son satırda q = 1 zorunlu. Süreli anüite, gider yüklemesi ve prim kapsam dışı. Kaynak: SSA Actuarial Study yaşam tablosu tanımları; IRS Publication 1457 (kamu malı, tablo kopyalanmadı) |

## Zincirler

060-01 hasar/prim oranı, 060-02 kazanılmamış prim karşılığı, 060-03 kasko değer, 060-04 poliçe yenileme listesi, 060-05 hasar rezervi,
060-06 aktüerya tabloları, 060-07 prim hesabı, 060-08 dolandırıcılık işaretleme, 060-09 kotpar reasürans payı, 060-10 yenileme oranı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 060-03, 060-07 ve 060-10'da iki girdi için iki csv-table-read. 060-04'te table-filter-rows iki kez (kalan gün ≥ 0 ve ≤ 30), tek süzgeç süresi geçmiş poliçeleri de alırdı. 060-10'da group-count çıktısı iki sayımı aynı satıra getiremediği için iki ayrı girdi (vadesi dolan, yenilenen) → iki group-count → table-join → table-column-divide; hiç yenilenmeyen branş iç birleştirmede düşer (oran 0 yazılmaz). 060-05'te üçgen 4 kökenli (5 köken satır sınırını aşardı).

## Bozuk veri durdurma

- 060-02 bitiş tarihi 2027-02-30 → `ayir` (unearned-premium).
- 060-05 kümülatif "7840TL" → `rezerv` (chain-ladder).
- 060-06 qx "0.14%" → `hesapla` (life-annuity-pv).

Kalite kapısı GECTI (runs/060-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden (titration-calc ve benford-first-digit telefon deseni); yeni bulgu yok.

## Açık noktalar (usta kararı)

- unearned-premium'da primin 10^−decimals katı olma kuralı görev metninde yoktu; kazanılmış primin tam oturması için Tasarım koydu.
- chain-ladder: hiçbir kökenin cdf'sinde kullanılmayan bir faktörün paydası 0 ise davranış sözleşmede tartışmalı okunabilir; KUDÜS yalnız kullanılan faktörü sınadı, BABİL her k için geçersiz sayıyor. tail_factor için üst sınır yok.
- chain-ladder rezervi kesin değerlerden ayrı yuvarlıyor; yuvarlanmış nihai − yuvarlanmış son değerle bir birim farklı çıkabilir (sözleşme Örnek 2).
- factor_decimals 9–10 seçilirse cdf, ä ve A ortak ondalık desenini (en çok 8 kesir) aşar ve sonraki aritmetik beceriler reddeder; zincirlerde 6 kullanıldı.
- Ondalık desenindeki `$` sondaki satır sonunu Python'da kabul edebiliyor (önceki sektörle aynı konu).
- table-column-multiply'ın eksi tam yarıda yuvarlama yönü sözleşmede yok; table-column-divide "sıfırdan uzağa" diyor. Veride eksi tam yarı kullanılmadı.
- table-threshold-flag'de lower = upper durumu ve eşik ondalıkları tanımsız.
- İç birleştirme sessiz düşürme: 060-03 (P-47) ve 060-07 (P-17) eşi olmayan satırlar düşüyor; beklenende yazılı (önceki sektörlerle aynı konu).
- Kaynak: Mack (1993) kamu malı değil, kamuya açık yayın; IRS Publication 1457 ve 26 U.S.C. §832(b)(4) atıfları ağsız doğrulanmadı.
- Bütün poliçe, hasar, prim, tarife, mortalite, faiz, kuyruk ve kotpar verileri uydurmadır; hiçbir çıktı aktüer görüşü, rezerv yeterlilik raporu, dolandırıcılık kararı ya da hukuki görüş değildir.
