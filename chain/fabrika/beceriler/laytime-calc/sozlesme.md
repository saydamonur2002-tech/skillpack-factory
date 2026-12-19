# laytime-calc 0.1.0 sözleşmesi

Görev: her satırda (bir liman çağrısı) yük miktarı ve günlük orandan izinli laytime saatini, hazırlık bildirimi (NOR) artı bildirim bekleme süresinden operasyon bitişine kadar geçen süreden hariç saatleri düşerek kullanılan saati, aradaki farkı ve durumunu hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: oran bazlı laytime'ın genel tanımı (izinli süre = yük miktarı / anlaşılan günlük oran; sayım hazırlık bildiriminden belirli bir bekleme süresi sonra başlar; hariç tutulan süreler düşülür); tanım kendi sözlerimizle genel yapı olarak yazılmıştır, BIMCO Laytime Definitions, çarter parti formları (GENCON vb.) ya da ticari yazılımlardan metin veya tablo alınmaz.

Girdi: `{"table": ortak tablo, "id_column": ad, "quantity_column": ad, "rate_column": ad, "nor_column": ad, "completion_column": ad, "excluded_hours_column": ad, "turn_time_hours": ondalık metin, "allowed_column": ad, "used_column": ad, "balance_column": ad, "status_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok.

## Birimler ve anlam

- Miktar ton, oran ton/gün, süreler saattir. İzinli ve kullanılan süre saat olarak yazılır.
- Hariç saat hücresi (hava, tatil, kayma vb. toplamı) kullanıcının önceden hesapladığı tek değerdir; beceri hangi sürenin hariç olduğuna karar vermez, takvime bakmaz.
- Zaman hücreleri `YYYY-MM-DDTHH:MM` biçimindedir: tam 16 karakter, deseni `^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$`, büyük `T`; saniye, saat dilimi ve kayma yok; bütün zamanlar aynı yerel saat kabul edilir. Yıl 0001–9999, ay 01–12, gün o ayda geçerli (proleptik Gregoryen takvim: 4'e bölünen yıl artık, 100'e bölünen değil, 400'e bölünen artık; `2026-02-29` geçersiz, `2024-02-29` geçerli), saat 00–23 (`24:00` geçersiz), dakika 00–59. Küçük `t`, boşluk ayraç, `Z` ya da `+03:00` eki geçersiz.

## Alan kuralları

- `turn_time_hours` ondalık metin ve ≥ 0; satır olmasa da doğrulanır (`decimals` ve sütun adları da).
- Girdi sütunları (`id_column`, `quantity_column`, `rate_column`, `nor_column`, `completion_column`, `excluded_hours_column`) tabloda vardır ve birbirinden farklıdır. Yeni sütunlar (`allowed_column`, `used_column`, `balance_column`, `status_column`) tabloda yoktur ve birbirinden farklıdır.
- Hücreler: kimlik hücresi boş olmayan metindir (`""` geçersiz; yalnız boşluktan oluşan değer geçerlidir ve aynen taşınır). Yinelenen kimlik serbesttir; satırlar birleştirilmez, her satır bağımsız hesaplanır. Miktar ve oran ondalık metin ve > 0. Hariç saat ondalık metin ve ≥ 0. Boş hücre (`""`) ondalık ya da zaman değildir → geçersiz.
- Bitiş NOR'dan önceyse girdi geçersizdir (bitiş = NOR geçerlidir).
- Hariç saat, etkin geçen süreden (aşağıdaki Ge) büyükse girdi geçersizdir; eşitse kullanılan 0'dır.

## Hesap

Bütün hesap kesindir (Fraction).
- Laytime başlangıcı = NOR + `turn_time_hours`.
- M = bitiş − NOR, saat (takvimdeki dakika farkı / 60, kesin). Geçen süre g = M − `turn_time_hours` saat; başlangıç bitişten sonraysa (g < 0) etkin geçen süre Ge = 0, değilse Ge = g.
- İzinli saat A = miktar / oran × 24.
- Kullanılan saat K = Ge − hariç (≥ 0).
- Kalan saat R = A − K.
- Durum kesin R ile: R > 0 → `despatch`; R = 0 → `exact`; R < 0 → `demurrage` (küçük harf). Yazılmış (yuvarlanmış) değer durumu belirlemez (Örnek 1, V3).
- Yazım: A, K ve R kesin değerlerden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `-0.005` → `-0.01`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz: sıfıra yuvarlanan negatif R `0.00` yazılır, durumu yine `demurrage`'dır.
- Yazılacak bir değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.

## Çıkış

- `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırada, ardından `allowed_column`, `used_column`, `balance_column`, `status_column`. Satırlar girdi sırasıyla; girdi hücreleri birebir korunur.
- Satırsız tablo: dört yeni sütun adı eklenir, `rows` boş dizidir (istek alanları yine doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs gösterimi, virgül, boşluk, `.5`, `5.` geçersiz; baştaki sıfırlar serbesttir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). JSON sayısı ondalık metin yerine geçmez (`"turn_time_hours": 6` geçersiz).
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Sütun adları boş olmayan JSON metnidir ve birebir dizgi eşitliğiyle eşleşir: harf duyarlı, kırpma ve Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır, ancak tabloda birebir varsa bulunur.
- Ortak tablo: başlık boş olmayan, benzersiz adlardır; her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların içeriği denetlenmez ve aynen taşınır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur; bu beceriye gelmez.
- Belirlenimli: kayan nokta, gerçek saat, saat dilimi ve yerel ayar kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Takvim bazlı hariç tutma (SHINC/SHEX gibi hafta sonu ve tatil kuralları), "bir kez demurajda hep demurajda" kuralı, yükleme ve tahliye laytime'ının birleştirilmesi (tersinir laytime), NOR'un geçerliliği, despatch oranı ve bedeli, demuraj bedeli, saat dilimi çevirisi ve sözleşme yorumu bu becerinin işi değildir. Beceri yorum ya da hukuki görüş vermez; yalnız verilen değerlerle süre aritmetiğini yapar.

