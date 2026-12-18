# clv-calc 0.1.0 sözleşmesi

Görev: her satırda ortalama sipariş tutarı, yıllık sipariş sıklığı, brüt marj oranı ve yıllık elde tutma oranından sonsuz ufuklu basit müşteri yaşam boyu değerini (CLV) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: sabit marj ve sabit elde tutma oranlı sonsuz ufuk CLV formülü, CLV = m·r/(1 + d − r) ("marj çarpanı" biçimi; Gupta ve Lehmann'ın müşteri varlığı yaklaşımında yayımlanan kamuya açık tanım, atıf bellekten, doğrulanmadı). Formül sayısal olgu olarak verilmiştir; makale metni, tablo ya da kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "order_value_column": ad, "frequency_column": ad, "margin_column": ad, "retention_column": ad, "discount_rate": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; sekiz alanın hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

- Zincir yeri: Müşteri yaşam boyu değeri uygulamasında (sektör 095, uygulama sırası 5) `csv-table-read` → bu beceri → `table-xlsx-write`. Bir satır bir segment ya da müşteridir (kimliği adı geçmeyen bir sütunda durabilir). Segment ortalamalarını hesaplamak (`table-group-sum`, `table-column-divide`), edinim maliyeti, sonlu ufuk ve olasılıksal modeller (BG/NBD vb.) kapsam dışıdır.

## Tablo ve hücreler

- Ortak tablo `{"columns": [...], "rows": [[...], ...]}`, yalnız bu iki alan; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Adlar: birebir dizgi eşitliği; harf duyarlı (`Marj` ≠ `marj`), kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır; boş ad (`""`) geçersizdir.
- Dört girdi sütunu tabloda vardır ve birbirinden farklıdır; `output_column` boş olmayan ve tabloda bulunmayan addır (satır olmasa da denetlenir). Adı geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır.
- Hücreler ondalık metindir (`""`, `" 10"`, `"10,5"` geçersiz):
  - ortalama sipariş tutarı o ≥ 0 (para birimi girdideki birimdir; dönüşüm yok);
  - yıllık sipariş sıklığı f ≥ 0, tam sayı olması gerekmez (`2.4` geçerli);
  - brüt marj oranı g, 0 ≤ g ≤ 1 (oran; yüzde değil: `30` geçersiz, `0.3` geçerli);
  - yıllık elde tutma oranı r, 0 ≤ r < 1 (`1` ve üstü geçersiz).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `discount_rate` (d): yıllık iskonto oranı, ondalık metin ve ≥ 0 (`"-0.1"` geçersiz; `-0` = 0); satır olmasa da doğrulanır. JSON sayısı geçersizdir, metin olmalıdır.
- `decimals`: JSON tam sayı yazımı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).

## Hesap (kesin kesir, kayan nokta yok)

