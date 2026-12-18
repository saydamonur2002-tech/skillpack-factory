# axle-load-check 0.1.0 sözleşmesi

Görev: her satırda (bir vagon) dara ve yükten brüt ağırlığı, bunu dingil sayısına bölerek dingil yükünü hesaplar, verilen hat sınıfı sınırıyla karşılaştırır ve dört yeni sütunu en sona ekler. Kaynak: genel statik tanım; brüt = dara + yük, yükün bütün dingillere eşit dağıldığı varsayımıyla dingil yükü = brüt / dingil sayısı. Hat sınıfı sınırları hiçbir standarttan (ör. EN 15528) ya da işletme yönetmeliğinden alınmaz, kodda sabit değildir; istekte kullanıcı verir.

Girdi: `{"table": ortak tablo, "id_column": ad, "tare_column": ad, "load_column": ad, "axles_column": ad, "class_column": ad, "limits": [{"class": metin, "max_axle_t": ondalık metin}, ...], "max_axle_t": ondalık metin, "gross_column": ad, "axle_load_column": ad, "margin_column": ad, "status_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok.

- Sınır biçimi: tam olarak biri verilir: ya `limits` ile `class_column` birlikte (`max_axle_t` yok), ya da `max_axle_t` tek başına (`limits` ve `class_column` yok). `class_column` `limits` olmadan, `limits` `class_column` olmadan, iki biçim birlikte ya da hiçbiri verilirse girdi geçersizdir.
- Zorunlu alanlar: `table`, `id_column`, `tare_column`, `load_column`, `axles_column`, `gross_column`, `axle_load_column`, `margin_column`, `status_column`, `decimals` ve yukarıdaki sınır biçimlerinden biri.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, `true`/`false` geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yapılmaz (`"Tare"` ile `"tare"`, `"tare"` ile `" tare"` farklı adlardır). İstekteki her ad alanı boş olmayan JSON metnidir; yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, birebir kullanılır.
- Adı geçen girdi sütunları (`id_column`, `tare_column`, `load_column`, `axles_column` ve verilmişse `class_column`) tabloda vardır ve birbirinden farklıdır. Yeni sütunlar (`gross_column`, `axle_load_column`, `margin_column`, `status_column`) tabloda yoktur ve birbirinden farklıdır.
- Adı geçmeyen sütunların hücreleri içerik açısından denetlenmez ve aynen korunur.
- Kimlik hücresi boş (`""`) ya da yalnız boşluktan (`str.strip()` sonrası boş) olamaz. Yinelenen kimlik serbesttir (aynı vagon başka bir seferde ayrı satır olabilir); her satır bağımsız hesaplanır.
- Dara ondalık metin ve > 0 ton. Yük ondalık metin ve ≥ 0 ton. Birim ton kabul edilir; birim dönüşümü yoktur.
- Dingil sayısı hücresi `^[1-9][0-9]*$` desenine uyan ve 1 ≤ n ≤ 12 olan tam sayı metnidir (`"4"` geçerli; `"04"`, `"+4"`, `"4.0"`, `" 4"`, `"0"`, `"13"` geçersiz).
- `limits`: 1–10 öğeli dizi; her öğe tam olarak `class` ve `max_axle_t` anahtarlı nesnedir. `class` boş olmayan ve yalnız boşluktan oluşmayan metindir; sınıf adları birebir dizgi eşitliğiyle birbirinden farklıdır (harf duyarlı: `"C"` ile `"c"` iki ayrı sınıftır ve birlikte verilebilir; iki öğede aynı `class` geçersizdir). `max_axle_t` ondalık metin ve > 0.
- `max_axle_t` (tek sınır) ondalık metin ve > 0. Sınırlar ve `decimals` satır olmasa da doğrulanır.
- Sınıf hücresi `limits` içindeki bir `class` değerine birebir eşit olmalıdır (kırpma yok, harf duyarlı); eşleşmeyen sınıf (boş hücre dahil) bütün girdiyi geçersiz yapar. `max_axle_t` biçiminde tablodaki sınıf benzeri sütunlar adı geçmeyen sütundur ve denetlenmez.
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).

Hesap (kesin, Fraction; kayan nokta yok):

- brüt = dara + yük; dingil yükü = brüt / dingil sayısı; kalan = sınır − dingil yükü (sınır, satırın sınıfının `max_axle_t` değeri ya da tek `max_axle_t`). Kalan negatif olabilir.
- Durum kesin (yuvarlanmamış) değerlerle belirlenir: dingil yükü > sınır ise `"over"`, değilse `"ok"`. Sınıra tam eşit dingil yükü `"ok"`dur.
- Brüt, dingil yükü ve kalan `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `22.575`→`22.58`, `-0.075`→`-0.08`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz: yuvarlanınca sıfır olan negatif kalan `0.0…` yazılır, durum yine kesin değerden `"over"` olabilir (örnek 2).
- Yazılan değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hücreler, `max_axle_t` değerleri buna uyar.

