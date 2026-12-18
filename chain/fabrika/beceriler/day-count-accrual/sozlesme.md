# day-count-accrual 0.1.0 sözleşmesi

Görev: her satırda (bir tahakkuk) anapara, yıllık oran ve tarih aralığından seçilen gün sayım kuralıyla (ACT/360, ACT/365F, 30E/360) gün sayısını, yıl kesrini ve basit faiz tahakkukunu hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: genel finans matematiğinin kamuya açık gün sayım kuralı tanımları (gerçek takvim günü / 360, gerçek takvim günü / 365 sabit taban, 30E/360 "Eurobond basis": ayın 31'i 30 sayılır) ve basit faiz formülü faiz = anapara × oran × gün / taban; ACT/360 kuralı ayrıca Avrupa Merkez Bankası'nın kamuya açık para politikası belgelerinde faiz hesabı için kullanılır. ISDA ve ICMA tanım metinleri, tabloları ya da herhangi bir kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "id_column": ad, "amount_column": ad, "rate_column": ad, "start_column": ad, "end_column": ad, "convention": kural | "convention_column": ad, "days_column": ad, "year_fraction_column": ad, "accrual_column": ad, "decimals": tam sayı}`; `convention` ile `convention_column`'dan tam olarak biri bulunur (ikisi birden ya da hiçbiri geçersiz), diğer bütün alanlar zorunludur, başka alan yok.

## Kapsam

- Tahakkuk basit faizdir, bileşik değildir. Oran yıllık orandır ve kesir olarak yazılır (`0.4250` = %42,50).
- Kapsam dışı: ACT/ACT (ISDA ve ICMA türleri), 30/360 US (bond basis), 30E+/360, 30/360 ISDA ve Şubat sonu düzeltmeleri, iş günü düzeltmesi ve tatil takvimleri, bileşik faiz, kupon dönemi ve ödeme takvimi üretimi. Beceri yalnız verilen iki tarih arasını bu üç kuralla sayar.
- Beceri kredi, yatırım, faiz mevzuatı ya da hukuki görüş vermez; hangi kuralın bir sözleşmeye uygulanacağına karar vermez.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma yok, harf duyarlı; yalnız `""` boş sayılır, yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- Girdi sütunları (`id_column`, `amount_column`, `rate_column`, `start_column`, `end_column` ve verilmişse `convention_column`) tabloda vardır ve birbirinden farklıdır. Üç yeni sütun (`days_column`, `year_fraction_column`, `accrual_column`) tabloda yoktur ve birbirinden farklıdır.
- Kimlik hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik geçersiz).
- Anapara ondalık metin ve ≥ 0. Oran ondalık metin; negatif oran serbesttir (tahakkuk negatif çıkar).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre (`""`) ve boşluk içeren hücre geçersizdir.
- Tarih hücresi `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` desenindedir ve Gregoryen takvimde geçerli bir gündür: yıl 0001–9999, ay 01–12, gün o ayın gün sayısını aşmaz; artık yıl 4'e bölünen yıldır, 100'e bölünüp 400'e bölünmeyen yıl artık değildir (`2024-02-29` ve `2000-02-29` geçerli; `2023-02-29`, `1900-02-29`, `2024-04-31`, `0000-01-01`, `2024-1-05`, `2024/01/05` geçersiz). Saat ve saat dilimi yoktur.
- Bitiş tarihi ≥ başlangıç tarihi (aynı gün geçerlidir); bitiş önce ise girdi geçersizdir.
- Kural değeri tam olarak `"ACT/360"`, `"ACT/365F"` ya da `"30E/360"`dir (harf duyarlı, kırpma yok; `"act/360"`, `"ACT/365"`, `"30/360"`, `" ACT/360"` geçersiz). `convention` istekte verilmişse satır olmasa da doğrulanır; `convention_column` verilmişse her satırın hücresi bu üç değerden biridir ve satırlar farklı kural kullanabilir.
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır. `decimals` yalnız tahakkuka uygulanır.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Gün sayısı (başlangıç günü dahil değil, bitiş günü dahil; aynı gün → 0):
  - ACT/360 ve ACT/365F: iki tarih arasındaki takvim günü farkı.
  - 30E/360: başlangıç Y1-M1-D1, bitiş Y2-M2-D2. D1 31 ise 30 alınır; D2 31 ise 30 alınır. Gün = 360 × (Y2 − Y1) + 30 × (M2 − M1) + (D2 − D1). Şubat sonu için düzeltme yoktur (28 ya da 29 Şubat olduğu gibi kalır). Bitiş ≥ başlangıç olduğundan sonuç ≥ 0'dır.
- Taban: ACT/360 ve 30E/360 için 360, ACT/365F için 365 (artık yılda da 365).
- Yıl kesri = gün / taban, kesin; sabit 10 kesir basamağına `half_up` yuvarlanıp her zaman 10 kesir basamağıyla yazılır (`decimals`'tan bağımsız).
- Tahakkuk = anapara × oran × gün / taban, kesin (Fraction); yuvarlanmış yıl kesri kullanılmaz. `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `-2.125`→`-2.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanmış değer sıfırsa `-0` yazılmaz (`-0.0000027…` → `0.00`).
- Gün sayısı ondalıksız tam sayı metnidir (`91`, `0`).
- Yazılacak değer 32 tam basamağı aşarsa (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ya da yıl kesrinde 32 tam + 10 kesir basamağına sığmazsa) girdi geçersizdir.
- Kayan nokta kullanılmaz; sonuç işletim sisteminden bağımsız bayt bayt aynıdır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `days_column`, `year_fraction_column`, `accrual_column`. Satır sırası ve girdi hücreleri değişmez.
- Satırsız tablo: yalnız üç sütun adı eklenir, satırsız sonuç döner (`convention_column` verilmişse yine tabloda bulunmalıdır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplı)

Örnek 1 (istekte tek kural, ACT/360; artık yıl Şubatı):

Girdi:

```json
{"table":{"columns":["no","anapara","oran","bas","bit"],"rows":[["T1","1000000","0.0425","2024-01-15","2024-04-15"],["T2","750","0.1","2024-03-31","2024-03-31"]]},"id_column":"no","amount_column":"anapara","rate_column":"oran","start_column":"bas","end_column":"bit","convention":"ACT/360","days_column":"gun","year_fraction_column":"yil_kesri","accrual_column":"tahakkuk","decimals":2}
```

Elle hesap:

- T1: 15 Ocak → 31 Ocak 16 gün, Şubat 2024 29 gün, Mart 31 gün, 1–15 Nisan 15 gün: 16 + 29 + 31 + 15 = 91. Yıl kesri 91/360 = 0.252777777… → `0.2527777778`. Tahakkuk 1000000 × 0.0425 × 91 / 360 = 3867500 / 360 = 10743.0555… → `10743.06`.
- T2: aynı gün → 0 gün, `0.0000000000`, `0.00`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["no","anapara","oran","bas","bit","gun","yil_kesri","tahakkuk"],"rows":[["T1","1000000","0.0425","2024-01-15","2024-04-15","91","0.2527777778","10743.06"],["T2","750","0.1","2024-03-31","2024-03-31","0","0.0000000000","0.00"]]}}}
```

