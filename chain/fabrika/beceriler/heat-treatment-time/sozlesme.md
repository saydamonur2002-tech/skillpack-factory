# heat-treatment-time 0.1.0 sözleşmesi

Görev: her satırda parça kesit kalınlığından (mm), istekte verilen kural parametreleriyle ısıl işlemde fırında tutma süresini (dakika, isteğe bağlı olarak saat) hesaplar ve yeni sütun(lar) olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: ısıl işlem uygulamasında yaygın kullanılan, tutma süresini kesit kalınlığıyla orantılı alan genel pratik kural (ör. "25 mm kesit başına 1 saat"); belirli bir standarda ya da yayına dayanmaz. Kural yalnız biçimiyle (taban + oran × kalınlık, alt sınırla) uygulanır; oran, taban ve en kısa süre istekte verilir, gömülü varsayılan yoktur. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen parametreler ve kalınlık kadar doğrudur. Beceri malzemeyi, işlem türünü (tavlama, sertleştirme, menevişleme …), fırın tipini, şarj miktarını, ısınma süresini ya da hangi kesitin yönetici kesit sayılacağını bilmez ve denetlemez; kalınlık olarak hangi ölçünün verileceği kullanıcının kararıdır. Süre, parçanın sıcaklığa ulaşmasından sonraki tutma süresi mi yoksa fırında toplam süre mi olduğu da parametreleri seçen kullanıcının tanımıdır.

Zincirdeki yeri (uygulama 012-03): `csv-table-read` → `heat-treatment-time` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "thickness_column": ad, "rate": ondalık metin, "base": ondalık metin, "minimum": ondalık metin, "minutes_column": ad, "decimals": 0–8 tam sayı, "hours": {"column": ad, "decimals": 0–8 tam sayı}}`; `hours` dışındaki yedi alan zorunludur, `hours` isteğe bağlıdır; başka alan yok. `hours` verilirse içinde tam olarak `column` ve `decimals` alanları bulunur, başka alan yok (`null` geçersizdir; saat istenmiyorsa alan hiç yazılmaz).

## Parametreler

- `rate`: dakika/mm, ondalık metin, > 0.
- `base`: dakika, ondalık metin, ≥ 0.
- `minimum`: en kısa süre, dakika, ondalık metin, ≥ 0. En kısa süre istenmiyorsa `"0"` verilir; alan yine zorunludur.
- Üç parametre JSON metnidir; JSON sayısı (`2.4`), `null` ya da boş metin geçersizdir.
- `decimals` ve `hours.decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz).
- `minutes_column` ve (varsa) `hours.column` boş olmayan JSON metinleridir, birbirinden farklıdır ve girdi tablosunda bulunmaz. Yalnız boşluktan oluşan ad (`" "`) geçerlidir.
- Bütün parametreler satır olmasa da eksiksiz doğrulanır.
- Örnek (varsayılan değildir): "25 mm başına 1 saat" kuralı `rate` = 60/25 = `"2.4"`, `base` = `"0"` ile yazılır; `minimum` kullanıcı seçer.

## Hesap

Her satırda t = `thickness_column` hücresinin sayısal değeri (mm):

