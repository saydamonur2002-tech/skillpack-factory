# pv-yield-estimate 0.1.0 sözleşmesi

Görev: her satırda kurulu güç, dönem ışınım toplamı ve performans oranından dönem enerji üretimini E = kWp · H · PR (kWh) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: referans verim ve performans oranı tanımları, Yr = H / G_STC, Yf = E / P0, PR = Yf / Yr (G_STC = 1 kW/m²); kamuya açık anlatımı NREL/CP-520-37358, Marion ve diğ., "Performance Parameters for Grid-Connected PV Systems" (2005). Bu tanımdan E = P0 · (H / 1 kW/m²) · PR çıkar; beceri yalnız bu formülü uygular.

Girdi: `{"table": ortak tablo, "power_column": ad, "irradiation_column": ad, "pr_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; beşi de zorunludur; üç girdi sütunu adı birbirinden farklıdır.

- Bu bir basitleştirmedir: STC ışınımı 1 kW/m² kabul edilir; sıcaklık, gölge, kirlenme, kablo ve inverter kayıpları ayrı ayrı modellenmez, hepsi kullanıcının verdiği PR içinde sayılır. Beceri ışınım hesaplamaz ve ışınım veritabanı taşımaz: H kullanıcıdan gelir ve dönem için (gün, ay ya da yıl; hangisiyse) eğik modül düzlemindeki toplam ışınımdır.
- Birimler: `power_column` kWp (STC'de DC kurulu güç), `irradiation_column` kWh/m² (dönem toplamı), `pr_column` birimsiz oran (yüzde değil: %80 için `0.8`). Sonuç kWh'tir. Birim dönüşümü yoktur.
- Değer koşulları (her satırda): kWp ondalık metin ve > 0; H ondalık metin ve ≥ 0 (ışınımsız dönem 0 üretim verir); PR ondalık metin ve 0 < PR ≤ 1 (`1` ve `1.0` geçerli, `1.00000001` geçersiz).
- E = kWp · H · PR kesin hesaplanır (Fraction ya da yeterli duyarlıklı Decimal; ara yuvarlama yok, kayan nokta yok), sonra `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125`→`0.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sonuç negatif olamaz.
- Yuvarlanmış sonuç desenin tam basamak sınırını (32) aşarsa (yuvarlamadan doğan elde dahil) bütün girdi INVALID_INPUT olur.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Satırlar birbirinden bağımsızdır; anahtar ya da gruplama yoktur, aynı değerli satırlar ayrı ayrı hesaplanır. Toplama yapılmaz: yıllık toplam zincirde sonraki `table-group-sum` adımıdır (uygulama 017-01).
- Çıktı `{"ok":true,"result":{"table":{"columns":[...], "rows":[...]}}}`: girdi tablosunun bütün sütunları aynı sırada ve aynı içerikle, en sonda `output_column`; satır sırası değişmez.
- Satırsız tablo: yalnız sütun adı eklenir (`rows` boş dizi).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`kWp` ile `kwp` farklı), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. `output_column` tabloda yoksa eklenir; varsa (birebir eşitlik) girdi geçersizdir.
- Ortak tablo: `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz dizgiler (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON dizgisidir.
- Yalnız adı geçen üç sütunun hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir dizgi) denetlenmez ve aynen kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre `""`, baştaki ya da sondaki boşluk, `+` işareti, `.5` ya da `5.` biçimi, üs gösterimi ve virgül ayraç desene uymaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Belirlenimli: aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2):

```json
{"table":{"columns":["ay","kwp","h","pr"],"rows":[["ocak","5","1500","0.8"],["şubat","3.6","142.35","0.785"],["mart","1","0.5","0.25"]]},"power_column":"kwp","irradiation_column":"h","pr_column":"pr","output_column":"e_kwh","decimals":2}
```

- ocak: 5 · 1500 · 0.8 = 6000 → `6000.00`
- şubat: 3.6 · 142.35 = 512.46; 512.46 · 0.785 = 402.2811 → `402.28`
- mart: 1 · 0.5 · 0.25 = 0.125 → tam yarı, `half_up` → `0.13` (`half_even` olsaydı `0.12`)

```json
{"ok":true,"result":{"table":{"columns":["ay","kwp","h","pr","e_kwh"],"rows":[["ocak","5","1500","0.8","6000.00"],["şubat","3.6","142.35","0.785","402.28"],["mart","1","0.5","0.25","0.13"]]}}}
```

Örnek 2 (`decimals` 3; H = 0 satırı):

```json
{"table":{"columns":["dizi","p","h","pr"],"rows":[["A","2.5","100.1","0.75"],["B","10","0","0.9"]]},"power_column":"p","irradiation_column":"h","pr_column":"pr","output_column":"uretim","decimals":3}
```

- A: 2.5 · 100.1 = 250.25; 250.25 · 0.75 = 187.6875 → `187.688`
- B: 10 · 0 · 0.9 = 0 → `0.000`

```json
{"ok":true,"result":{"table":{"columns":["dizi","p","h","pr","uretim"],"rows":[["A","2.5","100.1","0.75","187.688"],["B","10","0","0.9","0.000"]]}}}
```

Örnek 3 (geçersiz): Örnek 1'de mart satırının PR hücresi `"1.2"` (PR > 1) ya da `""` (boş hücre) ya da kwp hücresi `"0"` (kWp > 0 değil) olursa sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
