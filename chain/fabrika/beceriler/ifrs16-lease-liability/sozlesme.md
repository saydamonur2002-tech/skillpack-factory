# ifrs16-lease-liability 0.1.0 sözleşmesi

Görev: dönem dönem verilmiş kira ödemelerini dönemlik iskonto oranıyla bugüne indirerek başlangıç kira yükümlülüğünü (L0) bulur ve ödeme planı tablosuna açılış, faiz, kapanış ve iskonto faktörü sütunlarını ekleyerek itfa tablosunu üretir. Kaynak: genel finans matematiğinin bugünkü değer ve itfa tanımları; iskonto faktörü 1/(1+i)^t için ABD hükümeti belgesi OMB Circular A-94 (kamu malı; kira-satın alma karşılaştırmasında ödemelerin bugünkü değeri), dönem faizinin kalan bakiyeye işletilip ödemenin bakiyeden düşülmesi için 12 CFR Part 1026 Ek J (Regulation Z, aktüeryal yöntem; kamu malı). IFRS 16 / TFRS 16 metni, 6361 sayılı Kanun, BDDK düzenlemeleri, şirket ya da yazılım belgelerinden metin, tablo ya da kod alınmamıştır; 061-03 katalog eşleşmesindeki depo kod kaynağı değildir, işlev özgündür.

Bu beceri muhasebe, denetim, vergi ya da hukuki görüş değildir; yalnız verilen ödeme ve oranla aritmetik yapar. Hangi ödemelerin plana girdiği, oranın seçimi ve kaydın nasıl yapılacağı kullanıcının işidir.

Girdi: `{"table": ortak tablo, "period_column": ad, "payment_column": ad, "period_rate": ondalık metin, "timing": "end" | "start", "opening_column": ad, "interest_column": ad, "closing_column": ad, "discount_factor_column": ad, "decimals": 0–8 tam sayı, "factor_decimals": 1–8 tam sayı}`; on bir alanın hepsi zorunludur, başka alan yok.

## Alanlar

- `table`: ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`. Bir satır bir dönemdir. Başlıklar boş olmayan, birbirinden farklı JSON dizgileridir; her satır başlık genişliğindedir ve her hücre JSON dizgisidir (sayı, `null`, `true` geçersiz).
- `period_column`: dönem sütununun adı. Hücreleri `^[1-9][0-9]*$` desenine uyan ve değeri 1–600 olan tam sayı metnidir (`"01"`, `"1.0"`, `"+1"`, `" 1"`, `""` geçersiz). i. satırın (1'den sayılır) dönemi tam olarak i olmalıdır: ilk satır `1`, her satır bir öncekinden tam 1 fazla. Bu yüzden yinelenen, atlanan ya da sırası bozuk dönem geçersizdir ve tablo en çok 600 satırdır (601. satırın dönemi 601 olacağından geçersiz).
- `payment_column`: ödeme sütununun adı. Hücreleri ondalık metin ve ≥ 0 (`-0` sıfırdır ve geçerlidir; boş hücre geçersizdir). Sıfır ödemeli dönem geçerlidir. Bütün ödemeler sıfır olabilir.
- `period_rate`: dönemlik iskonto oranı r, kesir olarak ondalık metin (`"0.1"` dönem başına %10 demektir), 0 ≤ r ≤ 1, iki uç dahil (`"0"`, `"-0"`, `"1"`, `"1.00000000"` geçerli; `"1.00000001"`, `"-0.1"`, `"10%"`, JSON sayısı `0.1` geçersiz). Oran dönemliktir: dönem ay ise aylık oran verilir. Yıllık orandan dönemlik orana çevirme (bileşik ya da basit) kullanıcının işidir; beceri çevirme yapmaz.
- `timing`: `"end"` ödeme dönem sonunda, `"start"` ödeme dönem başında yapılır. Yalnız bu iki küçük harfli dizgi geçerlidir (`"End"`, `"begin"` geçersiz). Aynı hesabın parametresidir, ayrı görev seçmez.
- `opening_column`, `interest_column`, `closing_column`, `discount_factor_column`: eklenecek yeni sütunların adları. Dördü birbirinden farklıdır ve hiçbiri tabloda yoktur.
- `decimals`: açılış, faiz ve kapanış sütunlarının kesir basamağı, 0–8. `factor_decimals`: iskonto faktörü sütununun kesir basamağı, 1–8. İkisi de JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- `period_column` ile `payment_column` farklıdır; ikisi de tabloda vardır.
- Bütün adlar JSON dizgisidir ve birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır (`"Odeme"` ≠ `"odeme"`), kırpma yapılmaz. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) boş değildir, geçerli ve ayrı bir addır (`" "` ≠ `"  "`).
- Adı geçmeyen sütunların hücreleri yalnız JSON dizgisi olmalıdır; içerikleri (boş, sayı olmayan metin) denetlenmez ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+` ve üs yok; `-0` sıfırdır). Hem ödeme hücreleri hem `period_rate` buna uyar.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır. Kayan nokta yoktur; 100 basamaklı Decimal bağlamı gibi yaklaşık hesap da kullanılmaz, çünkü v = 1/(1+r) çoğu oranda sonlu ondalık değildir ve tam yarı kararları kesin değerde verilir. Ara sonuçlar yuvarlanmaz; yalnız tabloya yazılan değerler yuvarlanır.

