# wind-shear-extrapolate 0.1.0 sözleşmesi

Görev: her satırda ölçüm yüksekliğindeki rüzgâr hızını üstel kayma yasasıyla (v2 = v1·(h2/h1)^α) hedef yüksekliğe taşır ve sonucu tek yeni sütun olarak en sona ekler. Kaynak: rüzgâr hızı profilinin üstel yasası (Hellmann üstel yasası; telif konusu olmayan genel tanım) u(z) = u_r·(z/z_r)^p, ABD hükümeti belgelerinde (kamu malı) verildiği biçimiyle: U.S. EPA, "User's Guide for the Industrial Source Complex (ISC3) Dispersion Models, Volume II" (EPA-454/B-95-003b, 1995), rüzgâr hızının ölçüm yüksekliğinden kaynak yüksekliğine üstel profil yasasıyla taşınması; ve U.S. DOE, "Wind Energy Resource Atlas of the United States" (Elliott ve diğ., DOE/CH 10093-4, 1986), rüzgâr kaynağının yüksekliğe göre 1/7 kuvvet yasasıyla ayarlanması. Kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır.

Kapsam: yalnız taşıma. İki yükseklikteki ölçümden kayma üssünü α = ln(v2/v1)/ln(h2/h1) ile kestirmek ayrı bir iştir, bu becerinin bir modu DEĞİLDİR (gerekirse ayrı beceri olarak tanımlanır). Logaritmik profil, atmosfer kararlılığı düzeltmesi, birim dönüşümü ve hava yoğunluğu kapsam dışıdır. α girdidir; beceri α'yı seçmez ya da kestirmez.

Girdi: `{"table": ortak tablo, "speed_column": ad, "measurement_height": kaynak, "target_height": kaynak, "alpha": kaynak, "output_column": ad, "decimals": 0–8 tam sayı}`; yedi alan da zorunludur; başka alan yok. `kaynak` tam olarak şu iki biçimden biridir: `{"column": ad}` (değer her satırda o sütundan okunur) ya da `{"constant": ondalık metin}` (her satırda aynı değer).

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `output_column` sütunu eklenmiş olarak. Başarı yanıtı `{"ok":true,"result":{"table": ...}}`.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir (JSON sayı, `null`, dizi geçersizdir).
- `kaynak` nesnesinde tam olarak bir alan bulunur: `column` ya da `constant`. İkisi birden, hiçbiri, başka bir alan, `null` ya da nesne olmayan değer geçersizdir. `column` değeri metin, `constant` değeri ondalık metindir (JSON sayı `10` geçersiz, `"10"` geçerli).
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`H` ≠ `h`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır. `speed_column` ve `column` biçiminde verilen her kaynak sütunu tabloda olmalıdır.
- Adı geçen girdi sütunları (`speed_column` ile `column` biçimindeki kaynakların adları) birbirinden farklıdır; aynı ad iki yerde geçerse girdi geçersizdir. İki yükseklik de `constant` olabilir ve aynı değeri taşıyabilir.
- `output_column` girdi tablosunda olmamalıdır (harf duyarlı: `V_hub` varken `v_hub` sorun değildir).
- Hız v1 (`speed_column`): ondalık metin, v1 ≥ 0 (`-0` sıfırdır ve geçerlidir; eksi değer geçersizdir). Birim serbesttir (m/s önerilir); sonuç v1'in biriminde yazılır, birim dönüşümü yoktur.
- Ölçüm yüksekliği h1 ve hedef yüksekliği h2: ondalık metin, h1 > 0 ve h2 > 0 (`0`, `-0`, eksi değer geçersizdir). İkisi aynı birimde verilir (m önerilir); beceri birimi denetleyemez, yalnız oranlarını kullanır. Üst sınır yoktur. h2 < h1 (aşağı taşıma) ve h2 = h1 geçerlidir.
- Kayma üssü α: ondalık metin, 0 ≤ α ≤ 1 (uçlar dahil). α < 0 geçersizdir (yükseklikle azalan hız bu yasayla modellenmez). α > 1 geçersizdir (fiziksel olarak olağan aralığın dışı; ölçüm hatası şüphesi, kapsam dışı).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`: nokta ayraç; baştaki sıfırlar geçerlidir (`010` = 10); `-0` sıfırdır. Boş hücre (`""`), yalnız boşluklu ya da boşluk içeren hücre (`" 5"`), `+5`, `5.`, `.5`, `1e3`, virgüllü yazım desene uymaz ve adı geçen sütunlarda geçersizdir. Hiçbir sütunda boş hücre "eksik değer" sayılıp atlanmaz.
- `constant` değerleri ve `decimals` satır olmasa da doğrulanır. `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz).
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo gereği metin olmaları gerekir) ve değiştirilmeden aktarılır.
- Bir satır = bir hesap; satırlar birbirinden bağımsızdır. Anahtar sütunu yoktur: yinelenen satırlar ya da aynı değerler olduğu gibi işlenir. Satır sırası korunur; beceri sıralamaz.
- Satırsız tablo: yalnız `output_column` adı eklenir, satır yoktur (kaynak sütunları yine tabloda olmalı, sabitler ve `decimals` yine doğrulanır).

## Hesap

Her satır için r = h2/h1 kesin kesirdir (Fraction).

1. Kesin durumlar (v* rasyoneldir; kesin kesirle hesaplanır ve doğrudan `decimals` basamağına `half_up` yuvarlanır, Decimal yaklaşığı kullanılmaz):
   - v1 = 0 → v* = 0 (her α ve r için).
   - r = 1 (h1 = h2, sayısal değerce: `80` = `80.0`) ya da α = 0 → v* = v1.
   - α = 1 → v* = v1·r.
