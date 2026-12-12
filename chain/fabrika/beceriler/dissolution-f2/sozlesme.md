# dissolution-f2 0.1.0 sözleşmesi

Görev: referans (R) ve test (T) çözünme profillerinden profil (grup) başına f1 fark faktörünü ve f2 benzerlik faktörünü hesaplar ve FDA benzerlik ölçütüne göre karar yazar. Kaynak: U.S. FDA, Guidance for Industry, "Dissolution Testing of Immediate Release Solid Oral Dosage Forms" (Ağustos 1997; ABD hükümeti belgesi, kamu malı): f1 = {Σ|Rt − Tt| / ΣRt}·100, f2 = 50·log10{[1 + (1/n)·Σ(Rt − Tt)²]^(−0.5)·100}; benzerlik için f1 0–15 ve f2 50–100.

Girdi: `{"table": ortak tablo, "time_column": ad, "reference_column": ad, "test_column": ad, "group_column": ad, "decimals": 0–8 tam sayı}`; `group_column` isteğe bağlıdır (yoksa bütün tablo tek profildir), diğerleri zorunludur; başka alan yok. Adı verilen sütunlar (3 ya da 4) birbirinden farklıdır ve tabloda vardır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

- Bir satır = bir profilin bir zaman noktası: o noktada referansın ve testin ortalama çözünen yüzdesi (Rt, Tt). Beceri birim sonuçlarından ortalama almaz; ortalamalar girdidir.
- Zaman hücresi ondalık metin ve ≥ 0; yalnız eşleştirme denetimi içindir, hesaba girmez. Aynı profilde aynı zaman (sayısal değerce: `30` = `30.0`) iki kez geçerse girdi geçersizdir (yinelenen anahtar). Satır sırası sonucu değiştirmez.
- Rt ve Tt ondalık metin ve ≥ 0 (üst sınır yok; %100 üstü kabul edilir). Her profilde ΣRt > 0 olmalıdır (yoksa f1 tanımsız → geçersiz).
- FDA nokta seçimi koşulları UYGULANMAZ: en az 3–4 nokta, %85 üstünde tek nokta, ortalama yerine birim verisi, erken noktalarda %20 / diğerlerinde %10 CV koşulu beceri tarafından denetlenmez ve nokta atılmaz. Verilen bütün satırlar kullanılır; nokta seçimi zincirde önceki adımın (ör. table-filter-rows) ya da kullanıcının işidir. Profil başına n ≥ 1 yeterlidir.
- f1: kesin kesir (Fraction) olarak 100·Σ|Rt − Tt| / ΣRt.
- f2 hesap yolu: S = Σ(Rt − Tt)² ve A = 1 + S/n kesin kesirdir. Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])` ile, sırası değişmeden: `a = C.divide(Decimal(A.pay), Decimal(A.payda))` (A'nın 50 anlamlı basamağa doğru yuvarlanmış değeri; pay/payda sadeleştirilmiş olsun olmasın aynı sonucu verir); `s = C.sqrt(a)`; `q = C.divide(Decimal(100), s)`; `L = C.log10(q)`; `f2 = C.multiply(Decimal(50), L)`. Bu işlemler doğru yuvarlanmıştır, her uyumlu uygulama aynı 50 basamaklı değeri verir. Cebirsel eşdeğer başka yol (ör. 100 − 25·log10 A), `power`/`**`, `math` modülü ve kayan nokta YASAKTIR. Bütün farklar sıfırsa f2 tam olarak 100'dür.
- Karar (`result`): kesin f1 ≤ 15 VE 50 basamaklı f2 ≥ 50 ise `similar`, değilse `not_similar` (iki sınır dahil; f1 ≥ 0 ve f2 ≤ 100 her zaman sağlandığından yalnız bu iki karşılaştırma yapılır). Karar yuvarlanmamış değerlerle verilir: f2 = 49.996 ve `decimals` 2 ise `f2` `50.00` yazılır ama karar `not_similar`dır.
- Yazım: `f1` kesin değerden, `f2` 50 basamaklı değerden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `-1.235`→`-1.24`) tek adımda yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. f2 negatif olabilir. `n` ondalıksız tam sayı metnidir. Yuvarlanmış `f1` ya da `f2` 32 tam basamağı aşarsa girdi geçersizdir (INVALID_INPUT).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse), `n`, `f1`, `f2`, `result`. Satırlar: profil başına bir satır, profiller ilk görüldükleri sırayla; `group_column` yoksa tek satır. Girdi tablosundaki diğer sütunlar çıkışa geçmez ve hücreleri denetlenmez (yalnız ortak tablo gereği metindir). Sabit adların girdi tablosunda bulunması sorun değildir, ama `group_column` sabit adlardan biriyse (`n`, `f1`, `f2`, `result`) girdi geçersizdir.
- Profil anahtarı birebir dizgi eşitliğidir (harf duyarlı, kırpmasız); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı profil adlarıdır.
- Satırsız tablo: satırsız sonuç (yalnız başlık), `group_column` verilmiş olsun olmasın.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre, boşluklu hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (iki profil, `decimals` 2; P1 tam sınırda):

Girdi: `{"table":{"columns":["urun","dk","R","T"],"rows":[["P1","10","40","22"],["P1","20","60","54"],["P1","30","80","74"],["P1","45","90","90"],["P2","10","10","12"],["P2","20","30","33"],["P2","30","50","49"],["P2","45","70","66"]]},"time_column":"dk","reference_column":"R","test_column":"T","group_column":"urun","decimals":2}`

- P1: farklar 18, 6, 6, 0; n = 4; Σ|d| = 30, ΣR = 270 → f1 = 3000/270 = 11.111… → `11.11`. S = 324 + 36 + 36 + 0 = 396, A = 1 + 99 = 100, a = 100, s = 10, q = 10, L = 1, f2 = 50 → `50.00`. f1 ≤ 15 ve f2 ≥ 50 → `similar`.
- P2: farklar −2, −3, 1, 4; Σ|d| = 10, ΣR = 160 → f1 = 6.25 → `6.25`. S = 30, A = 17/2, a = 8.5; s = 2.9154759474226502354370764387727915382606991674430; q = 34.299717028501767475730311044385782803067049028741; L = 1.5352905371428536333367845001980779983803112515185; f2 = 76.764526857142681666839225009903899919015562575925 → `76.76` → `similar`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","n","f1","f2","result"],"rows":[["P1","4","11.11","50.00","similar"],["P2","4","6.25","76.76","similar"]]}}}`

