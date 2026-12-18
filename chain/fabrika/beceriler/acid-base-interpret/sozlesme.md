# acid-base-interpret 0.1.0 sözleşmesi

Görev: her satırda pH, pCO2 ve HCO3 değerlerinden birincil asit-baz bozukluğu sınıfını sabit bir karar tablosuyla belirler, bu sınıf için yaygın kompanzasyon kuralının beklediği aralığı ve ölçülen değerin bu aralığa göre yerini dört yeni sütun olarak en sona ekler. Kaynak: genel asit-baz fizyolojisi ve yaygın kompanzasyon kuralları (metabolik asidozda Winter formülü: Albert, Dell ve Winters, Annals of Internal Medicine, 1967; diğer katsayılar yaygın ders bilgisidir); atıflar ve katsayılar bellekten verilmiştir, doğrulanmadı. Ders kitabı ya da cihaz/LIS belgesi metni kopyalanmamıştır; kurallar kendi sözlerimizle yazılmıştır.

Bu beceri tıbbi tanı, klinik karar, kan gazı sonucunun onayı ya da tedavi önerisi değildir; yalnız verilen üç sayıya aşağıdaki karar tablosunu ve aritmetiği uygular. Gerçek bir hastada bozukluk sınıflaması klinik bağlam gerektirir.

Girdi: `{"table": ortak tablo, "ph_column": ad, "pco2_column": ad, "hco3_column": ad, "chronicity_column": ad, "acute_label": metin, "chronic_label": metin, "class_column": ad, "expected_low_column": ad, "expected_high_column": ad, "compensation_column": ad, "decimals": 0–4 tam sayı}`; on iki alanın hepsi zorunludur, başka alan yok. Kip alanı yoktur: solunumsal bozukluklarda akut/kronik seçimi satır başına bir tablo sütunundan okunur (standart §3).

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`pH` ile `ph` farklıdır), kırpma ve Unicode normalleştirme yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tabloda birebir varsa bulunur.
- `ph_column`, `pco2_column`, `hco3_column`, `chronicity_column` tabloda vardır ve dördü birbirinden farklıdır. `class_column`, `expected_low_column`, `expected_high_column`, `compensation_column` tabloda yoktur ve dördü birbirinden farklıdır.
- Bir satır = bir kan gazı. Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir).
- pH (birimsiz), pCO2 (mmHg) ve HCO3 (mmol/L) hücreleri her satırda ondalık metin ve > 0'dır. Desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir). `0`, `-0`, negatif, boş hücre, yalnız boşluk, baştaki/sondaki boşluk, `+`, `.5`, `5.`, üs gösterimi ve virgül geçersizdir. Fizyolojik üst sınır denetlenmez; olağandışı değerler de aynı kurallarla sınıflanır. Birim dönüşümü yoktur (pCO2 kPa verilirse sonuç anlamsızdır, beceri bunu ayırt etmez).
- Kroniklik hücresi yalnız sınıfı `respiratory_acidosis` ya da `respiratory_alkalosis` olan satırlarda okunur ve orada `acute_label` ya da `chronic_label` ile birebir eşit olmalıdır (harf duyarlı, kırpma yok; boş hücre dahil başka değer geçersizdir). Diğer sınıflardaki satırlarda kroniklik hücresi denetlenmez (boş ya da herhangi bir metin olabilir) ve aynen taşınır.
- `acute_label` ve `chronic_label` boş olmayan JSON metinleridir ve birbirinden farklıdır (yalnız boşluktan oluşan etiket geçerlidir ve birebir eşleşir); satır olmasa da doğrulanır.
- `decimals` 0 ile 4 arasında JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız "her hücre JSON metni" kuralı uygulanır; boş olabilir) ve aynen taşınır.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.

## Normal aralıklar (sabit, iki uç dahil)

