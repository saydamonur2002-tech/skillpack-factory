# truck-shovel-match 0.1.0 sözleşmesi

Görev: her satırda kova hacmi, doluluk faktörü, gevşek malzeme yoğunluğu, kamyon kapasitesi ve çevrim sürelerinden kamyon başına kova geçiş sayısını, kamyon yükünü, kamyon çevrim süresini, gereken kamyon sayısını ve eşleşme faktörünü hesaplar ve beş yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki formüller; eşleşme faktörü MF = (kamyon sayısı × yükleyicinin bir kamyonu yükleme süresi) / (yükleyici sayısı × kamyon çevrim süresi) (Douglas, 1964 tanımı); kova yükü = hacim × doluluk × gevşek yoğunluk. Üretici performans el kitabı tabloları ya da kod kullanılmaz.

Girdi: `{"table": ortak tablo, "bucket_capacity": kaynak, "fill_factor": kaynak, "loose_density": kaynak, "truck_payload": kaynak, "shovel_cycle_time": kaynak, "truck_travel_time": kaynak, "shovel_count": kaynak, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak: `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 90}` geçersiz). Aynı sütun birden çok alana verilebilir.
- Kamyon kapasitesi, doluluk faktörü, yoğunluk gibi ekipmana, malzemeye ve kuruma göre değişen değerler beceriye gömülmez; her biri girdi alanıdır. Varsayılan değer yoktur.
- Anlamlar ve birimler: `bucket_capacity` Vb kova hacmi (m³); `fill_factor` k doluluk faktörü (boyutsuz); `loose_density` ρ gevşek malzeme yoğunluğu (t/m³); `truck_payload` P kamyonun izin verilen yük kapasitesi (t; Vb × k × ρ ile aynı kütle birimi); `shovel_cycle_time` ts yükleyicinin bir kova geçişi süresi; `truck_travel_time` tr kamyon çevriminin yükleme dışındaki kısmı (dolu gidiş, boşaltma, boş dönüş, manevra ve bekleme toplamı); `shovel_count` Ns aynı kamyon filosuna yükleme yapan yükleyici sayısı. ts ve tr aynı zaman birimindedir (ör. saniye); `truck_cycle_time` bu birimle yazılır. Birim dönüşümü yoktur, birim denetlenemez.
- Aralıklar (satır başına; sabitler satır olmasa da kendi aralığına göre denetlenir): Vb > 0, k > 0 (üst sınır denetlenmez; tepeleme nedeniyle 1'den büyük olabilir), ρ > 0, P > 0, ts > 0, tr > 0. Ns tam sayı değerli ve ≥ 1 (`2.0` tam sayıdır ve 2 sayılır, `2.5` ve `0` geçersiz).
- Hesap (kesin kesir aritmetiği, kayan nokta yok, ara yuvarlama yok):
  - kova yükü mb = Vb × k × ρ
  - `passes` n = ⌊P / mb⌋ — AŞAĞI yuvarlanır (kamyon kapasitesi aşılmaz; P / mb tam sayıysa değişmez). n = 0 (yani mb > P) ise satır geçersizdir ve bütün girdi INVALID_INPUT olur. Alanlar arası bu kural yalnız satırlarda denetlenir; satırsız tabloda denetlenmez.
  - `truck_load` = n × mb
  - yükleme süresi tL = n × ts; `truck_cycle_time` Tc = tL + tr
  - `truck_count` N = ⌈Ns × Tc / tL⌉ — YUKARI yuvarlanır (yükleyici kamyon beklemez; Ns × Tc / tL tam sayıysa değişmez)
  - `match_factor` MF = N × tL / (Ns × Tc); yukarı yuvarlama nedeniyle her zaman MF ≥ 1 (1: tam eşleşme, > 1: kamyonlar yükleyicide bekler). Aşağı yuvarlanmış kamyon sayısı seçeneği yoktur.
- Yazım: `passes` ve `truck_count` ondalıksız tam sayı metnidir (`decimals`'tan bağımsız). `truck_load`, `truck_cycle_time`, `match_factor` kesin değerlerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `126.225`→`126.23`) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1` ve `decimals` 3 → `1.000`). Bütün çıkışlar pozitif olduğundan `-0` oluşmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: herhangi bir çıkış değerinin (yuvarlanmış ya da tam sayı) tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `passes`, `truck_load`, `truck_cycle_time`, `truck_count`, `match_factor` eklenir; satır sırası korunur. Bu beş ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, tekilleştirme yapılmaz).
- Satırsız tablo: sütunlara beş ad eklenir, `rows` boş dizidir; `column` kaynaklarının sütunları yine tabloda bulunmalıdır, sabitler ve `decimals` yine doğrulanır.
- Kapsam dışı: kuyruk teorisi, iş verimi/kullanılabilirlik çarpanları (gerekiyorsa sürelere önceden katılır), saatlik üretim, karışık kamyon filosu.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Payload` ile `payload` farklı sütundur), kırpma yapılmaz (`" tr"` ile `"tr"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. `column` değeri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen (kaynak olarak verilen) sütunlarda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değerleri buna uyar. `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap): girdi
`{"table":{"columns":["route","tr"],"rows":[["R1","600"],["R2","650"]]},"bucket_capacity":{"constant":"12"},"fill_factor":{"constant":"0.9"},"loose_density":{"constant":"1.8"},"truck_payload":{"constant":"90"},"shovel_cycle_time":{"constant":"30"},"truck_travel_time":{"column":"tr"},"shovel_count":{"constant":"1"},"decimals":3}`

- Ortak: mb = 12 × 0.9 × 1.8 = 19.44 t; P / mb = 90 / 19.44 = 4.6296… → n = 4 (aşağı); yük 4 × 19.44 = 77.76 → `77.760`; tL = 4 × 30 = 120 s.
- R1: Tc = 120 + 600 = 720 → `720.000`; N = ⌈1 × 720 / 120⌉ = ⌈6⌉ = 6 (tam sayı, değişmez); MF = 6 × 120 / (1 × 720) = 1 → `1.000`.
- R2: Tc = 770 → `770.000`; N = ⌈770 / 120⌉ = ⌈6.4166…⌉ = 7; MF = 840 / 770 = 1.090909… → `1.091`.

çıktı
`{"ok":true,"result":{"table":{"columns":["route","tr","passes","truck_load","truck_cycle_time","truck_count","match_factor"],"rows":[["R1","600","4","77.760","720.000","6","1.000"],["R2","650","4","77.760","770.000","7","1.091"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, iki yükleyici, tam yarı yuvarlama): girdi
`{"table":{"columns":["pit"],"rows":[["P1"]]},"bucket_capacity":{"constant":"15"},"fill_factor":{"constant":"0.85"},"loose_density":{"constant":"1.65"},"truck_payload":{"constant":"136"},"shovel_cycle_time":{"constant":"33"},"truck_travel_time":{"constant":"900"},"shovel_count":{"constant":"2"},"decimals":2}`

- mb = 15 × 0.85 × 1.65 = 21.0375 t; 136 / 21.0375 = 6.4646… → n = 6; yük 6 × 21.0375 = 126.225 → `126.23` (tam yarı, `half_up`); tL = 6 × 33 = 198; Tc = 198 + 900 = 1098 → `1098.00`; N = ⌈2 × 1098 / 198⌉ = ⌈11.0909…⌉ = 12; MF = 12 × 198 / (2 × 1098) = 2376 / 2196 = 1.081967… → `1.08`.

çıktı
`{"ok":true,"result":{"table":{"columns":["pit","passes","truck_load","truck_cycle_time","truck_count","match_factor"],"rows":[["P1","6","126.23","1098.00","12","1.08"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin parametreleriyle `{"columns":["pit"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["pit","passes","truck_load","truck_cycle_time","truck_count","match_factor"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 2'de `"truck_payload":{"constant":"15"}` (mb = 21.0375 > 15, n = 0), ya da `"shovel_count":{"constant":"1.5"}`, ya da `"shovel_count":{"constant":"0"}`, ya da `"truck_travel_time":{"constant":"0"}`, ya da `"decimals":"2"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