- t ondalık metin ve t > 0 olmalıdır (`0`, `-0`, `-5` geçersiz).
- süre_dk = max(`minimum`, `base` + `rate` × t). Eşitlikte değer aynıdır.
- süre_saat = süre_dk / 60 (yalnız `hours` verilmişse).
- Hesap kesindir (Decimal ya da Fraction; kayan nokta yok). Dakika ve saat ikisi de **yuvarlanmamış kesin süre_dk'dan** hesaplanır; saat, yuvarlanmış dakikadan türetilmez. Her değer tek bir kez kendi basamak sayısına (`decimals` dakika için, `hours.decimals` saat için) `half_up` ile (tam yarıda sıfırdan uzağa: `31.5`→`32`, `0.525`→`0.53`) yuvarlanır ve her zaman tam o sayıda kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz; `60`, `60.0`, `1.00`).
- Süre her zaman > 0'dır; yuvarlanınca sıfır kalırsa işaretsiz yazılır (`0`, `0.00`).
- Yuvarlanmış dakika ya da saat sonucunun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. `rate` ve kalınlık çok büyük olduğunda).
- Satırlar bağımsızdır: aynı kalınlık ya da aynı parça kodu birden çok satırda gelirse her biri ayrı ve aynı biçimde hesaplanır; anahtar ya da yinelenme denetimi yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `minutes_column`, ardından (varsa) `hours.column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır (parametreler yine doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem `thickness_column` hücreleri hem `rate`, `base`, `minimum` buna uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+25`, `.5`, `25.`, `25,4`, `2.5e1`, `25mm` geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. `thickness_column` tabloda vardır.
- `thickness_column` dışındaki sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- `thickness_column`'da kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 ("25 mm başına 1 saat" biçimi, en kısa süre 30 dk; dakika `decimals` 0, saat 2 basamak):

Girdi:
`{"table":{"columns":["parca","kalinlik"],"rows":[["A","25"],["B","10"],["C","37.5"],["D","12.7"],["E","100.2"],["F","13.125"]]},"thickness_column":"kalinlik","rate":"2.4","base":"0","minimum":"30","minutes_column":"sure_dk","decimals":0,"hours":{"column":"sure_saat","decimals":2}}`

Hesap (süre_dk = max(30, 2.4·t)):
- A: 2.4·25 = 60 → `60`; 60/60 = 1 → `1.00`.
- B: 2.4·10 = 24 < 30 → 30 → `30`; 0.5 → `0.50`.
- C: 2.4·37.5 = 90 → `90`; 1.5 → `1.50`.
- D: 2.4·12.7 = 30.48 > 30 → 30.48 → `30`; saat kesin değerden 30.48/60 = 0.508 → `0.51` (yuvarlanmış 30 dk'dan türetilseydi 0.50 olurdu; bu yanlıştır).
- E: 2.4·100.2 = 240.48 → `240`; 4.008 → `4.01`.
- F: 2.4·13.125 = 31.5 → `32` (tam yarı, sıfırdan uzağa); 31.5/60 = 0.525 → `0.53` (tam yarı).

Çıktı:
`{"ok":true,"result":{"table":{"columns":["parca","kalinlik","sure_dk","sure_saat"],"rows":[["A","25","60","1.00"],["B","10","30","0.50"],["C","37.5","90","1.50"],["D","12.7","30","0.51"],["E","100.2","240","4.01"],["F","13.125","32","0.53"]]}}}`, çıkış 0.

Örnek 2 (taban süreli kural, saat yok; `decimals` 1; denetlenmeyen boş hücre):

Girdi:
`{"table":{"columns":["kod","t_mm","not"],"rows":[["K1","8",""],["K2","40","x"],["K3","20",""],["K4","33.37",""]]},"thickness_column":"t_mm","rate":"1.5","base":"30","minimum":"60","minutes_column":"tutma_dk","decimals":1}`

Hesap (süre_dk = max(60, 30 + 1.5·t)):
- K1: 30 + 12 = 42 < 60 → `60.0`.
- K2: 30 + 60 = 90 → `90.0`.
- K3: 30 + 30 = 60 = en kısa süre → `60.0`.
- K4: 30 + 50.055 = 80.055 → `80.1`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["kod","t_mm","not","tutma_dk"],"rows":[["K1","8","","60.0"],["K2","40","x","90.0"],["K3","20","","60.0"],["K4","33.37","","80.1"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["parca","kalinlik","sure_dk","sure_saat"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir kalınlık hücresi `"0"`, `"-5"`, `""` ya da `"25,4"`.
- `"rate":"0"`, `"rate":2.4` (JSON sayısı), `"base":"-1"`, `"minimum":"-0.5"`; `minimum` alanı yok.
- `"hours":{"column":"sure_dk","decimals":2}` (dakika sütunuyla aynı ad); `"hours":null`; `"minutes_column":"parca"` (tabloda var); `"decimals":9`.
