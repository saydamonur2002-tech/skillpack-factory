# overtime-hours 0.1.0 sözleşmesi

Görev: her satırda haftalık çalışılan saati, istekte verilen haftalık sınırla karşılaştırarak normal saati (min(saat, sınır)) ve sınırı aşan fazla mesai saatini (max(0, saat − sınır)) hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: fazla çalışmanın genel tanımı, bir iş haftasında belirlenmiş haftalık süreyi aşan çalışma saatleri; kamu malı dayanak: ABD Fair Labor Standards Act, 29 U.S.C. § 207(a)(1) ve 29 CFR Part 778 (federal yasa ve düzenleme, kamu malı): haftalık sınırı aşan saatler fazla mesaidir. Aynı tanım için resmî mevzuat: 4857 sayılı İş Kanunu md. 41 (resmî mevzuat metni; FSEK md. 31 gereği üzerinde fikrî hak yoktur). Haftalık sınır (40, 45 gibi), fazla mesai ücret katsayısı (1.5 gibi), fazla sürelerle çalışma ayrımı ve yıllık üst sınır gibi yasal değerler beceriye gömülmez; sınır girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "hours_column": ad, "weekly_limit": ondalık metin}`; üç alanın hepsi zorunludur, başka alan yok (`decimals` alanı yoktur; verilirse girdi geçersizdir). Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Bir satır = bir çalışanın bir haftası. Tek işlev: haftalık saati normal ve fazla mesai olarak ikiye ayırmak.
- **Katsayı uygulama ve ücret hesabı yoktur** (fazla mesai ücreti, saat ücreti, zamlı saat çevirimi zincirde ayrı adımdır, ör. `table-column-multiply`). Günlük saatten haftalık toplam üretmek, puantaj kayıtlarını haftaya bölmek, günlük sınır (ör. günde 11 saat), gece çalışması, tatil günü çalışması ve serbest zaman (izin karşılığı) hesabı da yoktur; haftalık toplam zincirde önceden üretilir (ör. `table-group-sum`).
- Haftalık sınır **sabit parametredir, sütun değildir** (`weekly_limit`): bir çağrıdaki bütün satırlara aynı sınır uygulanır. Kısmi süreli ya da farklı sözleşmeli çalışanlar ayrı çağrıyla işlenir.
- Saat girdisi saat cinsinden ondalık sayıdır (`7.5` = 7 saat 30 dakika); `07:30` gibi saat:dakika biçimi geçersizdir, dakika dönüşümü yapılmaz.
- Haftanın fiziksel üst sınırı (168 saat) denetlenmez; saat ve sınır için yalnız desen ve 32 tam basamak sınırı vardır.
- 029-07 zincirinde (`csv-table-read` → `overtime-hours` → `table-group-sum` → `table-xlsx-write`) çıkış sütunları çalışan başına toplanır; toplama kesin değerlerle yapılabilsin diye bu beceri yuvarlama yapmaz.

## Girdi değerleri

- `weekly_limit` (S): JSON metni olarak ondalık metin (`45` sayı tipi geçersiz), S > 0 (`0`, `-0` ve negatif geçersiz). Satır olmasa da doğrulanır.
- `hours_column` (saat h): her hücre ondalık metin, h ≥ 0 (`0` ve `-0` geçerlidir; negatif geçersiz).

## Hesap

Kesin hesap (Decimal ya da Fraction); kayan nokta yok; **yuvarlama yok** (seçilen kural: kesin sonuç).

- normal_hours = min(h, S); overtime_hours = max(0, h − S). Karşılaştırma sayısal değerle yapılır (`45.0` = `45`).
- h = S ise normal = S, fazla mesai = 0; h < S ise normal = h, fazla mesai = 0.
- Her satırda normal_hours + overtime_hours = h tam olarak.
- İki sonuç da girdilerden en çok 8 kesir basamağı ve en çok 32 tam basamak taşır (ikisi de 0 ile h arasındadır); desen aşılamaz.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`45.50` yine `45.50`, `-0` yine `-0`); sonuna sırasıyla sabit adlı `normal_hours`, `overtime_hours` sütunları eklenir. Satır sayısı ve sırası değişmez.
- Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `Overtime_Hours` sorun değildir ve aynen taşınır).
- Yazım (en kısa biçim): sondaki kesir sıfırları ve boş kalan nokta atılır, tam kısımda baştaki sıfırlar atılır (`0` dışında), negatif sıfır yazılmaz: `45.50` → `45.5`, `40.0` → `40`, `007.25` → `7.25`, `0.0` → `0`, `-0` → `0`, `.` yazılmaz. Sıfır fazla mesai `0` olarak yazılır.
- Satırsız tablo: `weekly_limit` doğrulanır, `hours_column` varlığı ve ad çakışması denetlenir, yalnız iki sütun adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Saat` ≠ `saat`), kırpma ve Unicode normalleştirmesi yapılmaz (`"saat "` ≠ `"saat"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. `hours_column` tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir). Saat hücreleri ve `weekly_limit` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 45"`), `+` işareti, `.5`, `5.`, virgül (`45,5`), `07:30`, `%` işareti ve üslü gösterim (`4.5e1`) geçersizdir. Eksik haftaya varsayılan değer verilmez (boş saat geçersizdir; ayıklama zincirde önceden yapılır, ör. `table-filter-rows`).
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (aynı çalışan ve aynı hafta yinelenmiş olsa da) ayrı ayrı işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — haftalık sınır 45 (yalnız örnek değeri):

