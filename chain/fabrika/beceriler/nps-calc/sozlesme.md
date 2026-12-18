# nps-calc 0.1.0 sözleşmesi

Görev: satırları tek tek yanıtlar olan ortak tabloda, 0–10 puanlarından grup başına yanıt sayısını, destekçi, pasif ve kötüleyen yüzdelerini ve Net Promoter Score (NPS) değerini hesaplar. Kaynak: NPS'nin yaygın yayımlanmış tanımı (Reichheld, "The One Number You Need to Grow", Harvard Business Review, 2003; atıf bellekten, doğrulanmadı): destekçi 9–10, pasif 7–8, kötüleyen 0–6, NPS = destekçi yüzdesi − kötüleyen yüzdesi. Sınıf sınırları sayısal olgu olarak verilmiştir; metin ve kod kopyalanmamıştır. "Net Promoter" adı hak sahiplerinin ticari markasıdır (atıf bellekten, doğrulanmadı); beceri yalnız hesap tanımını uygular.

Girdi: `{"table": ortak tablo, "score_column": ad, "group_column": ad, "decimals": 0–8 tam sayı, "count_column": ad, "promoter_column": ad, "passive_column": ad, "detractor_column": ad, "nps_column": ad}`; `group_column` isteğe bağlıdır (yoksa bütün tablo tek gruptur), diğer alanlar zorunludur; başka alan yok.