Aynı T1 satırı ACT/365F ile: 91 gün, 91/365 = 0.24931506849… → `0.2493150685`, 3867500 / 365 = 10595.8904… → `10595.89`. 30E/360 ile: D1 = 15, D2 = 15, gün = 30 × 3 + 0 = 90, `0.2500000000`, 42500 × 90 / 360 = `10625.00`.

Örnek 2 (satır başına kural sütunu; 28 Şubat ve 31 Mart; negatif oran; sıfıra yuvarlanan negatif):

Girdi:

```json
{"table":{"columns":["no","anapara","oran","bas","bit","kural"],"rows":[["N1","5000","-0.005","2023-02-28","2023-03-31","30E/360"],["N2","5000","-0.005","2023-02-28","2023-03-31","ACT/360"],["N3","5000","-0.005","2023-02-28","2023-03-31","ACT/365F"],["N4","1","-0.001","2024-01-01","2024-01-02","ACT/360"]]},"id_column":"no","amount_column":"anapara","rate_column":"oran","start_column":"bas","end_column":"bit","convention_column":"kural","days_column":"gun","year_fraction_column":"yk","accrual_column":"faiz","decimals":2}
```

Elle hesap:

- N1 (30E/360): D1 = 28 (Şubat sonu düzeltmesi yok), D2 = 31 → 30; gün = 360 × 0 + 30 × (3 − 2) + (30 − 28) = 32. Yıl kesri 32/360 = 0.08888… → `0.0888888889`. Tahakkuk 5000 × (−0.005) × 32 / 360 = −800 / 360 = −2.2222… → `-2.22`.
- N2 (ACT/360): 28 Şubat 2023 → 31 Mart 2023 = 1 + 30 = 31 gün (2023 artık değil). 31/360 = 0.086111… → `0.0861111111`. −25 × 31 / 360 = −775 / 360 = −2.15277… → `-2.15`.
- N3 (ACT/365F): 31 gün, 31/365 = 0.084931506849… → `0.0849315068`. −775 / 365 = −2.12328… → `-2.12`.
- N4: 1 gün; 1/360 = 0.0027777… → `0.0027777778`. 1 × (−0.001) × 1 / 360 = −0.0000027… → 2 basamakta sıfır, `-0` yazılmaz → `0.00`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["no","anapara","oran","bas","bit","kural","gun","yk","faiz"],"rows":[["N1","5000","-0.005","2023-02-28","2023-03-31","30E/360","32","0.0888888889","-2.22"],["N2","5000","-0.005","2023-02-28","2023-03-31","ACT/360","31","0.0861111111","-2.15"],["N3","5000","-0.005","2023-02-28","2023-03-31","ACT/365F","31","0.0849315068","-2.12"],["N4","1","-0.001","2024-01-01","2024-01-02","ACT/360","1","0.0027777778","0.00"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `convention` ve `convention_column` birlikte; ikisi de yok; `"convention":"ACT/365"`; bitiş başlangıçtan önce; `2023-02-29`; anapara `"-1"`; boş oran hücresi `""`; `decimals` `9`; yinelenen kimlik.
