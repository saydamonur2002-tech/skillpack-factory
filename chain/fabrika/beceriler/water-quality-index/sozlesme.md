# water-quality-index 0.1.0 sözleşmesi

Görev: her satırda (numune) istekte tanımlanan parametre ölçümlerinden ağırlıklı aritmetik su kalitesi indeksini (WQI) hesaplar ve tek yeni sütun olarak, istenirse bir sınıf sütunuyla birlikte, en sona ekler. Kaynak: Horton (1965), "An index number system for rating water quality", J. Water Pollution Control Federation 37(3); Brown, McClelland, Deininger ve Tozer (1972), "A water quality index — crashing the psychological barrier", Indicators of Environmental Quality. Yalnız ağırlıklı aritmetik indeksin tanımı ve formülü kullanılır; kaynaklardaki parametre listeleri, standart değerler, ağırlıklar ve sınıf ölçekleri gömülmez, hepsi istekte verilir.

Girdi: `{"table": ortak tablo, "parameters": [{"column": ad, "standard": ondalık metin, "ideal": ondalık metin, "weight": ondalık metin}, ...], "output_column": ad, "decimals": 0–8 tam sayı, "classes": {"column": ad, "upper_bounds": [ondalık metin, ...], "labels": [metin, ...]}}`; `classes` isteğe bağlıdır (yoksa sınıf sütunu yazılmaz), diğerleri zorunludur; kökte ve iç nesnelerde başka alan yok, her parametre nesnesinde tam bu dört alan.

- Parametreler: `parameters` en az 1 öğe. `column` tabloda bulunan bir sütundur ve parametreler arasında birbirinden farklıdır (aynı sütun iki kez geçerse girdi geçersizdir). `standard` S_i > 0. `ideal` V_i0 herhangi bir ondalık metin (ör. pH için `7`, çoğu kirletici için `0`); varsayılan yoktur, her parametrede açıkça verilir. `weight` w_i > 0; K/S_i gibi türetilmiş ağırlık hesaplanmaz, verilen sayı aynen kullanılır. S_i ile V_i0 sayısal değerce eşitse (`7` ve `7.0` dahil) girdi geçersizdir. Bu kurallar satır olmasa da doğrulanır.
- Ölçüm V_i: o satırın `column` hücresi; ondalık metin, işareti serbesttir (alan denetimi yapılmaz). Eksik ölçüm atlanmaz ve sıfır sayılmaz: parametre sütunlarından birinde boş ya da sayı olmayan hücre bütün girdiyi geçersiz yapar; eksik veri zincirde önce ayıklanır.
- Alt indeks: q_i = 100 · |V_i − V_i0| / |S_i − V_i0|.
- Karar (eksi alt indeks): mutlak değer kullanılır, q_i her zaman ≥ 0'dır. Gerekçe: indeks her parametrenin ideal değerden sapmasını standart değere kadarki aralığa göre ölçer; ideal değerin altında kalan bir ölçüm (ör. pH 6.4, ideal 7, standart 8.5) eksi alt indeks verip diğer parametrelerin kirliliğini toplamda gizlememelidir. Literatürde sık geçen "farkın cebirsel işareti gözetilmez" uygulamasına karşılık gelir. Paydadaki mutlak değer, standardın idealin altında olduğu parametrelerde (ör. çözünmüş oksijen) aynı yönü korur; S_i > V_i0 olan parametrelerde ideal ve standart arasındaki ölçümler için sonuç formülün işaretli biçimiyle aynıdır.
- İndeks: WQI = Σ (w_i · q_i) / Σ w_i (toplamlar `parameters` sırasıyla bütün parametreler üzerinde). Hesap kesin kesirle (Fraction; kayan nokta yok); q_i ara değerleri yuvarlanmaz. WQI kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.5`, `decimals` 0 → `1`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz. WQI için üst sınır yoktur (100'ü aşabilir; standardı aşan ölçüm).
- `decimals` JSON tam sayısıdır ve 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz); satır olmasa da doğrulanır.
- Sınıflar (`classes` verilirse): `upper_bounds` en az 1 öğe, ondalık metin, sayısal değerce kesin artan (`50` ile `50.0` eşittir → geçersiz; eksi sınır kabul edilir). `labels` tam olarak `upper_bounds` sayısı + 1 öğe; her biri boş olmayan ve birbirinden farklı metin (birebir dizgi; yalnız boşluktan oluşan etiket geçerlidir ve aynen yazılır). k sınır u1 < … < uk için, karşılaştırılan değer x olmak üzere: `labels[0]`: x ≤ u1; `labels[i]` (1 ≤ i < k): u_i < x ≤ u_(i+1); `labels[k]`: x > uk. Üst sınır dahil, alt sınır hariçtir; her değer tam bir etikete düşer. Karar: x, sütuna yazılan yuvarlanmış WQI değeridir (kesin değer değil); böylece okuyucunun gördüğü sayı ile sınıf her zaman tutarlıdır. Gömülü sınıf tablosu yoktur. `classes` satır olmasa da doğrulanır.
- Çıkış: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Girdi tablosunun bütün sütunları ve hücreleri aynı sırayla, değiştirilmeden yazılır; sonuna `output_column`, `classes` verilmişse ardından `classes.column` eklenir. Satır sırası girdi sırasıdır; satır eklenmez, silinmez, birleştirilmez. Numune kimliği gibi anahtar kavramı yoktur: aynı kimliği taşıyan satırlar ayrı ayrı hesaplanır.
- `output_column` ve `classes.column` tabloda yoktur ve birbirinden farklıdır; aksi halde girdi geçersizdir (üzerine yazılmaz).
- Satırsız tablo (`rows` `[]`): yeni sütun adları eklenir, sonuç satırsızdır; parametre ve sınıf kuralları, sütunların varlığı ve ad çakışması yine denetlenir.
- Sınır: yazılacak WQI değeri ondalık metin desenine (en çok 32 tam basamak, yuvarlamadan sonra) sığmazsa bütün girdi INVALID_INPUT olur (ör. standart idealden `0.00000001` uzakken ölçüm idealden `10000000000000000000000000` uzak).
- Hücreler ve sayısal alanlar: parametre sütunlarındaki her hücre ve `standard`, `ideal`, `weight`, `upper_bounds` öğeleri JSON metnidir ve ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ile birebir eşleşir (nokta ayraç; kırpma yok). JSON sayısı (`8.5`), boş metin, yalnız boşluk, baştaki ya da sondaki boşluk, `+5`, `1,5`, `1e3`, `.5`, `5.` geçersizdir. `-0` sıfırdır.
- Adı geçmeyen sütunlar denetlenmez: içerikleri herhangi bir metin olabilir (boş metin dahil) ve aynen yazılır.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`pH` ≠ `ph`), kırpma ya da Unicode normalleştirmesi yapılmaz. Yalnız boşluktan oluşan bir ad (ör. `" "`) boş değildir, geçerli bir addır ve yalnız aynı dizgiyle eşleşir. İstekteki ad boş dizgi `""` ise girdi geçersizdir.
- Ortak tablo: `columns` en az bir öğe, her biri boş olmayan ve birbirinden farklı metin; her satır başlık genişliğinde ve her hücresi JSON metni.
- Kurala uymayan tek bir hücre ya da tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örneklerdeki standart, ideal, ağırlık ve sınıf sınırı değerleri yalnız elle hesap için uydurulmuştur; hiçbir yönetmelik ya da standarttan alınmamıştır ve sözleşmenin parçası değildir.

Örnek 1 (`decimals` 2, sınıflı):

```json
{"table":{"columns":["sample","ph","tds","no3"],
  "rows":[["s1","7.75","250","9"],["s2","6.4","100","0"],["s3","7","1","1"]]},
 "parameters":[{"column":"ph","standard":"8.5","ideal":"7","weight":"1"},
               {"column":"tds","standard":"500","ideal":"0","weight":"2"},
               {"column":"no3","standard":"45","ideal":"0","weight":"1"}],
 "output_column":"wqi","decimals":2,
 "classes":{"column":"class","upper_bounds":["25","50","75","100"],"labels":["A","B","C","D","E"]}}