Çıkış: girdi sütunları ve satır sırası aynen korunur; yeni sütunlar en sona şu sırayla eklenir: `gross_column`, `axle_load_column`, `margin_column`, `status_column`. Satırsız tablo: yalnız dört sütun adı eklenir, satırlar boş kalır.

Kapsam dışı: metre başına ağırlık, dinamik yük, eksantrik (dengesiz) yükleme, boji yükü, hız kısıtları ve dingiller arası eşit olmayan dağılım. Beceri yalnız aritmetik karşılaştırma yapar; işletme onayı, güvenlik kararı ya da hukuki görüş vermez.

Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnek 1 (sınıf sınırları, `decimals` 2)

Girdi:

```json
{"table":{"columns":["wagon","tare_t","load_t","axles","line_class"],"rows":[["W1","23.5","56.5","4","C"],["W2","24","66.3","4","D"],["W3","12.8","0","2","C"]]},"id_column":"wagon","tare_column":"tare_t","load_column":"load_t","axles_column":"axles","class_column":"line_class","limits":[{"class":"C","max_axle_t":"20"},{"class":"D","max_axle_t":"22.5"}],"gross_column":"gross_t","axle_load_column":"axle_load_t","margin_column":"margin_t","status_column":"status","decimals":2}
```

Elle hesap: W1: 23.5 + 56.5 = 80; 80 / 4 = 20; 20 − 20 = 0; sınıra tam eşit → `ok`. W2: 24 + 66.3 = 90.3; 90.3 / 4 = 22.575 → `22.58`; 22.5 − 22.575 = −0.075 → `-0.08`; 22.575 > 22.5 → `over`. W3: 12.8 + 0 = 12.8; 12.8 / 2 = 6.4; 20 − 6.4 = 13.6 → `ok`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["wagon","tare_t","load_t","axles","line_class","gross_t","axle_load_t","margin_t","status"],"rows":[["W1","23.5","56.5","4","C","80.00","20.00","0.00","ok"],["W2","24","66.3","4","D","90.30","22.58","-0.08","over"],["W3","12.8","0","2","C","12.80","6.40","13.60","ok"]]}}}
```

## Örnek 2 (tek sınır, `decimals` 1)

Girdi:

```json
{"table":{"columns":["id","dara","yuk","dingil"],"rows":[["X1","22.5","67.504","4"],["X2","20","0","3"]]},"id_column":"id","tare_column":"dara","load_column":"yuk","axles_column":"dingil","max_axle_t":"22.5","gross_column":"brut","axle_load_column":"dingil_yuku","margin_column":"kalan","status_column":"durum","decimals":1}
```

Elle hesap: X1: 22.5 + 67.504 = 90.004 → `90.0`; 90.004 / 4 = 22.501 → `22.5`; 22.5 − 22.501 = −0.001 → `0.0` (negatif sıfır yazılmaz); kesin 22.501 > 22.5 → `over` (yuvarlanmış değerler eşit görünse de). X2: 20 → `20.0`; 20 / 3 = 6.666… → `6.7`; 22.5 − 6.666… = 15.833… → `15.8` → `ok`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["id","dara","yuk","dingil","brut","dingil_yuku","kalan","durum"],"rows":[["X1","22.5","67.504","4","90.0","22.5","0.0","over"],["X2","20","0","3","20.0","6.7","15.8","ok"]]}}}
```

## Örnek 3 (satırsız tablo)

Girdi: örnek 2 ile aynı istek, tablo `{"columns":["id","dara","yuk","dingil"],"rows":[]}`. Çıktı: `{"ok":true,"result":{"table":{"columns":["id","dara","yuk","dingil","brut","dingil_yuku","kalan","durum"],"rows":[]}}}`.

## Geçersiz girdi

Aşağıdakilerin her biri INVALID_INPUT verir: zorunlu alan eksik, fazladan alan, yanlış JSON tipi; sınır biçimi kuralı ihlali (ör. hem `limits` hem `max_axle_t`); `limits` boş ya da 10'dan fazla öğe, öğede eksik/fazla anahtar, boş ya da yalnız boşluklu `class`, yinelenen `class`, sınır ≤ 0 ya da desen dışı; adı geçen sütun tabloda yok; girdi sütun adları birbirinin aynı; yeni sütun tabloda var ya da yeni sütunlar birbirinin aynı; tablo başlığı ya da satır genişliği kurala uymuyor; metin olmayan hücre; boş ya da yalnız boşluklu kimlik; dara ≤ 0, yük < 0 ya da desen dışı; dingil sayısı desen dışı ya da 1–12 dışında; sınıf hücresi `limits` içinde yok (örnek 1'de bir satırın sınıfı `"E"` olsaydı bütün girdi geçersiz olurdu); `decimals` tam sayı değil ya da 0–8 dışında; yazılacak değer 32 tam basamağı aşıyor. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
