# content-uniformity-av 0.1.0 sözleşmesi

Görev: birim içerik sonuçlarından (etiket miktarının yüzdesi) parti (grup) başına kabul değerini AV = |M − X̄| + k·s hesaplar ve L1 = 15.0 (n = 30'da ayrıca L2 = %25) ölçütüyle karşılaştırır. Kaynak: U.S. FDA, Guidance for Industry, "Q4B Evaluation and Recommendation of Pharmacopoeial Texts for Use in the ICH Regions, Annex 6: Uniformity of Dosage Units General Chapter" (ABD hükümeti belgesi, kamu malı; Ph. Eur. 2.9.40, JP 6.02 ve USP <905> metinlerinin birbirinin yerine kullanılabilirliğini kabul eder). AV formülü, k değerleri, M kuralı ve L1/L2 bu uyumlaştırılmış farmakope bölümünün yaygın yayımlanmış tanımıdır; telifli USP <905> metni ve tabloları kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "value_column": ad, "group_column": ad, "decimals": 0–8 tam sayı}`; `group_column` isteğe bağlıdır (yoksa bütün tablo tek partidir), diğerleri zorunludur; başka alan yok; `value_column` ile `group_column` farklıdır ve ikisi de tabloda vardır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

- Bir satır = bir dozaj biriminin içerik sonucu (etiket miktarının %'si, ör. `99.2`). Birim kimliği sütunu yoktur; aynı değerin birden çok satırda geçmesi olağandır ve her satır ayrı birim sayılır.
- Değer ondalık metin ve ≥ 0.
- Parti başına birim sayısı n yalnız 10 (1. aşama, k = 2.4) ya da 30 (2. aşama: ilk 10 + ek 20 birimin tamamı, k = 2.0) olabilir; başka n geçersizdir.
- X̄ = Σx / n (kesin kesir). Referans değer M: 98.5 ≤ X̄ ≤ 101.5 ise M = X̄; X̄ < 98.5 ise M = 98.5; X̄ > 101.5 ise M = 101.5. Hedef içerik T ≤ 101.5 varsayılır; T > 101.5 durumu ve T girdisi kapsam dışıdır.
- s örneklem standart sapmasıdır (n − 1): V = Σ(x − X̄)² / (n − 1) kesin kesir. s = 0 geçerlidir (AV = |M − X̄|).
- Hesap yolu: Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])` ile, sırası değişmeden: `v = C.divide(Decimal(V.pay), Decimal(V.payda))`; `s = C.sqrt(v)`; `ks = C.multiply(Decimal(k), s)` (k `2.4` ya da `2.0`); `d = C.divide(Decimal(D.pay), Decimal(D.payda))`, burada D = |M − X̄| kesin kesir; `AV = C.add(d, ks)`. Bölmeler doğru yuvarlanmıştır (pay/payda sadeleştirilmiş olsun olmasın aynı sonuç), `sqrt` doğru yuvarlanmıştır; her uyumlu uygulama aynı 50 basamaklı değeri verir. `math` modülü ve kayan nokta YASAKTIR.
- Karar (`result`), yuvarlanmamış değerlerle: n = 10: 50 basamaklı AV ≤ 15 ise `pass`, değilse `fail`. n = 30: 50 basamaklı AV ≤ 15 VE her birim x için 0.75·M ≤ x ≤ 1.25·M (kesin, iki sınır dahil; L2 = 25 → (1 − 0.25)M ve (1 + 0.25)M) ise `pass`, değilse `fail`. n = 10'da L2 denetlenmez. n = 10'da `fail`, partinin reddi değil 1. aşama ölçütünün sağlanmadığı (20 ek birimle 2. aşamaya geçilmesi gerektiği) anlamındadır; aşama yönetimi beceri dışındadır.
- Yazım: `mean` kesin X̄'dan, `reference_value` kesin M'den, `stdev` 50 basamaklı s'den, `av` 50 basamaklı AV'den `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `3.375`→`3.38`) tek adımda yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. `n` ondalıksız tam sayı metnidir (`10` ya da `30`). Yuvarlanmış değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir (INVALID_INPUT).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse), `n`, `mean`, `stdev`, `reference_value`, `av`, `result`. Satırlar: parti başına bir satır, partiler ilk görüldükleri sırayla; `group_column` yoksa tek satır. Girdi tablosundaki diğer sütunlar çıkışa geçmez ve hücreleri denetlenmez (yalnız ortak tablo gereği metindir). Sabit adların girdi tablosunda bulunması sorun değildir, ama `group_column` sabit adlardan biriyse girdi geçersizdir.
- Parti anahtarı birebir dizgi eşitliğidir (harf duyarlı, kırpmasız); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı parti adlarıdır.
- Satırsız tablo: satırsız sonuç (yalnız başlık), `group_column` verilmiş olsun olmasın.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre, boşluklu hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (iki parti, n = 10, `decimals` 2):

