# date-to-period 0.1.0 sözleşmesi

Görev: ortak tablonun her satırında adı verilen tarih sütunundaki `YYYY-MM-DD` değerini seçilen dönem türünün etiketine (ay, çeyrek, yıl ya da ISO 8601 haftası) çevirir ve etiketi tek yeni sütun olarak en sona ekler. Kaynak: Gregoryen takvimin artık yıl kuralı (4'e bölünen yıllar artıktır; 100'e bölünüp 400'e bölünmeyenler artık değildir) ve ISO 8601 hafta tarihi tanımının yaygın yayımlanmış biçimi (hafta pazartesi başlar; bir yılın 1. haftası o yılın ilk perşembesini içeren haftadır; hafta, perşembesinin düştüğü yıla aittir). ISO 8601 metni telifli bir standarttır ve kopyalanmamıştır; aynı hafta tanımını veren kamu malı bir belge ağ erişimi olmadığından doğrulanamamıştır, bu yüzden tanım aşağıda algoritma olarak tam yazılmıştır ve bu sözleşmenin bağlayıcı tanımıdır. Kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "date_column": ad, "period": "month" | "quarter" | "year" | "iso_week", "output_column": ad}`; dört alan da zorunludur; başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: bir tarihten bir dönem etiketi. Saymak (table-group-count), sıralamak (table-sort-rows) ve tarih aritmetiği (date-add-days, date-diff-days) bu becerinin işi değildir. Uygulama 014-08'de bu beceri dönem sütununu üretir, ardından table-group-count bu sütunla sayar.
- `period` aynı dönüşümün belgelenmiş parametresidir (standart §3: takvim/biçim seçimi aynı iştir); bağımsız işler arasında seçim yapmaz.
- Saat, saat dilimi, zaman damgası (`2026-03-01 08:00`) ve başka tarih biçimleri (`01.03.2026`, `2026/03/01`, `20260301`) kapsam dışıdır ve geçersizdir. Mali yıl, 4-4-5 takvimi, pazar başlangıçlı hafta, ay içi hafta numarası kapsam dışıdır.

## Tarih hücresi

- Desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` (tam eşleşme; tire ayraç, tam 4 haneli yıl, tam 2 haneli ay ve gün, baştaki sıfırlar zorunludur: `2026-3-1` geçersizdir).
- Takvim: proleptik Gregoryen. Aralık `0001-01-01` ile `9999-12-31` (iki uç dahil); yıl `0000` geçersizdir. Ay 01–12. Gün 01 ile o ayın gün sayısı arasında: 01, 03, 05, 07, 08, 10, 12 → 31; 04, 06, 09, 11 → 30; 02 → artık yılda 29, değilse 28. Artık yıl: yıl 4'e bölünür ve (100'e bölünmez ya da 400'e bölünür). `2027-02-29`, `1900-02-29`, `2026-04-31`, `2026-00-10`, `2026-13-01`, `2026-01-00` geçersizdir; `2024-02-29` ve `2000-02-29` geçerlidir.
- Boş hücre (`""`), yalnız boşluk (`" "`), başı/sonu boşluklu (`" 2026-03-01"`, `"2026-03-01 "`), farklı rakam sistemi (ör. Arap-Hint rakamları) ya da desen dışı her metin geçersizdir; varsayılan değer yoktur.

## Etiketler (y yıl, m ay, d gün)

- `month`: `YYYY-MM` — yıl 4 hane, ay 2 hane, baştaki sıfırlarla (`2026-03-15` → `2026-03`; `0001-01-01` → `0001-01`).
- `quarter`: `YYYY-Qn` — n = ⌊(m − 1) / 3⌋ + 1 (ocak–mart 1, nisan–haziran 2, temmuz–eylül 3, ekim–aralık 4); `Q` büyük harftir (`2026-11-02` → `2026-Q4`).
- `year`: `YYYY` (`2026-03-15` → `2026`).
- `iso_week`: `GGGG-Www` — GGGG ISO hafta yılı (4 hane, baştaki sıfırlarla), `W` büyük harf, ww hafta numarası iki hane (`01`–`53`, baştaki sıfırla). Hesap:
  1. Haftanın günü g: pazartesi 1, salı 2, …, pazar 7. Dayanak: `0001-01-01` pazartesidir (proleptik Gregoryen); g, bu günden itibaren geçen gün sayısının 7'ye göre kalanına 1 eklenerek bulunur.
  2. Aynı haftanın perşembesi P = tarih + (4 − g) gün (g = 7 ise 3 gün geri, g = 1 ise 3 gün ileri).
  3. GGGG = P'nin takvim yılı. P'nin yıl içindeki sıra günü s (1 ocak = 1).
  4. ww = ⌊(s − 1) / 7⌋ + 1.
  Bu tanımla ISO hafta yılı takvim yılından farklı olabilir: `2024-12-30` (pazartesi) → `2025-W01`; `2027-01-01` (cuma) → `2026-W53`; `2021-01-03` (pazar) → `2020-W53`. Aralığın uçları güvenlidir: `0001-01-01` (pazartesi) → `0001-W01`; `9999-12-31` (cuma) → `9999-W52`; bu yüzden ISO hafta yılı `0000` ya da `10000` olamaz.
- Etiketler yalnız ASCII karakterlerdir; yerel ayar, saat dilimi ve işletim sistemi sonucu etkilemez.

## Parametreler

- `period` JSON metnidir ve tam olarak `month`, `quarter`, `year` ya da `iso_week` olur; harf duyarlıdır ve kırpma yoktur (`"Month"`, `"MONTH"`, `" month"`, `"week"`, `"isoweek"`, `"iso-week"`, `""` geçersizdir). Satır olmasa da doğrulanır.
- `date_column`, `output_column` JSON metnidir; `null`, sayı ya da dizi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez; satırlar bağımsızdır (aynı tarih birden çok kez gelebilir, yinelenen satır hata değildir; anahtar teklik denetimi yoktur).
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. `period`, `date_column`'un tabloda bulunması ve `output_column`'un tabloda bulunmaması yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null`, boolean hücre geçersizdir); her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Tarih` ile `tarih` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- `date_column` tabloda vardır; `output_column` tabloda yoktur (dolayısıyla `date_column`'dan farklıdır).
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da tarih olmayan olabilir) ve aynen taşınır.
- Bu beceride ondalık hücre yoktur; ondalık metin deseni (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uygulanmaz ve 32 tam basamak sınırı söz konusu değildir.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (`iso_week`; yıl sınırları ve artık gün):

Girdi: `{"table":{"columns":["sikayet","tarih","not"],"rows":[["S1","2026-12-31",""],["S2","2027-01-01","x"],["S3","2027-01-04",""],["S4","2024-12-30",""],["S5","2021-01-03",""],["S6","2024-02-29",""]]},"date_column":"tarih","period":"iso_week","output_column":"hafta"}`

Hesap:
- `2026-12-31`: perşembe (g = 4), P = aynı gün, yıl 2026, s = 365 → ⌊364/7⌋ + 1 = 53 → `2026-W53`.
- `2027-01-01`: cuma (g = 5), P = `2026-12-31` → `2026-W53`.
- `2027-01-04`: pazartesi (g = 1), P = `2027-01-07`, s = 7 → 1 → `2027-W01`.
- `2024-12-30`: pazartesi, P = `2025-01-02`, s = 2 → `2025-W01`.
- `2021-01-03`: pazar (g = 7), P = `2020-12-31`, 2020 artık yıl, s = 366 → ⌊365/7⌋ + 1 = 53 → `2020-W53`.
- `2024-02-29`: perşembe, P = aynı gün, s = 31 + 29 = 60 → ⌊59/7⌋ + 1 = 9 → `2024-W09`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["sikayet","tarih","not","hafta"],"rows":[["S1","2026-12-31","","2026-W53"],["S2","2027-01-01","x","2026-W53"],["S3","2027-01-04","","2027-W01"],["S4","2024-12-30","","2025-W01"],["S5","2021-01-03","","2020-W53"],["S6","2024-02-29","","2024-W09"]]}}}`