2. Genel durum (öteki bütün satırlar): v* = v1·(h2/h1)^α = v1·exp(α·ln r), matematiksel (sonsuz kesinlikli) değer. v* çoğunlukla irrasyoneldir; bazen rasyoneldir (ör. r = 4, α = 0.5 → (h2/h1)^α = 2).
3. Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.

Sayısal kesinlik ve yuvarlama (genel durum):

- Tanım: çıkış değeri, v*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.25` → `2.3`) yuvarlanmışıdır.
- Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |v − v*| < 1e-40 olan bir v yaklaşığı bulunur. Mutlak hata koşulu bağlayıcıdır: v* 10^32'ye yaklaşabildiğinden 50'den çok basamak gerekebilir (ör. 120 basamaklı bağlam). Yöntem serbesttir (ör. Python `decimal` bağlamında `ln`, `exp`, `multiply`); yöntem seçimi sonucu değiştirmez.
- Yazım: v önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Bu iki adım, v* 30 basamaklı ızgarada bir değerse (tam yarı dahil; ör. v* = 2.25) ya da hedef yarım noktalardan en az 1e-30 uzaktaysa half_up(v*)'ı verir; test vektörleri genel durumda yalnız bu iki türden girdi kullanır.

Yazım (her iki durum):

- Değer her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Geçerli girdide v* ≥ 0'dır; negatif sıfır yazılmaz (`0.000`).
- Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` dışı; ör. çok büyük v1 ile çok büyük h2/h1) bütün girdi geçersizdir. v*'ın 10^33'ü aştığı kesin olan satırda hesap sürdürülmeden girdi geçersiz sayılabilir.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış; ara değerler 10 kesir basamağına kısaltılmıştır)

Örnek 1 (yükseklikler ve α sabit; `decimals` 3):

Girdi: `{"table":{"columns":["zaman","v10","not"],"rows":[["00:00","5.0","a"],["00:10","0",""],["00:20","7.25","b"]]},"speed_column":"v10","measurement_height":{"constant":"10"},"target_height":{"constant":"100"},"alpha":{"constant":"0.14"},"output_column":"v100","decimals":3}`

- r = 100/10 = 10; ln 10 = 2.3025850929…; α·ln r = 0.3223619130…; (h2/h1)^α = 10^0.14 = 1.3803842646…
- Satır 1: v* = 5.0 · 1.3803842646… = 6.9019213230… → `6.902`.
- Satır 2: v1 = 0 → kesin durum, v* = 0 → `0.000`.
- Satır 3: v* = 7.25 · 1.3803842646… = 10.0077859183… → `10.008`.
- `not` sütunu denetlenmez (boş hücre sorun değildir) ve aynen aktarılır.

Çıktı: `{"ok":true,"result":{"table":{"columns":["zaman","v10","not","v100"],"rows":[["00:00","5.0","a","6.902"],["00:10","0","","0.000"],["00:20","7.25","b","10.008"]]}}}`

Örnek 2 (yükseklikler ve α sütundan; aşağı taşıma, h1 = h2 ve iki tam yarı; `decimals` 1):

Girdi: `{"table":{"columns":["v","h1","h2","a"],"rows":[["6","40","160","0.5"],["8","100","50","0.2"],["9.35","80","80.0","0.3"],["1.125","25","100","0.5"]]},"speed_column":"v","measurement_height":{"column":"h1"},"target_height":{"column":"h2"},"alpha":{"column":"a"},"output_column":"v_hub","decimals":1}`

- Satır 1: r = 4, α = 0.5 → genel durum; (h2/h1)^α = 2 tam; v* = 12, 30 basamaklı ızgarada → `12.0`.
- Satır 2: r = 0.5 (aşağı taşıma); ln 0.5 = −0.6931471805…; α·ln r = −0.1386294361…; 0.5^0.2 = 0.8705505632…; v* = 8 · 0.8705505632… = 6.9644045063… → `7.0`.
- Satır 3: h1 = 80, h2 = 80.0 → r = 1 → kesin durum, v* = 9.35 tam yarı → `half_up` → `9.4`.
- Satır 4: r = 4, α = 0.5 → v* = 1.125 · 2 = 2.25; yaklaşık v 30 basamağa `half_even` ile 2.25'e iner, sonra `half_up` → `2.3` (`half_even` olsaydı `2.2`).

Çıktı: `{"ok":true,"result":{"table":{"columns":["v","h1","h2","a","v_hub"],"rows":[["6","40","160","0.5","12.0"],["8","100","50","0.2","7.0"],["9.35","80","80.0","0.3","9.4"],["1.125","25","100","0.5","2.3"]]}}}`

Örnek 3 (satırsız tablo): `{"table":{"columns":["v"],"rows":[]},"speed_column":"v","measurement_height":{"constant":"10"},"target_height":{"constant":"80"},"alpha":{"constant":"0.143"},"output_column":"v80","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["v","v80"],"rows":[]}}}`.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): hız `"-1"` ya da `""`; h1 `"0"`; h2 `"-10"`; α `"-0.1"` ya da `"1.01"`; `"alpha":{"constant":0.14}` (JSON sayı); `"alpha":{"column":"a","constant":"0.2"}`; `"alpha":{}`; satırsız tabloda `"target_height":{"constant":"0"}`; `speed_column` ile `measurement_height.column` aynı ad; tabloda olmayan `alpha.column`; tabloda zaten olan `output_column`; `decimals` `9`; fazladan `"mode"` alanı.