| | alt | üst | düşük | normal | yüksek |
| --- | --- | --- | --- | --- | --- |
| pH | 7.35 | 7.45 | pH < 7.35 | 7.35 ≤ pH ≤ 7.45 | pH > 7.45 |
| pCO2 (mmHg) | 35 | 45 | pCO2 < 35 | 35 ≤ pCO2 ≤ 45 | pCO2 > 45 |
| HCO3 (mmol/L) | 22 | 26 | HCO3 < 22 | 22 ≤ HCO3 ≤ 26 | HCO3 > 26 |

Aralıklar istekle değiştirilemez. Karşılaştırmalar kesin sayısal değerle yapılır (`7.350` = `7.35`).

## Sınıf karar tablosu

Satırlar yukarıdan aşağı denenir; ilk sağlanan satırın etiketi yazılır.

| pH | koşul | `class_column` |
| --- | --- | --- |
| düşük | pCO2 yüksek ve HCO3 düşük | `mixed_or_undetermined` |
| düşük | pCO2 yüksek | `respiratory_acidosis` |
| düşük | HCO3 düşük | `metabolic_acidosis` |
| düşük | (pCO2 yüksek değil, HCO3 düşük değil) | `mixed_or_undetermined` |
| yüksek | pCO2 düşük ve HCO3 yüksek | `mixed_or_undetermined` |
| yüksek | pCO2 düşük | `respiratory_alkalosis` |
| yüksek | HCO3 yüksek | `metabolic_alkalosis` |
| yüksek | (pCO2 düşük değil, HCO3 yüksek değil) | `mixed_or_undetermined` |
| normal | pCO2 ve HCO3 ikisi de normal | `normal` |
| normal | pCO2 ya da HCO3 normal dışında | `mixed_or_undetermined` |

Kararlar ve gerekçeleri:
- Birincil bozukluk pH'ın yönüne uyan parametreden seçilir. Asidemide hem pCO2 yüksek hem HCO3 düşükse iki asidoz birliktedir; alkalemide hem pCO2 düşük hem HCO3 yüksekse iki alkaloz birliktedir; tek birincil sınıf seçilemediği için `mixed_or_undetermined` yazılır.
- pH normal dışındayken ona yön verecek parametre yoksa (ör. pH düşük, pCO2 ve HCO3 normal ya da ters yönde) bu üç değerden birincil bozukluk çıkarılamaz: `mixed_or_undetermined`.
- pH normal ama pCO2 ya da HCO3 normal dışındaysa: tam kompanze bir birincil bozukluk ile karışık bozukluk bu üç değerle ayırt edilemez; beceri tahmin yapmaz ve `mixed_or_undetermined` yazar.

## Beklenen kompanzasyon

Hesap kesin kesirle (Fraction) yapılır; kayan nokta kullanılmaz. Merkez m ve aralık [m − 2, m + 2] (iki uç dahil) aşağıdaki gibidir; "ölçülen" aralıkla karşılaştırılan değerdir.

| sınıf | merkez m | birim | ölçülen |
| --- | --- | --- | --- |
| `metabolic_acidosis` | 3/2 × HCO3 + 8 (Winter) | pCO2, mmHg | pCO2 |
| `metabolic_alkalosis` | 40 + 7/10 × (HCO3 − 24) | pCO2, mmHg | pCO2 |
| `respiratory_acidosis` | 24 + k × (pCO2 − 40) / 10; akutta k = 1, kronikte k = 7/2 | HCO3, mmol/L | HCO3 |
| `respiratory_alkalosis` | 24 − k × (40 − pCO2) / 10; akutta k = 2, kronikte k = 5 | HCO3, mmol/L | HCO3 |

