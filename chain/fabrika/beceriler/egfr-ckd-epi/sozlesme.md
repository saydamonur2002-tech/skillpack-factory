# egfr-ckd-epi 0.1.0 sözleşmesi

Görev: her satırda serum kreatinin, yaş ve cinsiyetten CKD-EPI 2021 kreatinin denklemiyle (ırk katsayısız) tahmini glomerül filtrasyon hızını (eGFR, mL/dk/1.73 m²) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: Inker ve ark., "New Creatinine- and Cystatin C-Based Equations to Estimate GFR without Race", N Engl J Med, 2021 (yayımlanmış formül; atıf ve katsayılar bellekten verilmiştir, doğrulanmadı). Kılavuz (ör. KDIGO) ya da hesaplayıcı metni kopyalanmamıştır; yalnız formülün katsayıları olgu olarak verilir.

Katsayı denetimi: katsayılar bellekten yazılmış ve aşağıdaki elle hesaplanmış örneklerle iç tutarlılık açısından denetlenmiştir (ör. 50 yaş, kreatinin 1.0 mg/dL: kadında yaklaşık 68.6, erkekte yaklaşık 91.7). Bu, yayımlanmış makaleyle karşılaştırma değildir; kullanım öncesi katsayıların asıl kaynaktan doğrulanması kullanıcıya aittir.

Bu beceri tıbbi tanı, klinik karar, hasta sonucu onayı, böbrek hastalığı evrelemesi, ilaç dozu ya da tedavi önerisi değildir; yalnız verilen sayılara yayımlanmış formülün aritmetiğini uygular.

Girdi: `{"table": ortak tablo, "creatinine_column": ad, "age_column": ad, "sex_column": ad, "female_label": metin, "male_label": metin, "output_column": ad, "decimals": 0–4 tam sayı}`; sekiz alanın hepsi zorunludur, başka alan yok. Kip alanı yoktur; cinsiyet bir tablo sütunundan satır başına okunur.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma ve Unicode normalleştirme yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tabloda birebir varsa bulunur.
- `creatinine_column`, `age_column`, `sex_column` tabloda vardır ve üçü birbirinden farklıdır. `output_column` tabloda yoktur.
- Bir satır = bir sonuç. Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, tekilleştirme yapılmaz).
- Kreatinin (Scr): mg/dL biriminde ondalık metin ve Scr > 0. Desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir). `0`, `-0`, negatif, boş hücre, yalnız boşluk, baştaki/sondaki boşluk, `+`, `.5`, `5.`, üs gösterimi ve virgül geçersizdir. Üst sınır yoktur; birim dönüşümü yapılmaz (µmol/L verilirse sonuç anlamsızdır, beceri bunu ayırt etmez).
- Yaş: tam yıl, `^[0-9]{1,3}$` desenine uyan tam sayı metni ve 18 ≤ yaş ≤ 120 (iki uç dahil). Baştaki sıfır kabul edilir ve değere bakılır (`018` = 18). `45.0`, `45.5`, `-20`, `""`, `" 45"` geçersizdir; 18'den küçük ya da 120'den büyük değer geçersizdir.
- Cinsiyet: hücre `female_label` ya da `male_label` ile birebir eşit olmalıdır (harf duyarlı, kırpma yok); başka her değer (boş hücre dahil) geçersizdir. `female_label` ve `male_label` boş olmayan JSON metinleridir ve birbirinden farklıdır (yalnız boşluktan oluşan etiket geçerlidir ve birebir eşleşir); satır olmasa da doğrulanır.
- `decimals` 0 ile 4 arasında JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız "her hücre JSON metni" kuralı uygulanır; boş olabilir) ve aynen taşınır.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.

## Formül

eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^(−1.200) × 0.9938^yaş × (kadında 1.012)

| | κ | α | cinsiyet çarpanı |
| --- | --- | --- | --- |
| kadın (`female_label`) | 0.7 | −0.241 | 1.012 |
| erkek (`male_label`) | 0.9 | −0.302 | 1 (çarpma yapılmaz) |

Irk katsayısı yoktur. Birim mL/dk/1.73 m²'dir (sütuna yalnız sayı yazılır).

## Hesap yolu (sabit)

Kayan nokta kullanılmaz. Bütün işlemler Python `decimal` bağlamı C ile yapılır: prec=50, rounding=ROUND_HALF_EVEN, Emin=−999999, Emax=999999; InvalidOperation, DivisionByZero ve Overflow tuzaklı. `decimal`'in `ln`, `exp`, çarpma ve bölme işlemleri bu bağlamda doğru yuvarlanmış sonuç verir; sıra aşağıdaki gibi sabittir:

