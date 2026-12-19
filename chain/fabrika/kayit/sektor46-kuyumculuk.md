# Sektör 46: Kuyumculuk

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| gold-fineness-value | 40 | Has gram = brüt × milyem / 1000 (0 < milyem ≤ 1000, olduğu gibi okunur; "22" binde 22'dir, ayar değil); değer = yuvarlanmamış has gram × has gram fiyatı (istek düzeyinde metin); has gram ve değer ayrı basamak alanlarıyla half_up. Saf metal değeridir: işçilik, fire, vergi, makas yok. Kaynak: milyem genel ölçü kavramı, 15 U.S.C. §§ 291–300 ve 16 CFR Part 23 (kamu malı); ISO 9202 ve TS metni yok |

## Zincirler

046-01 milyem ve has değer, 046-02 mücevher envanteri, 046-03 hurda alım marjı, 046-04 metal portföyü, 046-05 elmas fiyat tahmini, 046-06 altın fiyat takibi,
046-07 döviz-altın çevrimi, 046-08 kuyumcu stok, 046-09 mücevher fiyatlandırma, 046-10 günlük has bakiye: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: yok. 046-04 ve 046-07 iki girdi tablosu olduğu için iki csv-table-read adımı kullanıyor. 046-07'de çarpım 8 basamakla kayıpsız yapılıp yuvarlama yalnız table-column-round adımında.

## Bozuk veri durdurma

- 046-01 milyem 1001 → `has` (gold-fineness-value).
- 046-03 alış bedeli "42000.00 TL" → `marj` (table-column-subtract). İlk denemede "42.000,00" virgül yüzünden CSV satır genişliğini bozdu ve `oku` adımında durdu; değer değiştirilerek marj adımı sınandı.
- 046-10 takvimde olmayan tarih 2026-11-31 → `donem` (date-to-period).

Kalite kapısı GECTI (runs/046-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Milyem ayar olarak yorumlanmaz; ayar → milyem çevrimi kapsam dışı. Kullanıcı "22" yazarsa binde 22 sayılır.
- 046-03 marjı yuvarlanmış yazılı has değerden düşülüyor (zincir tasarımı gereği).
- 046-06 table-column-stats tek günlük ayda stdev boş yazar; xlsx sayı sütununda bu geçersiz olur. Veride her ay en az iki gün var.
- Baştaki sıfırlı ondalıklar ("0916") desene uyduğu için geçerli; iki rol de böyle okudu.
- Bütün ürün, metal, fiyat ve kur verileri uydurmadır.
