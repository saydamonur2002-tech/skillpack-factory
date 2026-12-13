# exponential-smoothing 0.1.0 sözleşmesi

Görev: tablo sırasıyla dizilmiş bir sayı sütununa (isteğe bağlı olarak grup başına ayrı ayrı) basit üstel düzeltme uygular ve düzeltilmiş değeri, istenirse bir adım ileri tahmini de, yeni sütun olarak en sona ekler. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods, §6.4.3.1 "Single Exponential Smoothing" (ABD hükümeti, NIST; kamu malı): S = α·y + (1 − α)·S_önceki, 0 < α ≤ 1, ilk değer olarak ilk gözlemin alınması. Kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır.

Dizin eşlemesi: NIST belgesi S_t = α·y_{t−1} + (1 − α)·S_{t−1}, S_2 = y_1 yazar (S_t, t dönemi için tahmindir). Bu sözleşme aynı dönemin dizinini kullanır: S_t = α·x_t + (1 − α)·S_{t−1}, S_1 = x_1. Yani bu sözleşmenin S_t'si NIST'in S_{t+1}'idir ve tahmin sütunundaki F_t = S_{t−1} NIST'in S_t'sidir. Sayısal sonuç aynıdır.

Kapsam: yalnız basit (tek parametreli) üstel düzeltme. Eğilim (Holt), mevsimsellik (Holt-Winters), α'nın veriden kestirilmesi (en küçük kareler vb.), eksik değer doldurma, zaman damgasına göre sıralama ya da aralık denetimi kapsam dışıdır. Uygulama 018-09'da rüzgâr hızı serisine uygulanır; beceri alana özgü değildir (genel zaman serisi).

