# sample-size-calc 0.1.0 sözleşmesi

Görev: her satırı bir senaryo olan ortak tabloda, z kritik değeri, hata payı, beklenen oran ve isteğe bağlı evren büyüklüğünden oran tahmini için gerekli örneklem sayısını hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: oran için örneklem büyüklüğü n0 = z²·p(1−p)/e² ve sonlu evren düzeltmesi n = n0/(1 + (n0 − 1)/N) (Cochran'ın formülü olarak bilinir); kamu malı eşdeğer olarak ABD hükümeti eseri NIST/SEMATECH e-Handbook of Statistical Methods örneklem büyüklüğü bölümleri (atıf bellekten, doğrulanmadı). Formül sayısal olgu olarak verilmiştir; kitap, yazılım belgesi, tablo metni ve kodu kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "z_column": ad, "margin_column": ad, "proportion_column": ad, "population_column": ad, "output_column": ad}`; `population_column` isteğe bağlıdır, diğer alanlar zorunludur; başka alan yok; verilen girdi sütun adları birbirinden farklıdır.

- Zincir yeri: 079-02'de `csv-table-read` → bu beceri → `table-xlsx-write`. Bir satır = bir senaryo.
- z hücresi: ondalık metin ve > 0; kullanıcının seçtiği güven düzeyinin kritik değeridir (ör. `1.96`). Beceri güven düzeyinden z türetmez; ters normal dağılım hesaplanmaz.
- e (hata payı) hücresi: ondalık metin, oran biçiminde ve 0 < e < 1 (`0.03` = ±3 puan; `0`, `1`, `3` geçersiz).
- p (beklenen oran) hücresi: ondalık metin ve 0 ≤ p ≤ 1. Varsayılan değer yoktur; p bilinmiyorsa kullanıcı kendi seçtiği değeri hücreye yazar. Boş hücre geçersizdir.
- N (evren) hücresi: `population_column` verilmişse her satırda okunur; tam olarak boş dizgi (`""`) sonsuz evren demektir ve düzeltme uygulanmaz; dolu hücre ondalık metin, tam sayı değerli ve ≥ 1 olmalıdır (`100.0` = 100; `0`, `-4`, `12.4`, `" "` geçersiz). `population_column` verilmezse bütün satırlar sonsuz evrendir.
- Hesap (hepsi rasyonel, kök yok, kesin kesir): n0 = z²·p(1−p)/e². N varsa n = n0 / (1 + (n0 − 1)/N) = n0·N / (N + n0 − 1); N yoksa n = n0.
- Sonuç ⌈n⌉, yani n'den küçük olmayan en küçük tam sayıdır (tavan, kesin kesirden; n tam sayıysa kendisi). Bu yuvarlama `half_up` değil, her zaman yukarıdır. N varsa sonuç N'yi aşmaz.
- p = 0 ya da p = 1 ise n0 = 0; sonuç `1` yazılır (en az bir gözlem) ve düzeltme formülü uygulanmaz (N = 1'de payda 0 olacağı için de). Diğer bütün durumlarda n > 0 olduğundan ⌈n⌉ ≥ 1'dir.
- Yazım: ondalıksız tam sayı metni (`1025`; nokta ve sıfır kesir yok). Sonuç 32 tam basamağı aşarsa girdi geçersizdir.
- Sütun sırası: girdi sütunları aynen, sonra `output_column`. Satır sırası ve diğer hücreler değişmez.
- Adlar: birebir dizgi eşitliği, harf duyarlı (`Z` ≠ `z`), kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır. Adı geçen girdi sütunları tabloda vardır; `output_column` boş değil ve tabloda yoktur. Adı geçmeyen sütunlar (ör. senaryo adı) denetlenmez ve olduğu gibi kopyalanır; aynı senaryo adı iki satırda geçebilir, her satır ayrı hesaplanır.
- Satırsız tablo: yalnız `output_column` adı eklenir.
- Belirlenimlilik: kayan nokta yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; tasarım etkisi, yanıt oranı düzeltmesi, iki oran farkı ve güç analizi kapsam dışıdır. Sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (sonsuz evren, boş N hücresi). S1: n0 = 3.8416·0.24/0.0009 = 76832/75 ≈ 1024.43 → `1025`. S2: n0 = 6.635776·0.21/0.0016 = 544341/625 = 870.9456 → `871`.

```json
{"table":{"columns":["senaryo","z","e","p","N"],"rows":[["S1","1.96","0.03","0.4",""],["S2","2.576","0.04","0.3",""]]},"z_column":"z","margin_column":"e","proportion_column":"p","population_column":"N","output_column":"n"}
```
```json
{"ok":true,"result":{"table":{"columns":["senaryo","z","e","p","N","n"],"rows":[["S1","1.96","0.03","0.4","","1025"],["S2","2.576","0.04","0.3","","871"]]}}}
```

Örnek 2 (tavan tam sayıya denk). S3: n0 = 4·0.16/0.01 = 64 tam → `64`. S4: N = 63, n = 64·63/(63 + 63) = 4032/126 = 32 tam → `32`.

```json
{"table":{"columns":["senaryo","z","e","p","N"],"rows":[["S3","2","0.1","0.2",""],["S4","2","0.1","0.2","63"]]},"z_column":"z","margin_column":"e","proportion_column":"p","population_column":"N","output_column":"n"}
```
```json
{"ok":true,"result":{"table":{"columns":["senaryo","z","e","p","N","n"],"rows":[["S3","2","0.1","0.2","","64"],["S4","2","0.1","0.2","63","32"]]}}}
```

Örnek 3 (sonlu evren düzeltmesi). S5: n0 = 64, N = 100, n = 6400/163 ≈ 39.26 → `40`. S6: n0 = 76832/75, N = 800, n = (76832/75·800)/(799 + 76832/75) = 61465600/136757 ≈ 449.45 → `450`.

```json
{"table":{"columns":["senaryo","z","e","p","N"],"rows":[["S5","2","0.1","0.2","100"],["S6","1.96","0.03","0.4","800"]]},"z_column":"z","margin_column":"e","proportion_column":"p","population_column":"N","output_column":"n"}
```
```json
{"ok":true,"result":{"table":{"columns":["senaryo","z","e","p","N","n"],"rows":[["S5","2","0.1","0.2","100","40"],["S6","1.96","0.03","0.4","800","450"]]}}}
```

Örnek 4 (p = 0 ve p = 1, evren sütunu yok). İki satırda n0 = 0 → `1`.

```json
{"table":{"columns":["senaryo","z","e","p"],"rows":[["S7","1.96","0.03","0"],["S8","1.96","0.03","1"]]},"z_column":"z","margin_column":"e","proportion_column":"p","output_column":"n"}
```
```json
{"ok":true,"result":{"table":{"columns":["senaryo","z","e","p","n"],"rows":[["S7","1.96","0.03","0","1"],["S8","1.96","0.03","1","1"]]}}}
```

Kısa sınır notları: p = 1 ve N = 1 → `1`. Geçersiz örnekler: e `"0"` ya da `"1"`, p `"1.2"`, p `""`, z `"0"`, N `"0"` ya da `"12.4"`, N `" "`, `output_column` tabloda zaten var, `z_column` ile `margin_column` aynı ad, fazladan bir alan.
