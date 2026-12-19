# apr-calc 0.1.0 sözleşmesi

Görev: her satırda (bir kredi) eşit taksitli, eşit aralıklı ödeme planı ve peşin masraftan iç verim yöntemiyle dönem oranını bulur; dönem oranını, yıllık nominal oranı ve yıllık efektif oranı üç yeni sütun olarak en sona ekler. Kaynak: genel finans matematiğinin anüite bugünkü değer denklemi ve iç verim oranı tanımı; yıllık nominal oranın "birim dönem oranı × yıldaki dönem sayısı" biçimi ABD federal düzenlemesi 12 CFR Part 1026 Ek J'deki (kamu malı ABD hükümeti metni) aktüeryal yöntem tanımına dayanır, efektif oran bileşik faizin genel tanımıdır. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "id_column": ad, "principal_column": ad, "fee_column": ad, "payment_column": ad, "count_column": ad, "periods_per_year": tam sayı, "period_rate_column": ad, "nominal_column": ad, "effective_column": ad, "decimals": tam sayı}`; bütün alanlar zorunludur, başka alan yok.

## Kapsam

- Model: net kullanım N = kredi tutarı − peşin masraf; n adet eşit taksit P, ilk taksit kullanımdan bir dönem sonra, sonrakiler birer dönem arayla ödenir. Dönem oranı r, `N = Σ_{k=1..n} P / (1 + r)^k` denkleminin köküdür.
- Yıllık nominal oran = r × `periods_per_year`. Yıllık efektif oran = (1 + r)^`periods_per_year` − 1.
- Oranlar kesir olarak yazılır, yüzde olarak değil (`0.0215` = %2,15).
- Kapsam dışı: düzensiz ödeme takvimi, tarihli nakit akışı, ilk dönemin farklı uzunlukta olması, balon ödeme, vergi ve sigortanın ayrıştırılması, ülkelerin yasal yıllık maliyet oranı tanımları (Türk ya da AB tüketici kredisi düzenlemeleri, 12 CFR 1026'nın tolerans, düzensiz dönem ve tarih kuralları dahil). Beceri yalnız yukarıdaki denklemi çözer.
- Beceri kredi, yatırım, faiz mevzuatı ya da hukuki görüş vermez; hesaplanan oran yasal bir "yıllık maliyet oranı" beyanı değildir.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma yok, harf duyarlı (`Tutar` ≠ `tutar`); yalnız `""` boş sayılır, yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- Beş girdi sütunu (`id_column`, `principal_column`, `fee_column`, `payment_column`, `count_column`) tabloda vardır ve birbirinden farklıdır. Üç yeni sütun (`period_rate_column`, `nominal_column`, `effective_column`) tabloda yoktur ve birbirinden farklıdır.
- Kimlik hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik geçersiz). Kimlik içeriği başka kurala bağlı değildir.
- Kredi tutarı ondalık metin ve > 0. Peşin masraf ondalık metin, ≥ 0 ve kredi tutarından kesin küçük (masraf = tutar geçersiz). Taksit tutarı ondalık metin ve > 0.
- Taksit sayısı tam sayı metni: `^[1-9][0-9]{0,2}$` ve değeri 1–600 (`600` geçerli; `601`, `0`, `012`, `12.0`, `+5`, `""` geçersiz).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre (`""`) ve boşluk içeren hücre ondalık değildir, geçersizdir.
- Taksit toplamı n × P net kullanımdan küçükse (negatif dönem oranı) girdi geçersizdir; beceri negatif kök aramaz. n × P = N tam eşitse r = 0'dır (arama yapılmaz).
- n × P > N iken ⌈P / N⌉ > 10^20 ise girdi geçersizdir (arama aralığı sınırı).
- `periods_per_year` JSON tam sayısıdır, 1–365 (`12.0`, `"12"`, `true` geçersiz). `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz). İkisi de satır olmasa da doğrulanır.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Girdi değerleri kesin rasyonel sayılardır (Fraction). N = tutar − masraf kesin.
- Kök arama (n × P > N): Python `decimal` bağlamı C = prec 50, rounding ROUND_HALF_EVEN.
  - Başlangıç: lo = 0, hi = ⌈P / N⌉ (kesin tavan, tam sayı). f(r) = P × Σ_{k=1..n} (1 + r)^−k − N. f(0) = nP − N > 0 ve f(hi) < 0'dır (Σ P/(1+r)^k < P/r), kök (0, hi) aralığında tektir (f r > −1 için kesin azalan).
  - Döngü: hi − lo ≥ 10^−20 (kesin karşılaştırma) oldukça: m = (lo + hi) / 2, toplama ve 2'ye bölme ayrı ayrı C bağlamında yapılır. f(m)'nin işareti kesin (Fraction) hesaplanır: f(m) > 0 ise lo = m; f(m) < 0 ise hi = m; f(m) = 0 ise r̂ = m ve döngü biter.
  - Döngü sıfır bulmadan biterse r̂ = hi.
  - n × P = N ise r̂ = 0.
- Yazılacak değerler r̂'den kesin hesaplanır: dönem oranı = r̂; nominal = r̂ × `periods_per_year`; efektif = (1 + r̂)^`periods_per_year` − 1. Her biri ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sonuçlar ≥ 0 olduğundan eksi işaret çıkmaz; `-0` yazılmaz.
- Kesinlik: r* kesin kök olmak üzere r* ≤ r̂ < r* + 10^−20. Bu yüzden yazılan dönem oranı, kesin kökün `decimals`'a `half_up` yuvarlanmış hâliyle aynıdır. Belirsizlik notu: r* bir yuvarlama sınırının (`decimals`+1'inci kesir basamağı 5, sonrası sıfır olan sayının) 10^−20'den az altındaysa sınır r* ile r̂ arasına düşebilir ve yazılan değer kesin kökün yuvarlanmışından bir son basamak büyük olur. Nominal ve efektif oran r̂'den hesaplandığından aynı durum onlarda da, pay `periods_per_year` ile büyüyerek (efektifte yaklaşık `periods_per_year` × (1 + r̂)^(`periods_per_year`−1) × 10^−20), görülebilir. Kök tam sınırda ise (ör. n = 1'de rasyonel kök) r̂ ≥ r* olduğundan sonuç kesin kökün `half_up` yuvarlanmışıyla aynıdır. Her durumda bağlayıcı sonuç bu bölümde tanımlı işlemin sonucudur ve bayt bayt belirlenimlidir.
- Yazılacak herhangi bir değer 32 tam basamağı aşarsa (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$` desenine sığmazsa) girdi geçersizdir.
- Kayan nokta kullanılmaz; sonuç işletim sisteminden bağımsız bayt bayt aynıdır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `period_rate_column`, `nominal_column`, `effective_column`. Satır sırası ve girdi hücreleri değişmez.
- Satırsız tablo: yalnız üç sütun adı eklenir, satırsız sonuç döner.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplı)