## Örnekler (elle hesaplanmış)

Örnek 1 — `turn_time_hours` 6, `decimals` 2.

Girdi:
```json
{"table":{"columns":["sefer","ton","oran","nor","bitis","haric"],"rows":[["V1","30000","10000","2026-03-01T08:00","2026-03-04T20:00","10"],["V2","25000","8000","2026-02-27T22:30","2026-03-03T10:15","2.75"],["V3","12000","7000","2026-03-10T00:00","2026-03-12T00:00","0.854"]]},"id_column":"sefer","quantity_column":"ton","rate_column":"oran","nor_column":"nor","completion_column":"bitis","excluded_hours_column":"haric","turn_time_hours":"6","allowed_column":"izinli_saat","used_column":"kullanilan_saat","balance_column":"kalan_saat","status_column":"durum","decimals":2}
```

Hesap:
- V1: A = 30000 / 10000 × 24 = 72. M = 3 gün 12 saat = 84 saat; Ge = 84 − 6 = 78; K = 78 − 10 = 68; R = 4 → `72.00`, `68.00`, `4.00`, `despatch`.
- V2: A = 25000 / 8000 × 24 = 75. 2026 artık yıl değildir (Şubat 28 gün): 27 Şubat 22:30 → 2 Mart 22:30 = 72 saat, oradan 3 Mart 10:15'e 11.75 saat; M = 83.75 saat; Ge = 77.75; K = 77.75 − 2.75 = 75; R = 0 → `75.00`, `75.00`, `0.00`, `exact`.
- V3: A = 12000 / 7000 × 24 = 41.142857… → `41.14`. M = 48 saat; Ge = 42; K = 42 − 0.854 = 41.146 → `41.15`. R = 41.142857… − 41.146 = −11/3500 = −0.00314… → yuvarlanınca `0.00` (negatif sıfır yazılmaz), durum kesin R < 0 olduğundan `demurrage`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["sefer","ton","oran","nor","bitis","haric","izinli_saat","kullanilan_saat","kalan_saat","durum"],"rows":[["V1","30000","10000","2026-03-01T08:00","2026-03-04T20:00","10","72.00","68.00","4.00","despatch"],["V2","25000","8000","2026-02-27T22:30","2026-03-03T10:15","2.75","75.00","75.00","0.00","exact"],["V3","12000","7000","2026-03-10T00:00","2026-03-12T00:00","0.854","41.14","41.15","0.00","demurrage"]]}}}
```

Örnek 2 — başlangıç bitişten sonra, artık yıl, `decimals` 0 ve `half_up`; `turn_time_hours` 12.

Girdi:
```json
{"table":{"columns":["id","q","r","nor","done","exc"],"rows":[["L1","5000","5000","2026-01-05T10:00","2026-01-05T18:00","0"],["L2","10000","6400","2024-02-28T12:00","2024-03-01T12:00","0"]]},"id_column":"id","quantity_column":"q","rate_column":"r","nor_column":"nor","completion_column":"done","excluded_hours_column":"exc","turn_time_hours":"12","allowed_column":"A","used_column":"K","balance_column":"R","status_column":"S","decimals":0}
```

Hesap:
- L1: A = 5000 / 5000 × 24 = 24. M = 8 saat; g = 8 − 12 = −4 < 0 → Ge = 0; K = 0 − 0 = 0; R = 24 → `24`, `0`, `24`, `despatch`.
- L2: A = 10000 / 6400 × 24 = 37.5 → `half_up` ile `38`. 2024 artık yıldır (29 Şubat var): M = 48 saat; Ge = 36; K = 36; R = 1.5 → `2`, `despatch`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["id","q","r","nor","done","exc","A","K","R","S"],"rows":[["L1","5000","5000","2026-01-05T10:00","2026-01-05T18:00","0","24","0","24","despatch"],["L2","10000","6400","2024-02-28T12:00","2024-03-01T12:00","0","38","36","2","despatch"]]}}}
```

Örnek 3 — geçersiz girdiler (her biri tek başına `INVALID_INPUT`, çıkış 2): Örnek 2'de L1 satırının hariç saati `"1"` (Ge = 0'dan büyük); bitiş `2026-01-05T09:59` (NOR'dan önce); zaman `2026-02-29T10:00`, `2026-01-05T24:00`, `2026-01-05 10:00`, `2026-01-05t10:00`, `2026-01-05T10:00Z`, `2026-1-5T10:00` ya da `""`; miktar ya da oran `"0"`; hariç saat `"-1"`; `turn_time_hours` `"-0.5"`; `status_column` tabloda zaten var; `used_column` ile `balance_column` aynı ad; `nor_column` ile `completion_column` aynı ad; kimlik hücresi `""`; `decimals` 9.