1. Sabitler tam ondalık olarak alınır: κ (`0.7` ya da `0.9`), α (`-0.241` ya da `-0.302`), `-1.200`, `0.9938`, `142`, `1.012`.
2. r = C.divide(Scr, κ).
3. A = min(r, 1), B = max(r, 1) (Decimal karşılaştırması; r = 1 ise A = B = 1).
4. P1 = C.exp(C.multiply(α, C.ln(A))). (x^y = exp(y × ln x); A = 1 ise ln 1 = 0 ve P1 = 1 tam.)
5. P2 = C.exp(C.multiply(−1.200, C.ln(B))).
6. P3 = C.exp(C.multiply(yaş, C.ln(0.9938))) (yaş tam sayı Decimal'dir).
7. E = C.multiply(C.multiply(C.multiply(142, P1), P2), P3); kadında ardından E = C.multiply(E, 1.012).
8. Yazılan değer: E, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanmış değer sıfırsa `0`, `0.00` gibi pozitif yazılır, `-0` yazılmaz.

E her zaman pozitiftir. Yazılacak değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir (pratikte oluşmaz ama kural budur). Yuvarlama yalnız 8. adımda istenen kesirdedir; ara değerler 50 basamaklı bağlam sonuçlarıdır, ayrıca yuvarlanmaz.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynen ve aynı sırada, ardından `output_column`. Satır sırası ve sayısı değişmez.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş dizidir (etiketler ve `decimals` yine doğrulanır).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Belirlenimlilik

Sabit duyarlıklı `decimal` bağlamı, sabit işlem sırası ve doğru yuvarlanmış `ln`/`exp` sayesinde aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Kayan nokta, yerel ayar ya da saat kullanılmaz.

## Kapsam dışı

Çocuk denklemleri (18 yaş altı), sistatin C'li ya da kreatinin-sistatin C'li denklemler, 2009 denklemi ve ırk katsayısı, birim dönüşümü (µmol/L → mg/dL), vücut yüzeyine göre düzeltme ya da düzeltmenin kaldırılması, KBH evrelemesi ve eşik işaretleme (zincirde `table-bucketize` ya da `table-threshold-flag` ile yapılabilir) bu becerinin işi değildir.

## Elle hesaplanmış örnekler

Ara değerler 50 basamaklı hesabın yaklaşık gösterimidir (4 kesir basamağı); yazılan sonuç 50 basamaklı E'den yuvarlanır.

Örnek 1. İstek: `creatinine_column` `"scr"`, `age_column` `"age"`, `sex_column` `"sex"`, `female_label` `"F"`, `male_label` `"M"`, `output_column` `"egfr"`, `decimals` 1. Tablo sütunları `["id","scr","age","sex"]`.

| id | Scr | yaş | cins | r = Scr/κ | P1 | P2 | P3 | E |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N-11 | 1.0 | 50 | F | 1.4286 | 1 | 0.6518 | 0.7327 | 68.6335 |
| N-12 | 1.0 | 50 | M | 1.1111 | 1 | 0.8812 | 0.7327 | 91.6915 |
| N-13 | 0.6 | 30 | F | 0.8571 | 1.0378 | 1 | 0.8298 | 123.7579 |
| N-14 | 0.9 | 60 | M | 1 (tam) | 1 | 1 | 0.6886 | 97.7750 |
| N-16 | 2.4 | 72 | F | 3.4286 | 1 | 0.2280 | 0.6390 | 20.9344 |

Örnek hesap (N-11): r = 1.0/0.7 ≈ 1.428571 > 1, A = 1, B = r; P2 = exp(−1.200 × ln 1.428571) = exp(−1.200 × 0.356675) ≈ 0.6518; P3 = exp(50 × ln 0.9938) = exp(50 × (−0.006219)) ≈ 0.7327; E = 142 × 1 × 0.6518 × 0.7327 × 1.012 ≈ 68.6335 → `68.6`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","scr","age","sex","egfr"],"rows":[
["N-11","1.0","50","F","68.6"],
["N-12","1.0","50","M","91.7"],
["N-13","0.6","30","F","123.8"],
["N-14","0.9","60","M","97.8"],
["N-16","2.4","72","F","20.9"]]}}}
```

Örnek 2 (yaş uçları, `decimals` 2 ve 0). İstek: aynı alanlar, `female_label` `"kadin"`, `male_label` `"erkek"`; tablo sütunları `["scr","age","sex"]`.

| Scr | yaş | cins | r | E | `decimals` 2 | `decimals` 0 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.7 | 18 | kadin | 1 (tam) | 128.4845 | 128.48 | 128 |
| 0.62 | 45 | erkek | 0.6889 | 120.1218 | 120.12 | 120 |
| 3 | 88 | erkek | 3.3333 | 19.3707 | 19.37 | 19 |
| 1.25 | 120 | erkek | 1.3889 | 45.3907 | 45.39 | 45 |

`decimals` 2 çıktısı:

```json
{"ok":true,"result":{"table":{"columns":["scr","age","sex","egfr"],"rows":[["0.7","18","kadin","128.48"],["0.62","45","erkek","120.12"],["3","88","erkek","19.37"],["1.25","120","erkek","45.39"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): yaş `"17"` ya da `"121"`; yaş `"45.0"`; Scr `"0"` ya da `""`; cinsiyet hücresi `"f"` iken `female_label` `"F"`; `female_label` ile `male_label` aynı; `decimals` `5`; `output_column` tabloda zaten var; bilinmeyen ek alan.