- Tolerans her sınıfta ±2'dir (pCO2 için mmHg, HCO3 için mmol/L). Winter formülünün ±2'si yaygın biçimdir; metabolik alkaloz için yaygın biçimlerden 40 + 0.7 × (HCO3 − 24) ± 2 seçilmiştir; solunumsal kurallarda yaygın tek bir tolerans olmadığından tutarlılık için aynı ±2 seçilmiştir.
- Akut/kronik ayrımı yalnız solunumsal sınıflarda kullanılır ve satırın kroniklik hücresinden okunur (`acute_label` → akut k, `chronic_label` → kronik k). Beceri kronikliği tahmin etmez; ara (akut üstüne kronik) durum modellenmez.
- `compensation_column`: ölçülen değer m − 2 ≤ ölçülen ≤ m + 2 ise `expected`; ölçülen < m − 2 ise `below_expected`; ölçülen > m + 2 ise `above_expected`. Karşılaştırma yazılan (yuvarlanmış) sınırlarla değil kesin sınırlarla yapılır. Etiket yalnız ölçülen değerin aralığa göre yerini söyler; ek bozukluğun adını koymaz (metabolik sınıflarda `below_expected` ek solunumsal alkalozu, `above_expected` ek solunumsal asidozu; solunumsal sınıflarda `below_expected` ek metabolik asidozu, `above_expected` ek metabolik alkalozu düşündürür; bu yorum kullanıcıya aittir).
- `normal` ve `mixed_or_undetermined` sınıflarında `expected_low_column`, `expected_high_column` ve `compensation_column` boş metindir (`""`).
- Beklenen alt ve üst değerleri her zaman pozitif çıkar (kurallar ve sınıf koşulları gereği); `-0` yazılmaz.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynen ve aynı sırada, ardından `class_column`, `expected_low_column`, `expected_high_column`, `compensation_column`. Satır sırası ve sayısı değişmez.
- Sınıf etiketleri sabit ASCII: `normal`, `metabolic_acidosis`, `metabolic_alkalosis`, `respiratory_acidosis`, `respiratory_alkalosis`, `mixed_or_undetermined`. Kompanzasyon etiketleri sabit ASCII: `expected`, `below_expected`, `above_expected` ya da `""`.
- Beklenen alt/üst: kesin m − 2 ve m + 2, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `17.625`→`17.63`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yazılacak değer 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.
- Satırsız tablo: dört yeni sütun adı eklenir, `rows` boş dizidir (etiketler ve `decimals` yine doğrulanır).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Belirlenimlilik

Hesap yalnız kesin kesir aritmetiği ve karşılaştırmasıdır; kayan nokta, yerel ayar ya da saat kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Kapsam dışı

Anyon açığı, albümin düzeltmesi, delta oranı/delta açığı, oksijenasyon (pO2, SaO2, A-a farkı), baz fazlası, Henderson-Hasselbalch tutarlılık denetimi, venöz/arteriyel ayrımı, kronikliğin tahmini, üçlü bozukluklar ve klinik yorum bu becerinin işi değildir.

## Elle hesaplanmış örnekler

Örnek 1. İstek: `ph_column` `"ph"`, `pco2_column` `"pco2"`, `hco3_column` `"hco3"`, `chronicity_column` `"onset"`, `acute_label` `"akut"`, `chronic_label` `"kronik"`, `class_column` `"class"`, `expected_low_column` `"exp_low"`, `expected_high_column` `"exp_high"`, `compensation_column` `"comp"`, `decimals` 1. Tablo sütunları `["id","ph","pco2","hco3","onset"]`.

