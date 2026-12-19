# one-rep-max 0.1.0 sözleşmesi

Görev: her satırda kaldırılan ağırlık ve tekrar sayısından bir tekrar maksimumunun (1RM) Epley ve Brzycki formülleriyle iki tahminini hesaplar ve bunları iki yeni sütun olarak en sona ekler. Kaynak: Epley 1985 ve Brzycki 1993 bir tekrar maksimumu tahmin formülleri; formüller ve katsayılar sayısal olgu olarak verilir, kendi sözlerimle yazıldı (atıf bellekten, doğrulanmadı). Kılavuz metni, ders kitabı ya da uygulama belgesinden metin, tablo ya da kod kopyalanmadı.

Kapsam: bu beceri tıbbi değerlendirme, egzersiz reçetesi, antrenman programı ya da sağlık tavsiyesi değildir. Çıktı yalnız iki formülün verdiği sayılardır; çalışma ağırlığı, yüzde tablosu, set/tekrar önerisi ya da "kaldırılabilir" yargısı üretilmez. Lander, Lombardi, Mayhew, O'Conner, Wathan ve diğer formüller kapsam dışıdır.

Formül seçimi yoktur: beceri her satır için iki tahmini birlikte iki ayrı sütuna yazar. İki sütun aynı büyüklüğün (bir tekrar maksimumu) iki ayrı tahminidir, iki ayrı görev değildir; formül seçen bir kip alanı yoktur (standart §3). Yalnız birini isteyen zincir öbür sütunu sonraki adımda bırakır.

Girdi: `{"table": ortak tablo, "weight_column": ad, "reps_column": ad, "epley_column": ad, "brzycki_column": ad, "decimals": 0–8 tam sayı}`; altı alan da zorunlu, başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir (yalnız bu iki alan). Sütun adları boş değil ve benzersizdir, her satır başlık genişliğindedir, her hücre JSON dizgisidir (sayı, `null` ya da başka tür hücre, hangi sütunda olursa olsun, geçersizdir).
- `weight_column` kaldırılan ağırlık sütunudur. Hücre ondalık metindir ve > 0'dır (`0`, `-0`, negatif değer geçersiz). Birim kg ya da lb olabilir; beceri birimi bilmez, denetlemez ve değiştirmez: sonuç girdiyle aynı birimdedir (lb verilirse 1RM lb'dir). Aynı tabloda birimleri karıştırmamak zincirin işidir. Fizyolojik akla yatkınlık denetimi yoktur; tek sınır > 0 ve ondalık metin desenidir.
- `reps_column` tekrar sayısı sütunudur. Hücre tam sayı metnidir: deseni `^[0-9]{1,32}$` (nokta, işaret, boşluk yok; `3.0`, `+3`, `-3`, `3.2`, `" 3"` geçersiz; baştaki sıfır kabul edilir, `003` = 3) ve 1 ≤ tekrar ≤ 10 (uçlar dahil; `0` ve `11` geçersiz).
- Tekrar üst sınırı 10'dur. Gerekçe: iki formül de tükenişe kadar yapılan az tekrarlı setler için önerilmiş tahminlerdir ve yaygın olarak yaklaşık 10 tekrara kadar kullanılır (atıf bellekten, doğrulanmadı); tekrar arttıkça iki tahmin birbirinden uzaklaşır, Brzycki paydası (37 − tekrar) 37'de sıfır olur ve ötesinde eksiye döner. Tek ortak sınır, iki sütunun her satırda birlikte ve aynı satır kümesi için üretilmesini sağlar. 10'u aşan tekrarlı satırı ayıklamak zincirin işidir (ör. `table-threshold-flag`, `table-filter-rows`).
- `weight_column` ve `reps_column` tabloda vardır ve birbirinden farklıdır. `epley_column` ve `brzycki_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki dört ad boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Agirlik` ≠ `agirlik`; `Epley` adlı sütun varken `epley` yeni ad olarak kabul edilir), kırpma yapılmaz (`" agirlik"` ≠ `"agirlik"`).
- Adı geçmeyen sütunlar denetlenmez: içerikleri boş ya da sayısal olmayan metin olabilir, çıktıya değişmeden geçer. Adı geçen iki sütunda boş hücre (`""`) ya da yalnız boşluklu hücre geçersizdir.
- Yinelenen değerler (aynı üye kodu iki satırda, aynı ağırlık ve tekrar) denetlenmez; her satır bağımsız hesaplanır. İstek JSON'unda yinelenen anahtar ise çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

Hesap (w ağırlık, r tekrar):

