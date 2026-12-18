# cmyk-convert 0.1.0 sözleşmesi

Görev: her satırda bir renk gösterimini (RGB, CMYK ya da HEX) renk yönetimsiz basit formülle başka bir gösterime çevirir ve sonucu yeni sütunlar olarak en sona ekler. Kaynak: yaygın yayımlanmış aygıttan bağımsız RGB↔CMYK formülü (K = 1 − max(R′, G′, B′)) ve onaltılık #RRGGBB yazımı; kamuya açık genel tanım. ICC profili ve telifli baskı standartlarının (ör. ISO 12647) tabloları kullanılmaz.

Uygulama: 097-09 Renk dönüşümü (zincir: csv-table-read → cmyk-convert → table-xlsx-write). Beceri yalnız tek dönüşüm adımını yapar.

Sektör notu: hiçbir çıktı resmî fiyat teklifi, renk yönetimi (ICC profili) sonucu, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir. Formül kâğıt, mürekkep, ton artışı ve profil içermez; basılı renk bu değerlerden farklı olabilir.

Girdi: `{"table": ortak tablo, "source": "rgb" | "cmyk" | "hex", "target": "rgb" | "cmyk" | "hex", "source_columns": [ad, ...], "output_columns": [ad, ...], "decimals": 0–8 tam sayı}`; `decimals` yalnız `target` `"cmyk"` iken bulunur ve o zaman zorunludur, diğer hedeflerde bulunursa girdi geçersizdir; diğer alanlar zorunludur; başka alan yok.

## Biçimler

- `source` ve `target` bu tek dönüşüm görevinin parametreleridir (birim dönüşümünde birim seçimi gibi; standart §3). Değerler yalnız küçük harfli `rgb`, `cmyk`, `hex` olabilir (`"RGB"` geçersiz). `source` = `target` geçersizdir: aynı biçime dönüşüm (ör. HEX harf düzeltme) bu becerinin işi değildir.
- `rgb`: 3 sütun, sırayla R, G, B. Hücre ondalık metin, tam sayı değerli (`128.0` tam sayıdır ve 128 sayılır, `12.5` geçersiz), 0 ≤ değer ≤ 255 (`-0` sıfırdır). Çıkışta noktasız, baştaki sıfırı olmayan tam sayı metni (`0`, `128`).
- `cmyk`: 4 sütun, sırayla C, M, Y, K. Birim yüzdedir, 0 ≤ değer ≤ 100 (0..1 oranı değil; `0.25` yüzde 0.25 demektir). Hücre ondalık metin, kesirli olabilir (`12.5`). Çıkışta `decimals` kesir basamağına `half_up` ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz).
- `hex`: 1 sütun. Hücre tam olarak `#` ve 6 onaltılık rakamdır: `^#[0-9A-Fa-f]{6}$`. Girdide büyük ve küçük harf eşdeğerdir (`#ff8000` = `#FF8000`); `#` yoksa, 3 haneli kısa yazım (`#F80`), boşluk ya da başka uzunluk geçersizdir. Çıkışta her zaman `#` ve büyük harfli 6 rakam (`#FF8000`).
- `source_columns` uzunluğu kaynak biçimin, `output_columns` uzunluğu hedef biçimin sütun sayısına eşittir (rgb 3, cmyk 4, hex 1). Değilse geçersizdir.

## Hesap (kesin kesir, kayan nokta yok)

- RGB→CMYK: R′ = R / 255, G′ = G / 255, B′ = B / 255; K = 1 − max(R′, G′, B′). K = 1 ise (siyah) C = M = Y = 0. Değilse C = (1 − R′ − K) / (1 − K), M = (1 − G′ − K) / (1 − K), Y = (1 − B′ − K) / (1 − K). Her değer × 100 yüzdeye çevrilir ve yalnız yazımda bir kez yuvarlanır.
- CMYK→RGB: C, M, Y, K yüzde / 100 ile orana çevrilir; R = 255 × (1 − C) × (1 − K), G = 255 × (1 − M) × (1 − K), B = 255 × (1 − Y) × (1 − K); her biri tam sayıya `half_up` ile yuvarlanır (tam yarıda yukarı: `229.5` → `230`).
- HEX→RGB: iki haneli onaltılık gruplar R, G, B tam sayılarıdır. RGB→HEX: her tam sayı iki haneli büyük harfli onaltılık yazılır.
- HEX→CMYK: önce HEX→RGB (kesin tam sayılar), sonra RGB→CMYK. CMYK→HEX: önce CMYK→RGB (yuvarlanmış tam sayılar), sonra RGB→HEX.
- `half_up`: tam yarıda sıfırdan uzağa; bütün değerler negatif olmadığından yukarı. Çıkışta `-0` yazılmaz.
- Gidiş-dönüş aynı değeri vermeyebilir: CMYK yazımındaki yuvarlama ve RGB'nin tam sayıya yuvarlanması bilgi kaybettirir (Örnek 2, P-1). Beceri bunu düzeltmeye çalışmaz.