Girdi: `{"table": ortak tablo, "value_column": ad, "alpha": ondalık metin, "output_column": ad, "forecast_column": ad, "group_column": ad, "initial": ondalık metin, "decimals": 0–8 tam sayı}`; `forecast_column`, `group_column` ve `initial` isteğe bağlıdır, diğer dört alan zorunludur; başka alan yok.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `output_column`, ardından (verilmişse) `forecast_column` eklenmiş olarak. Başarı yanıtı `{"ok":true,"result":{"table": ...}}`.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir (JSON sayı, `null`, dizi geçersizdir).
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`Hiz` ≠ `hiz`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır.
- `value_column` ve (verilmişse) `group_column` tabloda olmalıdır ve birbirinden farklıdır.
- `output_column` ve (verilmişse) `forecast_column` tabloda olmamalıdır ve birbirinden farklıdır (harf duyarlı: `S` varken `s` sorun değildir).
- `value_column` hücreleri ondalık metindir; eksi ve sıfır serbesttir. Boş hücre (`""`) ya da boşluklu hücre geçersizdir: eksik değer atlanmaz ve doldurulmaz (gerekirse zincirde önce satırlar süzülür).
- `group_column` hücreleri denetlenmez: her metin (boş `""` ve yalnız boşluklu metin dahil) bir grup anahtarıdır; eşitlik birebir dizgi eşitliğidir (harf duyarlı, kırpma yok: `T1`, `t1`, `T1 ` üç ayrı grup; `""` kendi başına bir grup).
- `alpha`: ondalık metin, 0 < α ≤ 1 (`"1"` ve `"1.0"` geçerli; `"0"`, `"-0"`, eksi, `"1.00000001"` geçersiz). Sütundan verilemez; bütün tabloda ve bütün gruplarda aynıdır.
- `initial`: ondalık metin, işaret serbest. Verilirse her serinin (gruplu ise her grubun) ilk düzeltilmiş değeri S_1'in kendisidir (bütün gruplarda aynı değer).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`: nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır. `+5`, `5.`, `.5`, `1e3`, virgüllü yazım, baştaki/sondaki boşluk geçersizdir. `alpha` ve `initial` JSON sayı olarak verilirse (`0.3`) geçersizdir; metin olmalıdır (`"0.3"`).
- `alpha`, `initial` ve `decimals` satır olmasa da doğrulanır. `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz).
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo gereği metin olmaları gerekir) ve değiştirilmeden aktarılır.
- Satır sırası tablo sırasıdır ve korunur; beceri sıralamaz, zaman damgası okumaz. Anahtar sütunu yoktur: aynı grupta yinelenen ya da aynı değerli satırlar ayrı ardışık gözlemler olarak işlenir.
- Satırsız tablo: yalnız yeni sütun adları (`output_column`, verilmişse `forecast_column`) eklenir, satır yoktur.

## Hesap

Seri: `group_column` verilmemişse bütün tablo tek seridir; verilmişse her grup ayrı bir seridir ve serinin elemanları o grubun satırlarıdır, tablo sırasıyla. Gruplar araya karışabilir (`A, B, A, B`); her grup yalnız kendi önceki satırına bakar. Bir serinin t'nci satırının değeri x_t (t = 1, 2, …).

- S_1 = `initial` (verilmişse), yoksa S_1 = x_1. `initial` verilmişse x_1, S_1'i etkilemez (NIST'in "S_2 = y_1" başlatmasının yerine verilen başlangıçtır).
- t ≥ 2 için S_t = α·x_t + (1 − α)·S_{t−1}.
- Tahmin (yalnız `forecast_column` verilmişse yazılır): F_t = S_{t−1} (t ≥ 2), yani satırdaki tahmin, aynı serinin önceki satırına kadarki bilgiyle o satır için yapılan bir adım ileri tahmindir (F_{t+1} = S_t). Her serinin ilk satırında tahmin hücresi boş metin `""` olur (bu tek boş hücre durumudur). Serinin son S değeri bir sonraki (tabloda olmayan) dönemin tahminidir; beceri satır eklemez.
- Kesinlik: bütün hesap kesindir (Fraction ya da hiç yuvarlama yapmayan Decimal); ara değerler yuvarlanmaz. F_t, kesin S_{t−1}'den yuvarlanır (yuvarlanmış S'den değil). Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.
- Uygulama notu (bağlayıcı değil, sonucu değiştirmez): α'nın kesir basamağı her adımda S'nin basamak sayısını artırır; Fraction'ın her adımda sadeleştirmesi uzun serilerde yavaştır. Ölçekli tam sayı ya da `Inexact` tuzaklı, yeterince geniş bağlamlı Decimal önerilir; 10 s çağrı sınırı geçerlidir.

Yazım:

- S_t ve F_t ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `4.625` → `4.63`, `-2.5` → `-3` `decimals` 0 ile) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`).
- 0 < α ≤ 1 olduğundan S_t, serideki x değerlerinin (ve `initial`'ın) en küçüğü ile en büyüğü arasındadır; yuvarlanmış değerin tam kısmı yalnız sınırda (ör. `99999999999999999999999999999999.9`, `decimals` 0) 32 basamağı aşabilir; aşarsa bütün girdi geçersizdir.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (tek seri, tahmin sütunlu; `decimals` 2):

Girdi: `{"table":{"columns":["saat","hiz","not"],"rows":[["00","4",""],["01","6","x"],["02","5",""],["03","7",""],["04","3",""]]},"value_column":"hiz","alpha":"0.25","output_column":"S","forecast_column":"F","decimals":2}`

- S_1 = 4 → `4.00`; F_1 = `""`.
- S_2 = 0.25·6 + 0.75·4 = 1.5 + 3 = 4.5 → `4.50`; F_2 = S_1 = 4 → `4.00`.
- S_3 = 0.25·5 + 0.75·4.5 = 1.25 + 3.375 = 4.625 → `half_up` → `4.63` (`half_even` olsaydı `4.62`); F_3 = S_2 → `4.50`.
- S_4 = 0.25·7 + 0.75·4.625 = 1.75 + 3.46875 = 5.21875 → `5.22` (kesin 4.625 kullanılır, yuvarlanmış 4.63 değil); F_4 = S_3 = 4.625 → `4.63`.
- S_5 = 0.25·3 + 0.75·5.21875 = 0.75 + 3.9140625 = 4.6640625 → `4.66`; F_5 = S_4 → `5.22`.
- `not` sütunu denetlenmez ve aynen aktarılır.

Çıktı: `{"ok":true,"result":{"table":{"columns":["saat","hiz","not","S","F"],"rows":[["00","4","","4.00",""],["01","6","x","4.50","4.00"],["02","5","","4.63","4.50"],["03","7","","5.22","4.63"],["04","3","","4.66","5.22"]]}}}`

Örnek 2 (iç içe geçmiş iki grup, verilen başlangıç, eksi değer; `decimals` 0):

Girdi: `{"table":{"columns":["turbin","v","saat"],"rows":[["T1","8","00"],["T2","5",""],["T1","10","01"],["T2","-1","01"],["T1","9","02"],["T2","-7.5","02"]]},"value_column":"v","group_column":"turbin","alpha":"0.5","initial":"6","output_column":"S","forecast_column":"F","decimals":0}`

- T1 (satır 1, 3, 5): S_1 = 6 (`initial`; x_1 = 8 kullanılmaz) → `6`, F `""`; S_2 = 0.5·10 + 0.5·6 = 8 → `8`, F = 6 → `6`; S_3 = 0.5·9 + 0.5·8 = 8.5 → `9`, F = 8 → `8`.
- T2 (satır 2, 4, 6): S_1 = 6 → `6`, F `""`; S_2 = 0.5·(−1) + 0.5·6 = 2.5 → `3`, F = 6 → `6`; S_3 = 0.5·(−7.5) + 0.5·2.5 = −3.75 + 1.25 = −2.5 → `-3` (sıfırdan uzağa), F = S_2 = 2.5 → `3`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["turbin","v","saat","S","F"],"rows":[["T1","8","00","6",""],["T2","5","","6",""],["T1","10","01","8","6"],["T2","-1","01","3","6"],["T1","9","02","9","8"],["T2","-7.5","02","-3","3"]]}}}`

Örnek 3 (α = 1, tahmin yok, satır sırası korunur; `decimals` 1): değerler `3.25`, `-0.04` → S = x → `3.3`, `0.0` (negatif sıfır yazılmaz). Çıktıya yalnız `output_column` eklenir.

Örnek 4 (satırsız tablo): `{"table":{"columns":["v"],"rows":[]},"value_column":"v","alpha":"0.3","output_column":"S","forecast_column":"F","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["v","S","F"],"rows":[]}}}`.

Örnek 5 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): `alpha` `"0"`, `"1.5"`, `"-0.2"` ya da JSON sayı `0.3`; satırsız tabloda `alpha` `"0"`; `initial` `"abc"`; değer hücresi `""` ya da `" 5"`; `group_column` ile `value_column` aynı ad; tabloda olmayan `group_column`; `output_column` ile `forecast_column` aynı ad; tabloda zaten olan `output_column`; `decimals` `-1`; fazladan `"beta"` alanı.