Girdi: `{"table":{"columns":["parti","icerik"],"rows":[["A","99.2"],["A","101.5"],["A","98.7"],["A","100.4"],["A","97.9"],["A","102.1"],["A","99.8"],["A","100.6"],["A","98.3"],["A","101.0"],["B","95.0"],["B","97.5"],["B","96.2"],["B","98.1"],["B","94.8"],["B","96.9"],["B","97.3"],["B","95.6"],["B","96.0"],["B","97.6"]]},"value_column":"icerik","group_column":"parti","decimals":2}`

- A: Σx = 999.5, X̄ = 99.95 → aralıkta, M = 99.95, D = 0. V = 713/360; v = 1.9805555555555555555555555555555555555555555555556; s = 1.4073221221723033639365569165449749012597407550565; ks = 2.4·s = 3.3775730932135280734477365997079397630233778121356; AV = 0 + ks → `3.38`; AV ≤ 15 → `pass`.
- B: Σx = 965, X̄ = 96.5 < 98.5 → M = 98.5, D = 2. V = 593/450; v = 1.3177777777777777777777777777777777777777777777778; s = 1.1479450238481709528951822514424788390486733327510; ks = 2.7550680572356102869484374034619492137168159986024; AV = 4.7550680572356102869484374034619492137168159986024 → `4.76` → `pass`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","n","mean","stdev","reference_value","av","result"],"rows":[["A","10","99.95","1.41","99.95","3.38","pass"],["B","10","96.50","1.15","98.50","4.76","pass"]]}}}`

Örnek 2 (n = 30, L2 ihlali; grup sütunu yok, `decimals` 2): `value_column` hücreleri 29 kez `100` ve bir kez `70`. X̄ = 2970/30 = 99 → M = 99, D = 0. Σ(x − X̄)² = 29·1 + 29² = 870, V = 870/29 = 30; s = √30 = 5.4772255750516611345696978280080213395274469499798; ks = 2.0·s = 10.954451150103322269139395656016042679054893899960; AV → `10.95` ≤ 15, ama 70 < 0.75·99 = 74.25 → `fail`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["n","mean","stdev","reference_value","av","result"],"rows":[["30","99.00","5.48","99.00","10.95","fail"]]}}}`

Örnek 3 (L1 aşımı, n = 10, `decimals` 1): değerler 90, 110, 85, 115, 92, 108, 88, 112, 95, 105 → X̄ = 100, M = 100, V = 124, s = 11.135528725660043844238942597837099040952786755141, AV = 26.725268941584105226173462234809037698286688212338 → n `10`, mean `100.0`, stdev `11.1`, reference_value `100.0`, av `26.7`, `fail`.

Örnek 4 (geçersiz): bir partide 9 ya da 20 satır; değer `""`, `"-1"` ya da `"99,2"`; `group_column` `"av"`; `value_column` ile `group_column` aynı ad; `decimals` `"2"` → INVALID_INPUT, çıkış 2.