- Zincir yeri: 079-07'de `csv-table-read` → bu beceri → `table-xlsx-write`. Bir satır = bir yanıt.
- Puan hücresi tam olarak `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10` dizgilerinden biridir; başka her değer geçersizdir (`07`, `7.0`, `-0`, `11`, `""`, `" 7"`, `yedi`).
- Sınıflar: destekçi 9–10, pasif 7–8, kötüleyen 0–6. Her yanıt tam bir sınıfa düşer.
- Grup başına: c = yanıt sayısı; P, A, D destekçi, pasif ve kötüleyen sayıları. Yüzdeler 100·P/c, 100·A/c, 100·D/c; NPS = 100·(P − D)/c. Hepsi kesin kesirdir ve `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa; negatifte de: `-37.5`→`-38`) yuvarlanır.
- NPS yuvarlanmış yüzdelerin farkından değil, kesin değerden hesaplanır; bu yüzden yazılan NPS, yazılan iki yüzdenin farkından ayrılabilir (örnek 2 ve 3). Üç yüzdenin yazılı toplamı da 100'den sapabilir; düzeltme yapılmaz.
- NPS −100 ile 100 arasındadır. Değerler her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz (kesin NPS −0.4 ve `decimals` 0 ise `0`). `count_column` değeri ondalıksız tam sayı metnidir.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Grup değeri: birebir dizgi eşitliği, harf duyarlı (`Sube-A` ≠ `sube-a`), kırpma yok; yalnız boşluktan oluşan değer ayrı bir gruptur; boş hücre (`""`) geçersizdir.
- Çıkış yeni tablodur. Sütunlar sırasıyla: `group_column` (verilmişse), `count_column`, `promoter_column`, `passive_column`, `detractor_column`, `nps_column`. Bu çıkış adları boş değil ve birbirinden farklıdır; `group_column` bunlardan biriyle aynıysa girdi geçersizdir. Çıkış adlarının girdi tablosunda bulunması sorun değildir.
- Satır sırası: gruplar girdide ilk görüldükleri sırayla (sıralama yapılmaz; sıralı çıktı gerekiyorsa zincirde `table-sort-rows` kullanılır). Grup yoksa tek satır.
- Satırsız tablo: satırsız sonuç, hata değildir; `group_column` verilmişse altı, verilmemişse beş sütunlu.
- Adlar: sütun adları birebir dizgi eşitliğiyle eşleşir; harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz. `score_column` ve `group_column` tabloda vardır ve birbirinden farklıdır. Adı geçmeyen sütunlar (ör. katılımcı kodu) denetlenmez.
- Sonuç 32 tam basamak sınırını aşarsa girdi geçersizdir (yüzdeler ≤ 100 olduğundan pratikte yalnız sınır kuralı olarak durur).
- Belirlenimlilik: kayan nokta yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; güven aralığı, ağırlıklı yanıt ve anlamlılık kapsam dışıdır. Sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; çıkışta `-0` yazılmaz).
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (grupsuz, `decimals` 1). Puanlar 10, 9, 8, 7, 6, 3, 10, 9, 9, 2: c = 10; destekçi 10, 9, 10, 9, 9 → P = 5; pasif 8, 7 → A = 2; kötüleyen 6, 3, 2 → D = 3. Yüzdeler 50, 20, 30; NPS = 100·(5 − 3)/10 = 20.

```json
{"table":{"columns":["kod","puan"],"rows":[["KT-1","10"],["KT-2","9"],["KT-3","8"],["KT-4","7"],["KT-6","6"],["KT-7","3"],["KT-8","10"],["KT-9","9"],["KT-11","9"],["KT-12","2"]]},"score_column":"puan","decimals":1,"count_column":"yanit","promoter_column":"destekci_yuzde","passive_column":"pasif_yuzde","detractor_column":"kotuleyen_yuzde","nps_column":"nps"}
```
```json
{"ok":true,"result":{"table":{"columns":["yanit","destekci_yuzde","pasif_yuzde","kotuleyen_yuzde","nps"],"rows":[["10","50.0","20.0","30.0","20.0"]]}}}
```

Örnek 2 (gruplu, ilk görülme sırası, `decimals` 0). Sube-B ilk satırda görülür. Sube-B puanları 9, 7, 8, 7, 3, 6: c = 6, P = 1, A = 3, D = 2; 100/6 = 16.67 → `17`, 300/6 = `50`, 200/6 = 33.33 → `33`, NPS = −100/6 = −16.67 → `-17` (yazılı yüzdelerin farkı 17 − 33 = −16 olurdu). Sube-A puanları 10, 10, 9, 6: c = 4, P = 3, A = 0, D = 1; `75`, `0`, `25`, NPS `50`.

```json
{"table":{"columns":["kod","sube","puan"],"rows":[["KT-11","Sube-B","9"],["KT-12","Sube-A","10"],["KT-13","Sube-B","7"],["KT-14","Sube-B","8"],["KT-16","Sube-A","10"],["KT-17","Sube-B","7"],["KT-18","Sube-A","9"],["KT-19","Sube-B","3"],["KT-21","Sube-A","6"],["KT-22","Sube-B","6"]]},"score_column":"puan","group_column":"sube","decimals":0,"count_column":"yanit","promoter_column":"destekci_yuzde","passive_column":"pasif_yuzde","detractor_column":"kotuleyen_yuzde","nps_column":"nps"}
```
```json
{"ok":true,"result":{"table":{"columns":["sube","yanit","destekci_yuzde","pasif_yuzde","kotuleyen_yuzde","nps"],"rows":[["Sube-B","6","17","50","33","-17"],["Sube-A","4","75","0","25","50"]]}}}
```

Örnek 3 (negatif tam yarı, `decimals` 0). Puanlar 9, 7, 8, 7, 6, 4, 3, 2: c = 8, P = 1, A = 3, D = 4; 12.5 → `13`, 37.5 → `38`, `50`, NPS = −300/8 = −37.5 → `-38` (sıfırdan uzağa; yazılı fark 13 − 50 = −37 olurdu).

```json
{"table":{"columns":["kod","puan"],"rows":[["KT-31","9"],["KT-32","7"],["KT-33","8"],["KT-34","7"],["KT-36","6"],["KT-37","4"],["KT-38","3"],["KT-39","2"]]},"score_column":"puan","decimals":0,"count_column":"yanit","promoter_column":"destekci_yuzde","passive_column":"pasif_yuzde","detractor_column":"kotuleyen_yuzde","nps_column":"nps"}
```
```json
{"ok":true,"result":{"table":{"columns":["yanit","destekci_yuzde","pasif_yuzde","kotuleyen_yuzde","nps"],"rows":[["8","13","38","50","-38"]]}}}
```

Örnek 4 (satırsız, gruplu). `{"columns":["sube","puan"],"rows":[]}` ve örnek 2'nin diğer alanları → `{"ok":true,"result":{"table":{"columns":["sube","yanit","destekci_yuzde","pasif_yuzde","kotuleyen_yuzde","nps"],"rows":[]}}}`.

Geçersiz örnekler: puan `"11"`, `"7.0"` ya da `""`; grup hücresi `""`; `decimals` 9; `nps_column` ile `count_column` aynı ad; `group_column` adı `yanit` (çıkış adıyla çakışır); `score_column` tabloda yok; fazladan bir alan.