- v = 1/(1+r) (r ≥ 0 olduğundan payda sıfır olamaz; r = 0 ise v = 1).
- Ödeme p_t, t. satırın ödeme hücresinin kesin değeridir; n satır sayısıdır.
- Başlangıç yükümlülüğü:
  - `end`: L0 = Σ_{t=1..n} p_t × v^t
  - `start`: L0 = Σ_{t=1..n} p_t × v^(t−1)
- İtfa (t = 1..n), açılış_1 = L0, açılış_(t+1) = kapanış_t:
  - `end`: faiz_t = açılış_t × r; kapanış_t = açılış_t + faiz_t − p_t
  - `start`: ödeme dönem başında düşülür; faiz_t = (açılış_t − p_t) × r; kapanış_t = açılış_t − p_t + faiz_t
- İskonto faktörü_t: ödemeye uygulanan v üssü; `end` için v^t, `start` için v^(t−1) (`start` dönem 1'de tam 1).
- Kesin değerlerde son kapanış (kapanış_n) tam olarak 0'dır ve yuvarlanınca `0`, `0.0`, `0.00` … biçiminde yazılır. Bütün açılış, faiz ve kapanış değerleri ≥ 0'dır; negatif sıfır yazılmaz.
- L0 ayrı bir alan olarak döndürülmez; birinci satırın açılış sütunudur.

## Yuvarlama ve yazım

- Açılış, faiz, kapanış: her biri kendi kesin değerinden ayrı ayrı `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `12.345`→`12.35`; `half_even` olsaydı `12.34` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `3170`).
- Yuvarlanmış kalemlerden yeniden toplama yapılmaz. Bu yüzden bir satırda yazılmış açılış + faiz − ödeme (start için açılış − ödeme + faiz) ile yazılmış kapanış arasında son basamakta bir birim fark olabilir; bir satırın yazılmış kapanışı ile sonraki satırın yazılmış açılışı ise her zaman aynıdır (aynı kesin değerden). Bu fark hata değildir (aşağıdaki Örnek 1 satır 1 ve Örnek 3 satır 2).
- İskonto faktörü: kesin v üssünden `factor_decimals` kesir basamağına `half_up` ile yuvarlanır ve her zaman tam `factor_decimals` basamakla yazılır (`1.000000`).
- Ödeme sütunu ve diğer bütün girdi hücreleri değiştirilmeden, bayt bayt aynen kopyalanır (`"1000"` yine `"1000"`, `"-0"` yine `"-0"`).
- 32 tam basamak sınırı: yazılacak her yuvarlanmış değer ondalık metin desenine sığmalıdır (en çok 32 tam basamak). Bir tek değer sığmazsa (ör. r = 0 ve 600 dönem boyunca 32 basamaklı ödemelerin toplamı, ya da yuvarlamanın 32 dokuzluyu bir üst basamağa taşıması) bütün girdi INVALID_INPUT olur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sıralarıyla, ardından sırayla `opening_column`, `interest_column`, `closing_column`, `discount_factor_column`.
- Satır sırası: girdi satır sırası korunur (dönem 1, 2, …, n).
- Satırsız tablo (`"rows": []`): bütün alanlar yine doğrulanır; L0 hesaplanmaz ve 0 diye bir satır yazılmaz; sonuç yalnız dört sütun adı eklenmiş satırsız tablodur.
- Belirlenimli: kayan nokta, saat, yerel ayar ya da ortam kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Kapsam dışı

Kullanım hakkı varlığı, başlangıç doğrudan maliyetleri, kira teşvikleri, değişken kira, endeks ya da orana bağlı ödeme güncellemesi, yeniden ölçüm ve sözleşme değişikliği, kısa süreli ve düşük değerli kira muafiyetleri, kalıntı değer garantisi ve satın alma opsiyonu (ayrı satır olarak verilmedikçe), vergi, kur çevrimi, gün sayımı ve tarih hesabı bu becerinin işi değildir. Yıllık orandan dönemlik orana çevirme de dahil değildir. Beceri zincirin tek adımıdır: tablo `csv-table-read` ile okunur, sonuç `table-sort-rows`, `table-group-sum`, `table-threshold-flag`, `table-xlsx-write` gibi ortak tablo becerilerine aynen verilebilir.

## Geçersiz durumlar (hepsi INVALID_INPUT)

- Zorunlu alan eksik, fazla alan, yanlış JSON tipi (adlar ve `period_rate` dizgi değil; `decimals` / `factor_decimals` tam sayı değil ya da aralık dışı; `timing` iki değerden biri değil).
- Tablo kuralı: boş ya da yinelenen başlık, başlık genişliğinde olmayan satır, dizgi olmayan hücre.
- `period_column` ya da `payment_column` tabloda yok (harf duyarlı), ya da ikisi aynı ad.
- Yeni dört addan biri tabloda var ya da dördünden ikisi aynı.
- Dönem hücresi desene uymuyor, 1–600 dışında, boş, ya da i. satırda i değil (yinelenen, atlanan, 0'dan ya da 2'den başlayan dönem dahil).
- Ödeme hücresi boş, desene uymuyor ya da < 0.
- `period_rate` desene uymuyor, < 0 ya da > 1.
- Yazılacak bir değer 32 tam basamağı aşıyor.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

### Örnek 1: 4 dönem, dönem sonu ödeme

Girdi:

```json
{"table":{"columns":["donem","odeme","aciklama"],"rows":[["1","1000","ilk"],["2","1000",""],["3","1000","x"],["4","1000",""]]},"period_column":"donem","payment_column":"odeme","period_rate":"0.1","timing":"end","opening_column":"acilis","interest_column":"faiz","closing_column":"kapanis","discount_factor_column":"iskonto","decimals":2,"factor_decimals":6}
```

L0 elle: v = 1/1.1 = 10/11. L0 = 1000 × (10/11 + 100/121 + 1000/1331 + 10000/14641) = 1000 × (13310 + 12100 + 11000 + 10000)/14641 = 46410000/14641 = 3169.86544…, yazılan `3169.87`.

Satır 1: faiz = 46410000/14641 × 0.1 = 4641000/14641 = 316.98654… → `316.99`; kapanış = 46410000/14641 + 4641000/14641 − 1000 = 3310000/1331 = 2486.85199… → `2486.85`. Yazılmış değerlerden yeniden toplama 3169.87 + 316.99 − 1000 = 2486.86 verir; yazılan kapanış `2486.85`'tir (kesin değerden yuvarlanır, bir birim fark beklenen davranıştır). Satır 2 açılışı da `2486.85`'tir.
Satır 2: faiz 331000/1331 = 248.68519… → `248.69`; kapanış 2310000/1331 = 1735.53719… → `1735.54`.
Satır 3: açılış 210000/121; faiz 21000/121 = 173.55371… → `173.55`; kapanış 10000/11 = 909.0909… → `909.09`.
Satır 4: faiz 1000/11 = 90.9090… → `90.91`; kapanış 10000/11 + 1000/11 − 1000 = 0 → `0.00`.
Faktörler: 10/11 = 0.9090909… → `0.909091`; 100/121 = 0.8264462… → `0.826446`; 1000/1331 = 0.7513148… → `0.751315`; 10000/14641 = 0.6830134… → `0.683013`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["donem","odeme","aciklama","acilis","faiz","kapanis","iskonto"],"rows":[["1","1000","ilk","3169.87","316.99","2486.85","0.909091"],["2","1000","","2486.85","248.69","1735.54","0.826446"],["3","1000","x","1735.54","173.55","909.09","0.751315"],["4","1000","","909.09","90.91","0.00","0.683013"]]}}}
```

### Örnek 2: aynı plan, dönem başı ödeme

Girdi: Örnek 1 ile aynı, yalnız `"timing":"start"`.

L0 elle: L0 = 1000 × (1 + 10/11 + 100/121 + 1000/1331) = 1000 × (1331 + 1210 + 1100 + 1000)/1331 = 4641000/1331 = 3486.85199…, yazılan `3486.85`.

Satır 1: faiz = (4641000/1331 − 1000) × 0.1 = 331000/1331 = 248.68519… → `248.69`; kapanış = 4641000/1331 − 1000 + 331000/1331 = 331000/121 = 2735.53719… → `2735.54`.
Satır 2: faiz (331000/121 − 1000) × 0.1 = 21000/121 = 173.55371… → `173.55`; kapanış 21000/11 = 1909.0909… → `1909.09`.
Satır 3: faiz (21000/11 − 1000) × 0.1 = 1000/11 → `90.91`; kapanış 10000/11 + 1000/11 = 1000 → `1000.00`.
Satır 4: faiz (1000 − 1000) × 0.1 = 0 → `0.00`; kapanış 0 → `0.00`.
Faktörler: v^0 = 1 → `1.000000`; `0.909091`; `0.826446`; `0.751315`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["donem","odeme","aciklama","acilis","faiz","kapanis","iskonto"],"rows":[["1","1000","ilk","3486.85","248.69","2735.54","1.000000"],["2","1000","","2735.54","173.55","1909.09","0.909091"],["3","1000","x","1909.09","90.91","1000.00","0.826446"],["4","1000","","1000.00","0.00","0.00","0.751315"]]}}}
```

### Örnek 3: sıfır oran, tam yarı yuvarlama, ödeme hücresi korunur

Girdi:

```json
{"table":{"columns":["odeme","donem"],"rows":[["2","1"],["10.345","2"]]},"period_column":"donem","payment_column":"odeme","period_rate":"0","timing":"end","opening_column":"acilis","interest_column":"faiz","closing_column":"kapanis","discount_factor_column":"iskonto","decimals":2,"factor_decimals":1}
```

r = 0, v = 1. L0 = 2 + 10.345 = 12.345, tam yarı → `12.35`. Satır 1: faiz 0 → `0.00`; kapanış 12.345 − 2 = 10.345 → `10.35`. Satır 2: açılış `10.35`; faiz `0.00`; kapanış 10.345 − 10.345 = 0 → `0.00` (yazılmış açılış `10.35` ile ödeme `10.345` arasında son basamağın yarısı kadar fark kalır; yazılan kapanış kesin değer 0'ın yuvarlamasıdır). Faktörler `1.0`. Ödeme hücresi `10.345` olduğu gibi kalır; sütun sırası girdideki gibidir (ödeme önce).

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["odeme","donem","acilis","faiz","kapanis","iskonto"],"rows":[["2","1","12.35","0.00","10.35","1.0"],["10.345","2","10.35","0.00","0.00","1.0"]]}}}
```

### Örnek 4: satırsız tablo

Girdi: `{"table":{"columns":["donem","odeme"],"rows":[]},` Örnek 1'in diğer alanları `}`. Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["donem","odeme","acilis","faiz","kapanis","iskonto"],"rows":[]}}}`. Aynı girdide `"period_rate":"1.5"` ya da `"factor_decimals":0` olsaydı satır olmasa da INVALID_INPUT olurdu.

### Örnek 5: geçersiz dönem sırası

Örnek 1'in tablosunda dönemler `"1","2","4","5"` (3 atlanmış) ya da `"1","1","2","3"` (yinelenen) ise: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