## Çıkış ve genel kurallar

- Girdi tablosunun bütün sütunları aynı sırayla, ardından `output_columns` verilen sırayla; satırlar girdi sırasıyla. Yinelenen satırlar ayrı ayrı çevrilir.
- Satırsız tablo: yalnız `output_columns` adları eklenir, `rows` boş kalır. `source`, `target`, sütun sayıları ve `decimals` satır olmasa da doğrulanır.
- Başarı yanıtı her zaman `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}` sarmalıyla verilir.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; virgül, artı işareti, yüzde işareti, üs gösterimi ve baştaki/sondaki boşluk geçersiz; baştaki sıfır kabul edilir ve sayısal değer kullanılır). Çıktı değerleri en çok 3 tam basamaklıdır; 32 tam basamak sınırı aşılamaz.
- Boş hücre (`""`) kaynak sütunlarda geçersizdir. Bütün hücreler JSON dizgisidir; adı geçmeyen sütunların içeriği (boş dizgi dahil) denetlenmez ve aynen korunur.
- `source_columns` içindeki adlar birbirinden farklıdır ve tabloda vardır; `output_columns` içindeki adlar birbirinden farklıdır ve hiçbiri tabloda yoktur (kaynak sütunun üzerine yazılmaz).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad boş olmayan dizgidir ve yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşamaz. Adı geçmeyen tablo sütun adları yalnız ortak tablo kuralıyla denetlenir.
- Her satır başlık genişliğindedir; sütun adları benzersizdir.
- JSON'da yinelenen anahtar, eksik ya da fazla alan, yanlış tip geçersizdir.
- Belirlenimlilik: sonuç yalnız girdiye bağlıdır; saat, yerel ayar, ortam değişkeni ve kayan nokta kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı yanıtı verir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnek 1 (RGB→CMYK: siyah, beyaz, saf kırmızı, ara renk)

Girdi:

```json
{"table":{"columns":["kod","r","g","b"],"rows":[["R-1","0","0","0"],["R-2","255","255","255"],["R-3","255","0","0"],["R-4","100","150","200"]]},"source":"rgb","target":"cmyk","source_columns":["r","g","b"],"output_columns":["c","m","y","k"],"decimals":0}
```

Elle hesap:

- R-1 siyah: max = 0, K = 1 → C = M = Y = 0; `0`, `0`, `0`, `100`.
- R-2 beyaz: max = 1, K = 0; C = M = Y = (1 − 1 − 0) / 1 = 0; `0`, `0`, `0`, `0`.
- R-3 saf kırmızı: R′ = 1, G′ = B′ = 0; K = 0; C = 0, M = 1, Y = 1; `0`, `100`, `100`, `0`.
- R-4 ara renk: max = 200/255, K = 55/255 = 11/51 (yüzde 21.568…), 1 − K = 200/255. C = (1 − 100/255 − 55/255) / (200/255) = 100/200 → yüzde 50; M = (1 − 150/255 − 55/255) / (200/255) = 50/200 → yüzde 25; Y = (1 − 200/255 − 55/255) / (200/255) = 0. `decimals` 0: `50`, `25`, `0`, `22`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","r","g","b","c","m","y","k"],"rows":[["R-1","0","0","0","0","0","0","100"],["R-2","255","255","255","0","0","0","0"],["R-3","255","0","0","0","100","100","0"],["R-4","100","150","200","50","25","0","22"]]}}}
```

## Örnek 2 (CMYK→RGB: gidiş-dönüşte değişen renk, ara renk, tam yarı, siyah)

Girdi:

```json
{"table":{"columns":["kod","c","m","y","k"],"rows":[["P-1","50","25","0","22"],["P-2","20","40","60","10"],["P-3","0","0","0","10"],["P-4","0","0","0","100"]]},"source":"cmyk","target":"rgb","source_columns":["c","m","y","k"],"output_columns":["r","g","b"]}
```

Elle hesap:

- P-1 (Örnek 1'deki R-4'ün `decimals` 0 ile yazılmış CMYK'sı): 1 − K = 78/100. R = 255 × 1/2 × 78/100 = 99.45 → `99`; G = 255 × 3/4 × 78/100 = 149.175 → `149`; B = 255 × 1 × 78/100 = 198.9 → `199`. Başlangıçtaki 100, 150, 200 geri gelmez (gidiş-dönüş farkı). K yüzde 21.57 yazılsaydı R = 255 × 1/2 × 78.43/100 = 99.99825 → 100 olurdu.
- P-2: 1 − K = 0.9. R = 255 × 0.8 × 0.9 = 183.6 → `184`; G = 255 × 0.6 × 0.9 = 137.7 → `138`; B = 255 × 0.4 × 0.9 = 91.8 → `92`.
- P-3: R = G = B = 255 × 1 × 0.9 = 229.5, tam yarı → `230` (`half_even` de 230 verir; tek başına ayırt etmez).
- P-4: K = 1 → R = G = B = 0.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","c","m","y","k","r","g","b"],"rows":[["P-1","50","25","0","22","99","149","199"],["P-2","20","40","60","10","184","138","92"],["P-3","0","0","0","10","230","230","230"],["P-4","0","0","0","100","0","0","0"]]}}}
```

## Örnek 3 (küçük harf HEX→CMYK, decimals 1)

Girdi:

```json
{"table":{"columns":["kod","renk"],"rows":[["H-1","#ff8000"],["H-2","#FfFfFf"]]},"source":"hex","target":"cmyk","source_columns":["renk"],"output_columns":["c","m","y","k"],"decimals":1}
```

Elle hesap:

- H-1: `ff` = 255, `80` = 128, `00` = 0. max = 1, K = 0; C = 0; M = 1 − 128/255 = 127/255 → yüzde 49.803… → `49.8`; Y = 1 → `100.0`.
- H-2: 255, 255, 255 (karışık harf kabul edilir) → beyaz: `0.0`, `0.0`, `0.0`, `0.0`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","renk","c","m","y","k"],"rows":[["H-1","#ff8000","0.0","49.8","100.0","0.0"],["H-2","#FfFfFf","0.0","0.0","0.0","0.0"]]}}}
```

## Örnek 4 (RGB→HEX ve CMYK→HEX, büyük harf çıktı)

RGB→HEX girdi: `{"table":{"columns":["kod","r","g","b"],"rows":[["R-4","100","150","200"]]},"source":"rgb","target":"hex","source_columns":["r","g","b"],"output_columns":["hex"]}`. Elle: 100 = `64`, 150 = `96`, 200 = `C8`. Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["kod","r","g","b","hex"],"rows":[["R-4","100","150","200","#6496C8"]]}}}`

CMYK→HEX girdi: `{"table":{"columns":["c","m","y","k"],"rows":[["20","40","60","10"]]},"source":"cmyk","target":"hex","source_columns":["c","m","y","k"],"output_columns":["hex"]}`. Elle: önce RGB 184, 138, 92 (Örnek 2, P-2); 184 = `B8`, 138 = `8A`, 92 = `5C`. Çıktı (çıkış 0): `{"ok":true,"result":{"table":{"columns":["c","m","y","k","hex"],"rows":[["20","40","60","10","#B88A5C"]]}}}`

## Geçersiz örnekler (her biri çıkış 2, yukarıdaki hata yanıtı)

- `source` ve `target` ikisi de `"rgb"`; `source` `"RGB"` ya da `"hsl"`.
- `target` `"rgb"` iken `decimals` var; `target` `"cmyk"` iken `decimals` yok.
- RGB hücresi `"256"`, `"12.5"`, `"-1"` ya da `""`; CMYK hücresi `"100.1"` ya da `"25%"`.
- HEX hücresi `"FF8000"` (`#` yok), `"#F80"`, `"#GG0000"` ya da `"#FF8000 "`.
- `source_columns` uzunluğu biçime uymuyor (rgb için 4 ad); `output_columns` adı tabloda zaten var ya da iki kez yazılmış.