| id | pH | pCO2 | HCO3 | onset | sınıf | hesap | aralık | yer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N-11 | 7.40 | 40 | 24 | | normal | — | — | — |
| N-12 | 7.28 | 30 | 14 | | metabolic_acidosis | 3/2 × 14 + 8 = 29 | 27–31 | pCO2 30: expected |
| N-13 | 7.30 | 40 | 19 | | metabolic_acidosis | 3/2 × 19 + 8 = 36.5 | 34.5–38.5 | pCO2 40: above_expected |
| N-14 | 7.50 | 46 | 36 | | metabolic_alkalosis | 40 + 7/10 × 12 = 48.4 | 46.4–50.4 | pCO2 46: below_expected |
| N-16 | 7.25 | 60 | 26 | akut | respiratory_acidosis | 24 + 1 × 20/10 = 26 | 24–28 | HCO3 26: expected |
| N-17 | 7.34 | 60 | 31 | kronik | respiratory_acidosis | 24 + 7/2 × 20/10 = 31 | 29–33 | HCO3 31: expected |
| N-18 | 7.48 | 30 | 22 | akut | respiratory_alkalosis | 24 − 2 × 10/10 = 22 | 20–24 | HCO3 22: expected |
| N-19 | 7.47 | 25 | 15 | kronik | respiratory_alkalosis | 24 − 5 × 15/10 = 16.5 | 14.5–18.5 | HCO3 15: expected |
| N-20 | 7.40 | 60 | 36 | | mixed_or_undetermined (pH normal, pCO2 ve HCO3 değil) | — | — | — |
| N-21 | 7.20 | 55 | 20 | | mixed_or_undetermined (pCO2 yüksek ve HCO3 düşük) | — | — | — |
| N-22 | 7.35 | 45 | 22 | | normal (bütün uçlar dahil) | — | — | — |

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","ph","pco2","hco3","onset","class","exp_low","exp_high","comp"],"rows":[
["N-11","7.40","40","24","","normal","","",""],
["N-12","7.28","30","14","","metabolic_acidosis","27.0","31.0","expected"],
["N-13","7.30","40","19","","metabolic_acidosis","34.5","38.5","above_expected"],
["N-14","7.50","46","36","","metabolic_alkalosis","46.4","50.4","below_expected"],
["N-16","7.25","60","26","akut","respiratory_acidosis","24.0","28.0","expected"],
["N-17","7.34","60","31","kronik","respiratory_acidosis","29.0","33.0","expected"],
["N-18","7.48","30","22","akut","respiratory_alkalosis","20.0","24.0","expected"],
["N-19","7.47","25","15","kronik","respiratory_alkalosis","14.5","18.5","expected"],
["N-20","7.40","60","36","","mixed_or_undetermined","","",""],
["N-21","7.20","55","20","","mixed_or_undetermined","","",""],
["N-22","7.35","45","22","","normal","","",""]]}}}
```

Örnek 2 (yuvarlama ve kesin sınırla karşılaştırma, `decimals` 2). Aynı alan adları; tablo sütunları `["ph","pco2","hco3","onset"]`.

| pH | pCO2 | HCO3 | onset | sınıf | hesap | kesin aralık | yazılan | yer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 7.52 | 31.25 | 21.63 | kronik | respiratory_alkalosis | 24 − 5 × 8.75/10 = 19.625 | 17.625–21.625 | 17.63–21.63 | 21.63 > 21.625: above_expected |
| 7.52 | 31.25 | 19.625 | kronik | respiratory_alkalosis | aynı | 17.625–21.625 | 17.63–21.63 | expected |
| 7.31 | 52 | 25.3 | akut | respiratory_acidosis | 24 + 1 × 12/10 = 25.2 | 23.2–27.2 | 23.20–27.20 | expected |
| 7.22 | 48 | 16.4 | | mixed_or_undetermined | — | — | — | — |
| 7.36 | 50 | 28 | - | mixed_or_undetermined (onset `-` denetlenmez) | — | — | — | — |

İlk satırda yazılan üst sınır (`21.63`) ölçülen değere eşit görünür, ama karşılaştırma kesin 21.625 ile yapıldığından `above_expected` yazılır.

```json
{"ok":true,"result":{"table":{"columns":["ph","pco2","hco3","onset","class","exp_low","exp_high","comp"],"rows":[
["7.52","31.25","21.63","kronik","respiratory_alkalosis","17.63","21.63","above_expected"],
["7.52","31.25","19.625","kronik","respiratory_alkalosis","17.63","21.63","expected"],
["7.31","52","25.3","akut","respiratory_acidosis","23.20","27.20","expected"],
["7.22","48","16.4","","mixed_or_undetermined","","",""],
["7.36","50","28","-","mixed_or_undetermined","","",""]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): solunumsal sınıflı bir satırda onset hücresi `""` ya da `"Akut"` (etiket `"akut"`); bir satırda pH `"0"` ya da `""`; HCO3 `"24,0"`; `acute_label` ile `chronic_label` aynı; `class_column` tabloda zaten var; `expected_low_column` ile `expected_high_column` aynı ad; `decimals` `5`; bilinmeyen ek alan (ör. `"mode"`).