Örnek 2 (grup sütunu yok, `decimals` 1, benzer değil):

Girdi: `{"table":{"columns":["dk","R","T"],"rows":[["5","15","5"],["10","35","20"],["15","55","38"],["20","75","60"],["30","85","80"]]},"time_column":"dk","reference_column":"R","test_column":"T","decimals":1}`

- farklar 10, 15, 17, 15, 5; n = 5; Σ|d| = 62, ΣR = 265 → f1 = 6200/265 = 23.396… → `23.4`. S = 100 + 225 + 289 + 225 + 25 = 864, A = 1 + 864/5 = 869/5, a = 173.8; s = 13.183322798141597503648561960477624932471540268956; q = 7.5853410806338305544583210359480005365198735724718; L = 0.87997511394367616802061987377711652252112295452314; f2 = 43.998755697183808401030993688855826126056147726157 → `44.0`. f1 > 15 → `not_similar`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["n","f1","f2","result"],"rows":[["5","23.4","44.0","not_similar"]]}}}`

Örnek 3 (özdeş profiller): R = T = 20, 45, 70, 88; `decimals` 2 → n `4`, f1 `0.00`, f2 `100.00`, `similar`.

Örnek 4 (geçersiz): aynı profilde `30` ve `30.0` zamanı; bir profilde bütün R = 0; R hücresi `""` ya da `"-1"`; `group_column` `"f2"`; `reference_column` ile `test_column` aynı ad; `decimals` `-1` → INVALID_INPUT, çıkış 2.