```json
{"table":{"columns":["personel","hafta","saat"],
 "rows":[["P1","2026-W10","52.5"],["P2","2026-W10","45"],["P3","2026-W10","38.25"],
         ["P4","2026-W10","0"],["P5","2026-W10","45.10"]]},
 "hours_column":"saat","weekly_limit":"45"}
```

Hesap:
- `P1`: min(52.5, 45) = 45 → `45`; 52.5 − 45 = 7.5 → `7.5`.
- `P2`: saat sınıra eşit → `45`, `0`.
- `P3`: 38.25 < 45 → `38.25`, `0`.
- `P4`: `0`, `0`.
- `P5`: min(45.10, 45) = 45 → `45`; 45.10 − 45 = 0.10 → en kısa biçim `0.1`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["personel","hafta","saat","normal_hours","overtime_hours"],
 "rows":[["P1","2026-W10","52.5","45","7.5"],
         ["P2","2026-W10","45","45","0"],
         ["P3","2026-W10","38.25","38.25","0"],
         ["P4","2026-W10","0","0","0"],
         ["P5","2026-W10","45.10","45","0.1"]]}}}
```

Örnek 2 — kesirli sınır ve yazım biçimi; `weekly_limit` `"40.50"`:

```json
{"table":{"columns":["id","h"],"rows":[["a","40.5"],["b","41"],["c","00012"],["d","-0"],["e","60.125"]]},
 "hours_column":"h","weekly_limit":"40.50"}
```

Hesap (S = 40.5):
- `a`: 40.5 = S → `40.5`, `0`.
- `b`: → `40.5`; 41 − 40.5 = 0.5 → `0.5`.
- `c`: `00012` = 12 → `12`, `0`.
- `d`: `-0` = 0 → `0`, `0` (girdi hücresi `-0` aynen kalır).
- `e`: → `40.5`; 60.125 − 40.5 = 19.625 → `19.625`.

```json
{"ok":true,"result":{"table":{"columns":["id","h","normal_hours","overtime_hours"],
 "rows":[["a","40.5","40.5","0"],["b","41","40.5","0.5"],["c","00012","12","0"],["d","-0","0","0"],["e","60.125","40.5","19.625"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["h"],"rows":[]}`, `weekly_limit` `"45"` → `{"ok":true,"result":{"table":{"columns":["h","normal_hours","overtime_hours"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): saat `"-1"`, `""`, `" 45"`, `"45,5"` ya da `"07:30"`; `weekly_limit` `"0"`, `"-45"`, JSON sayısı `45` ya da `"45 "` (satırsız tabloda da); tabloda olmayan `hours_column`; tabloda zaten `normal_hours` ya da `overtime_hours` adlı sütun bulunması; eksik alan (ör. `weekly_limit`); fazladan alan (ör. `"decimals"`, `"multiplier"` ya da `"limit_column"`).