- Yıllık marj m = o·f·g. CLV = m·r/(1 + d − r).
- Varsayımlar (formülün anlamı): müşteri 0. dönemde edinilmiştir ve 0. dönemde marj sayılmaz; t. yılın marjı (t = 1, 2, …) yıl sonunda elde edilir, yalnız müşteri o yıla kadar kalmışsa (olasılık r^t) ve (1 + d)^t ile iskontolanır: CLV = Σ_{t≥1} m·r^t/(1 + d)^t = m·r/(1 + d − r). Marj, sıklık ve elde tutma her yıl sabittir; edinim maliyeti düşülmez.
- Payda 1 + d − r her zaman > 0'dır (d ≥ 0, r < 1); sıfıra bölme olmaz. r 1'e yaklaştıkça (d = 0 iken) çarpan r/(1 − r) çok büyür (r = 0.99 → 99, r = 0.99999999 → 99999999); kesin hesaplanır.
- Sınırlar: r = 0 → CLV 0; g = 0 → 0; o ya da f = 0 → 0; g = 1 → marj, sipariş cirosunun tamamı.
- Yazım: kesin değer `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `144.025`→`144.03`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Ara yuvarlama yoktur. Sonuç 32 tam basamağı aşarsa (ör. çok büyük tutar ile 1'e çok yakın r) girdi geçersizdir.

## Çıkış

- Sütun sırası: girdi sütunları aynen, sonra `output_column`. Satır sırası ve diğer hücreler değişmez; aynı segment adı iki satırda geçse bile birleştirme yapılmaz.
- Satırsız tablo: yalnız sütun adı eklenir (`rows` boş).
- Belirlenimlilik: kayan nokta yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam notu: sonuç basit bir model hesabıdır, gelecekteki geliri öngörmez. Hiçbir çıktı reklam bütçesi kararı, istatistik danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir.
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (d = 0.1, `decimals` 2). S1: m = 200·4·0.3 = 240; çarpan 0.8/(1.1 − 0.8) = 8/3; CLV = 640 → `640.00`. S2: r = 0 → `0.00`. S3: g = 0 → `0.00`. S4: g = 1, m = 40·3·1 = 120; çarpan 0.9/0.2 = 9/2; CLV = 540 → `540.00`.

```json
{"table":{"columns":["segment","siparis","siklik","marj","tutma"],"rows":[["S1","200","4","0.3","0.8"],["S2","150","6","0.4","0"],["S3","80","2","0","0.7"],["S4","40","3","1","0.9"]]},"order_value_column":"siparis","frequency_column":"siklik","margin_column":"marj","retention_column":"tutma","discount_rate":"0.1","output_column":"clv","decimals":2}
```
```json
{"ok":true,"result":{"table":{"columns":["segment","siparis","siklik","marj","tutma","clv"],"rows":[["S1","200","4","0.3","0.8","640.00"],["S2","150","6","0.4","0","0.00"],["S3","80","2","0","0.7","0.00"],["S4","40","3","1","0.9","540.00"]]}}}
```

Örnek 2 (d = 0, 1'e yakın r ve kesin tam yarı; `decimals` 3). A: m = 10·12·0.4 = 48; çarpan 0.99/0.01 = 99; CLV = 4752 → `4752.000`. B: m = 1·1·1 = 1; çarpan 0.99999999/0.00000001 = 99999999 → `99999999.000`. C: m = 1·1·0.25 = 1/4; çarpan 0.2/0.8 = 1/4; CLV = 1/16 = 0.0625 → tam yarı, sıfırdan uzağa `0.063`.

```json
{"table":{"columns":["segment","siparis","siklik","marj","tutma"],"rows":[["A","10","12","0.4","0.99"],["B","1","1","1","0.99999999"],["C","1","1","0.25","0.2"]]},"order_value_column":"siparis","frequency_column":"siklik","margin_column":"marj","retention_column":"tutma","discount_rate":"0","output_column":"clv","decimals":3}
```
```json
{"ok":true,"result":{"table":{"columns":["segment","siparis","siklik","marj","tutma","clv"],"rows":[["A","10","12","0.4","0.99","4752.000"],["B","1","1","1","0.99999999","99999999.000"],["C","1","1","0.25","0.2","0.063"]]}}}
```

Örnek 3 (ondalık tutar, tam yarı; d = 0.12, `decimals` 2). m = 123.45·2·0.35 = 86.415; CLV = 86.415·0.7/(1.12 − 0.7) = 60.4905/0.42 = 144.025 = 5761/40 → `144.03`.

```json
{"table":{"columns":["segment","siparis","siklik","marj","tutma"],"rows":[["S9","123.45","2","0.35","0.7"]]},"order_value_column":"siparis","frequency_column":"siklik","margin_column":"marj","retention_column":"tutma","discount_rate":"0.12","output_column":"clv","decimals":2}
```
```json
{"ok":true,"result":{"table":{"columns":["segment","siparis","siklik","marj","tutma","clv"],"rows":[["S9","123.45","2","0.35","0.7","144.03"]]}}}
```

Satırsız örnek: `{"columns":["segment","siparis","siklik","marj","tutma"],"rows":[]}` ile örnek 1'in parametreleri → `{"ok":true,"result":{"table":{"columns":["segment","siparis","siklik","marj","tutma","clv"],"rows":[]}}}`.

Geçersiz örnekler: tutma `"1"`; marj `"1.2"` ya da `"30"`; sipariş `"-10"`; boş hücre `""`; `discount_rate` `"-0.1"`; `output_column` tabloda zaten var; iki girdi sütun adı aynı; `margin_column` tabloda yok; `decimals` 9; 32 tam basamağı aşan sonuç (en büyük 32 basamaklı tutar, sıklık 10, marj 1, tutma 0.9, d = 0); fazladan bir alan.