- Epley: r ≥ 2 için 1RM = w × (1 + r / 30) = w × (30 + r) / 30.
- Brzycki: 1RM = w × 36 / (37 − r).
- Tekrar 1: iki tahmin de ağırlığın kendisidir (1RM = w). Brzycki formülü r = 1'de zaten w verir (36 / 36 = 1). Epley formülü r = 1'de w × 31 / 30 verirdi; bu beceri yaygın uygulamaya uyarak r = 1'i özel durum sayar ve Epley sütununa da w yazar (tek tekrar ölçülmüş bir tekrar maksimumudur). Yazım yine aşağıdaki yuvarlama ve biçim kuralıyla yapılır (`97.25`, `decimals` 1 → `97.3`).
- Hesap kesin kesirle yapılır (Fraction; kayan nokta yok). 1/30 ya da 36/(37 − r) yerine yaklaşık ondalık katsayı kullanılmaz.
- Her yazılan değer kendi kesin değerinden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `55.5`, `decimals` 0 → `56`; `97.25`, `decimals` 1 → `97.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `80`, `decimals` 2 → `80.00`). Değerler > 0 olduğundan `-0` çıkmaz; çok küçük ağırlıkta yuvarlanmış yazım `0` olabilir ve geçerlidir.
- r = 10'da iki formül de w × 4/3 verir; bu, çarpanın en büyük olduğu yerdir. Yazılan değerin tam kısmı en çok 32 basamak olabilir (ondalık metin deseni); yuvarlanmış değer bunu aşarsa (32 tam basamaklı çok büyük bir ağırlığın 4/3 katı gibi) bütün girdi geçersizdir.

Çıkış: başarı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `epley_column`, sonra `brzycki_column` (istekteki anahtar sırası bunu değiştirmez). Satırlar girdi sırasıyla; girdi hücreleri değişmeden kalır. Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir (adlar ve `decimals` yine doğrulanır).

Örnek 1 (elle hesap, `decimals` 2: U-011 w 100, r 5: Epley 100 × 35/30 = 116.666…→`116.67`, Brzycki 100 × 36/32 = 112.5 → `112.50`; U-012 w 60, r 10: Epley 60 × 40/30 = 80, Brzycki 60 × 36/27 = 80 → ikisi `80.00`; U-013 w 82.5, r 3: Epley 82.5 × 33/30 = 90.75 → `90.75`, Brzycki 82.5 × 36/34 = 87.3529…→`87.35`):

```json
{"table":{"columns":["uye","tekrar","agirlik"],"rows":[["U-011","5","100"],["U-012","10","60"],["U-013","3","82.5"]]},"weight_column":"agirlik","reps_column":"tekrar","epley_column":"epley_1rm","brzycki_column":"brzycki_1rm","decimals":2}
```
→
```json
{"ok":true,"result":{"table":{"columns":["uye","tekrar","agirlik","epley_1rm","brzycki_1rm"],"rows":[["U-011","5","100","116.67","112.50"],["U-012","10","60","80.00","80.00"],["U-013","3","82.5","90.75","87.35"]]}}}
```

Örnek 2 (tekrar 1 ve lb, `decimals` 1: U-021 w 142.5, r 1 → ikisi de w = `142.5`; U-022 w 97.25, r 1 → ikisi de 97.25, tam yarı → `97.3`; U-023 w 225 lb, r 8: Epley 225 × 38/30 = 285 → `285.0`, Brzycki 225 × 36/29 = 279.310…→`279.3`, sonuç lb'dir):

```json
{"table":{"columns":["kod","birim","reps","w"],"rows":[["U-021","kg","1","142.5"],["U-022","kg","1","97.25"],["U-023","lb","8","225"]]},"weight_column":"w","reps_column":"reps","epley_column":"E","brzycki_column":"B","decimals":1}
```
→
```json
{"ok":true,"result":{"table":{"columns":["kod","birim","reps","w","E","B"],"rows":[["U-021","kg","1","142.5","142.5","142.5"],["U-022","kg","1","97.25","97.3","97.3"],["U-023","lb","8","225","285.0","279.3"]]}}}
```

Örnek 3 (tam yarı, `decimals` 0: U-031 w 45, r 7: Epley 45 × 37/30 = 55.5 → `56`, Brzycki 45 × 36/30 = 54 → `54`; U-032 w 60, r 5: Epley 60 × 35/30 = 70 → `70`, Brzycki 60 × 36/32 = 67.5 → `68`; U-033 w 35, r 9: Epley 35 × 39/30 = 45.5 → `46`, Brzycki 35 × 36/28 = 45 → `45`):

```json
{"table":{"columns":["uye","tekrar","agirlik"],"rows":[["U-031","7","45"],["U-032","5","60"],["U-033","9","35"]]},"weight_column":"agirlik","reps_column":"tekrar","epley_column":"epley","brzycki_column":"brzycki","decimals":0}
```
→
```json
{"ok":true,"result":{"table":{"columns":["uye","tekrar","agirlik","epley","brzycki"],"rows":[["U-031","7","45","56","54"],["U-032","5","60","70","68"],["U-033","9","35","46","45"]]}}}
```

Örnek 4 (satırsız tablo):

```json
{"table":{"columns":["tekrar","agirlik"],"rows":[]},"weight_column":"agirlik","reps_column":"tekrar","epley_column":"epley","brzycki_column":"brzycki","decimals":3}
```
→
```json
{"ok":true,"result":{"table":{"columns":["tekrar","agirlik","epley","brzycki"],"rows":[]}}}
```

Geçersiz örnekler (her biri INVALID_INPUT): tekrar `"0"`, `"11"`, `"3.0"`, `""` ya da `"-2"`; ağırlık `"0"`, `"-60"`, `""`, `"82,5"` ya da `"100kg"`; `decimals` `9`, `2.0` ya da `"2"`; `epley_column` tabloda zaten var; `epley_column` = `brzycki_column`; `weight_column` = `reps_column`; `reps_column` `"Tekrar"` iken tablo sütunu `tekrar`; `brzycki_column` `" "`; eksik `brzycki_column`; fazladan `"formula"` ya da `"mode"` alanı; adı geçmeyen sütunda sayı türünde (dizgi olmayan) hücre.

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, binlik ayraç, baştaki ya da sondaki boşluk yok; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