```

Σ w = 4.

- s1: q_ph = 100 · 0.75 / 1.5 = 50; q_tds = 100 · 250 / 500 = 50; q_no3 = 100 · 9 / 45 = 20; WQI = (50 + 2·50 + 20) / 4 = 42.5 → `42.50`; 25 < 42.50 ≤ 50 → `B`.
- s2: q_ph = 100 · |6.4 − 7| / 1.5 = 40 (mutlak değer; işaretli formül −40 verirdi); q_tds = 20; q_no3 = 0; WQI = (40 + 40 + 0) / 4 = 20 → `20.00` → `A`.
- s3: q_ph = 0; q_tds = 0.2; q_no3 = 100/45 = 2.2222…; WQI = (0 + 0.4 + 2.2222…) / 4 = 0.65555… → `0.66` → `A`.

```json
{"ok":true,"result":{"table":{"columns":["sample","ph","tds","no3","wqi","class"],
  "rows":[["s1","7.75","250","9","42.50","B"],
          ["s2","6.4","100","0","20.00","A"],
          ["s3","7","1","1","0.66","A"]]}}}
```

Örnek 2 (`decimals` 0, tek parametre, half_up ve sınıfın yuvarlanmış değerle seçilmesi):

```json
{"table":{"columns":["id","x"],"rows":[["r1","1.5"],["r2","0.015"],["r3","1.512"],["r4","4.5"]]},
 "parameters":[{"column":"x","standard":"3","ideal":"0","weight":"1"}],
 "output_column":"wqi","decimals":0,
 "classes":{"column":"class","upper_bounds":["25","50","75","100"],"labels":["A","B","C","D","E"]}}
```

- r1: q = 100 · 1.5 / 3 = 50 → `50`; 50 ≤ 50 → `B` (üst sınır dahil).
- r2: q = 0.5 → `1` (tam yarı, sıfırdan uzağa) → `A`.
- r3: q = 50.4 → `50`; yazılan değer 50 olduğundan `B` (kesin 50.4 olsaydı `C` olurdu).
- r4: q = 150 → `150` → `E` (100'ü aşan WQI geçerlidir).

```json
{"ok":true,"result":{"table":{"columns":["id","x","wqi","class"],
  "rows":[["r1","1.5","50","B"],["r2","0.015","1","A"],["r3","1.512","50","B"],["r4","4.5","150","E"]]}}}
```

Örnek 3 (geçersiz): Örnek 2'de parametre `{"column":"x","standard":"3","ideal":"3.0","weight":"1"}` (S_i = V_i0) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Aynı sonuç: `weight` `"0"`, `standard` `"-1"`, aynı `column` iki parametrede, `labels` sayısı `upper_bounds` sayısı + 1 değil, `classes.column` `output_column` ile aynı, `x` sütununda boş hücre `""`.