Örnek 2 (`quarter`; çeyrek sınırları ve aralık uçları):

Girdi: `{"table":{"columns":["no","t"],"rows":[["1","2026-03-31"],["2","2026-04-01"],["3","2026-09-30"],["4","2026-10-01"],["5","0001-01-01"],["6","9999-12-31"]]},"date_column":"t","period":"quarter","output_column":"ceyrek"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","t","ceyrek"],"rows":[["1","2026-03-31","2026-Q1"],["2","2026-04-01","2026-Q2"],["3","2026-09-30","2026-Q3"],["4","2026-10-01","2026-Q4"],["5","0001-01-01","0001-Q1"],["6","9999-12-31","9999-Q4"]]}}}`

Aynı girdi `"period":"month"` ile: `2026-03`, `2026-04`, `2026-09`, `2026-10`, `0001-01`, `9999-12`; `"period":"year"` ile: `2026`, `2026`, `2026`, `2026`, `0001`, `9999`; `"period":"iso_week"` ile: `2026-W14`, `2026-W14`, `2026-W40`, `2026-W40`, `0001-W01`, `9999-W52`.

Örnek 3 (satırsız tablo): `{"table":{"columns":["tarih"],"rows":[]},"date_column":"tarih","period":"month","output_column":"ay"}` → `{"ok":true,"result":{"table":{"columns":["tarih","ay"],"rows":[]}}}`.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): tarih hücresi `"2027-02-29"`, `"1900-02-29"`, `"2026-04-31"`, `"0000-01-01"`, `"2026-3-1"`, `"2026/03/01"`, `"2026-03-01 08:00"`, `""` ya da `" 2026-03-01"`; `period` `"week"`, `"Month"` ya da eksik; `date_column` tabloda yok (satırsız tabloda da); `output_column` tabloda zaten var; `output_column` `date_column` ile aynı; fazla alan (ör. `"week_start"`).
