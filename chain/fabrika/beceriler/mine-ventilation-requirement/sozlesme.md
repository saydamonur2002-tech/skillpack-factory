# mine-ventilation-requirement 0.1.0 sözleşmesi

Görev: her satırda (bir çalışma bölgesi) dizel güç ve personel sayısından, girdi olarak verilen birim debilerle dizel bileşenini, personel bileşenini ve gereken temiz hava debisini hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki formül; dizel bileşeni = toplam dizel gücü × kW başına hava debisi, personel bileşeni = kişi sayısı × kişi başı hava debisi, gereken debi = iki bileşenin toplamı ya da büyüğü. Dizel motorlar için güce bağlı ilan edilmiş havalandırma miktarı yaklaşımı kamu malı ABD federal mevzuatında (30 CFR Part 7 Subpart E, MSHA dizel motor onayı; 30 CFR Part 75 hava miktarı hükümleri) yer alır; oranlar ve birleştirme kuralı ülkeye ve kuruma göre değiştiğinden beceriye gömülmez, telifli tablo ya da kod kullanılmaz.

Girdi: `{"table": ortak tablo, "diesel_power": kaynak, "air_per_kw": kaynak, "personnel": kaynak, "air_per_person": kaynak, "combine": "sum" | "max", "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak: `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 0.06}` geçersiz). Aynı sütun birden çok alana verilebilir.
- Mevzuat ya da kurum değerleri (kW başına debi, kişi başı debi, birleştirme kuralı) beceriye gömülmez; her biri girdi alanıdır. Varsayılan değer yoktur.
- Anlamlar ve birimler: `diesel_power` P bölgede aynı anda çalışan dizel ekipmanın toplam gücü (kW); `air_per_kw` qd kW başına hava debisi (ör. m³/s/kW); `personnel` N bölgedeki en çok kişi sayısı; `air_per_person` qp kişi başı hava debisi. qd ve qp aynı debi biriminde verilmelidir (ör. ikisi de m³/s); çıkışlar bu birimdedir. Birim dönüşümü yoktur, birim denetlenemez.
- Aralıklar (satır başına; sabitler satır olmasa da denetlenir): P ≥ 0, qd ≥ 0, qp ≥ 0; N tam sayı değerli ve ≥ 0 (`12.0` tam sayıdır ve 12 sayılır, `12.5` geçersiz). Sıfır değerler geçerlidir (dizelsiz ya da personelsiz bölge); her iki bileşen 0 ise gereken debi `0` olarak yazılır ve bu bir hata değildir. Bu beceride alanlar arası kural yoktur.
- `combine` JSON metnidir ve tam olarak `"sum"` ya da `"max"` olmalıdır (harf duyarlı; `"SUM"`, `"Max"`, `" sum"`, `""` geçersiz). Satır olmasa da doğrulanır. `"sum"`: gereken debi = dizel bileşeni + personel bileşeni; `"max"`: gereken debi = ikisinin büyüğü (eşitse o değer).
- Hesap (kesin kesir aritmetiği, kayan nokta yok, ara yuvarlama yok):
  - `diesel_airflow` = P × qd
  - `personnel_airflow` = N × qp
  - `required_airflow` = kesin `diesel_airflow` ile kesin `personnel_airflow`'un toplamı (`sum`) ya da büyüğü (`max`); yuvarlanmış bileşenlerden hesaplanmaz.
- Yuvarlama: her çıkış değeri kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `9.125`→`9.13`) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`-0` girdisi 0 sayılır; sonuç `0.00`).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: yuvarlanmış bir çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `diesel_airflow`, `personnel_airflow`, `required_airflow` eklenir; satır sırası korunur. Bu üç ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı bölge adı birden çok satırda geçse de satırlar ayrı ayrı hesaplanır, toplanmaz (yinelenen satır hata değildir, tekilleştirme yapılmaz; bölge toplamı gerekiyorsa zincirde table-group-sum kullanılır).
- Satırsız tablo: sütunlara üç ad eklenir, `rows` boş dizidir; `column` kaynaklarının sütunları yine tabloda bulunmalıdır, sabitler, `combine` ve `decimals` yine doğrulanır.
- Kapsam dışı: asgari hava hızı, gaz/toz seyreltme debisi, kaçak ve sızıntı payı, ağ (Hardy Cross) çözümü, birim dönüşümü.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`kW` ile `kw` farklı sütundur), kırpma yapılmaz (`" kW"` ile `"kW"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. `column` değeri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen (kaynak olarak verilen) sütunlarda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir (boş hücre 0 sayılmaz). Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değerleri buna uyar. `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, `sum`): girdi
`{"table":{"columns":["zone","kw","people"],"rows":[["Z1","350","12"],["Z2","0","25"]]},"diesel_power":{"column":"kw"},"air_per_kw":{"constant":"0.06"},"personnel":{"column":"people"},"air_per_person":{"constant":"0.1"},"combine":"sum","decimals":2}`

- Z1: 350 × 0.06 = 21 → `21.00`; 12 × 0.1 = 1.2 → `1.20`; 21 + 1.2 = 22.2 → `22.20`.
- Z2: 0 × 0.06 = 0 → `0.00`; 25 × 0.1 = 2.5 → `2.50`; 0 + 2.5 → `2.50`.

çıktı
`{"ok":true,"result":{"table":{"columns":["zone","kw","people","diesel_airflow","personnel_airflow","required_airflow"],"rows":[["Z1","350","12","21.00","1.20","22.20"],["Z2","0","25","0.00","2.50","2.50"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, `max`, tam yarı yuvarlama): girdi
`{"table":{"columns":["zone","kw","people"],"rows":[["A","182.5","5"],["B","40","100"]]},"diesel_power":{"column":"kw"},"air_per_kw":{"constant":"0.05"},"personnel":{"column":"people"},"air_per_person":{"constant":"0.025"},"combine":"max","decimals":2}`

- A: 182.5 × 0.05 = 9.125 → `9.13` (tam yarı, `half_up`); 5 × 0.025 = 0.125 → `0.13`; max(9.125, 0.125) = 9.125 → `9.13`.
- B: 40 × 0.05 = 2 → `2.00`; 100 × 0.025 = 2.5 → `2.50`; max = 2.5 → `2.50`.

çıktı
`{"ok":true,"result":{"table":{"columns":["zone","kw","people","diesel_airflow","personnel_airflow","required_airflow"],"rows":[["A","182.5","5","9.13","0.13","9.13"],["B","40","100","2.00","2.50","2.50"]]}}}`, çıkış 0.

Örnek 3 (elle hesap, `sum`, kesin toplam): Örnek 2'nin girdisi `"combine":"sum"` ile → A: `required_airflow` = 9.125 + 0.125 = 9.25 → `9.25` (yuvarlanmış bileşenlerin toplamı olan 9.26 değil); B: 2 + 2.5 = 4.5 → `4.50`. çıktı
`{"ok":true,"result":{"table":{"columns":["zone","kw","people","diesel_airflow","personnel_airflow","required_airflow"],"rows":[["A","182.5","5","9.13","0.13","9.25"],["B","40","100","2.00","2.50","4.50"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in parametreleriyle `{"columns":["zone","kw","people"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["zone","kw","people","diesel_airflow","personnel_airflow","required_airflow"],"rows":[]}}}`, çıkış 0.

Örnek 5 (geçersiz): Örnek 1'de Z1 satırı `["Z1","350","12.5"]` (kesirli kişi), `["Z1","-10","12"]` (negatif güç), `["Z1","","12"]` (boş hücre), ya da `"combine":"Sum"`, ya da `"air_per_kw":{"constant":"-0.06"}`, ya da `combine` alanı eksikse çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