Örnek 1 (tam eşitlik, r = 0; tek taksit, rasyonel kök; iki taksit, rasyonel kök):

Girdi:

```json
{"table":{"columns":["kredi","tutar","masraf","taksit","adet"],"rows":[["K1","1250","50","100","12"],["K2","1000","0","1050","1"],["K3","220","10","121","2"]]},"id_column":"kredi","principal_column":"tutar","fee_column":"masraf","payment_column":"taksit","count_column":"adet","periods_per_year":12,"period_rate_column":"donem_orani","nominal_column":"nominal","effective_column":"efektif","decimals":4}
```

Elle hesap:

- K1: N = 1250 − 50 = 1200, n × P = 12 × 100 = 1200 = N → r = 0; nominal 0; efektif 0 → `0.0000`.
- K2: N = 1000, 1000 = 1050 / (1 + r) → r = 0.05 (tam). hi = ⌈1050/1000⌉ = 2; r̂ 0.05'in 10^−20 içinde ve üstünde, 4 basamakta `0.0500`. Nominal 0.05 × 12 = 0.6 → `0.6000`. Efektif 1.05^12 − 1 = 0.795856326… → `0.7959`.
- K3: N = 220 − 10 = 210; r = 0.1'de 121/1.1 + 121/1.21 = 110 + 100 = 210 → r = 0.1 (tam). Nominal 0.1 × 12 = 1.2 → `1.2000`. Efektif 1.1^12 − 1 = 3.138428376721 − 1 = 2.138428376721 (r̂ 10^−20'den az büyük olduğundan son basamakları etkilemez) → `2.1384`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kredi","tutar","masraf","taksit","adet","donem_orani","nominal","efektif"],"rows":[["K1","1250","50","100","12","0.0000","0.0000","0.0000"],["K2","1000","0","1050","1","0.0500","0.6000","0.7959"],["K3","220","10","121","2","0.1000","1.2000","2.1384"]]}}}
```

Örnek 2 (aylık 12 taksit, masraflı):

Girdi:

```json
{"table":{"columns":["id","tutar","masraf","taksit","adet","not"],"rows":[["A-7","10000","100","880","12","x"]]},"id_column":"id","principal_column":"tutar","fee_column":"masraf","payment_column":"taksit","count_column":"adet","periods_per_year":12,"period_rate_column":"r","nominal_column":"yillik_nominal","effective_column":"yillik_efektif","decimals":6}
```

Elle hesap: N = 10000 − 100 = 9900, n × P = 10560 > N. Bugünkü değer PV(r) = 880 × (1 − (1 + r)^−12) / r. PV(0.0100705) ≈ 9900.0578 > 9900 ve PV(0.0100715) ≈ 9899.9952 < 9900, öyleyse kök [0.0100705, 0.0100715) aralığındadır ve 6 basamakta `0.010071`'dir (kök ≈ 0.01007142379531617). Nominal = 12 × 0.01007142379… = 0.12085708554… → `0.120857`. Efektif = 1.01007142379…^12 − 1 = 0.12778163… → `0.127782`. "not" sütunu denetlenmeden kopyalanır.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","tutar","masraf","taksit","adet","not","r","yillik_nominal","yillik_efektif"],"rows":[["A-7","10000","100","880","12","x","0.010071","0.120857","0.127782"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): masraf = tutar (`"1000"`, `"1000"`); n × P < N (`"1000"`, `"0"`, `"80"`, `"12"`: 960 < 1000); adet `"601"` ya da `"12.0"`; iki satırda aynı kimlik; `periods_per_year` `0` ya da `366`; `decimals` `9`; `period_rate_column` tabloda zaten var.
