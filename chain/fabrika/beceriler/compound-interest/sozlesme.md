# compound-interest 0.1.0 sözleşmesi

Görev: her satırda anapara, yıllık nominal oran, yıl sayısı, bileşik sıklığı ve isteğe bağlı dönem sonu katkısından vade sonu değerini, toplam faizi ve efektif yıllık oranı hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: genel finans matematiğinin dönemsel bileşik faiz ve dönem sonu ödemeli düzenli birikim (sıradan anüite) gelecek değer tanımları; kamu malı başvuru olarak ABD Menkul Kıymetler ve Borsa Komisyonu'nun Investor.gov bileşik faiz açıklaması (ABD hükümeti eseri) ve 12 CFR Part 1030 (Regulation DD, Truth in Savings) Ek A'daki yıllık getiri (APY) kavramı (ABD federal düzenlemesi). Formüller kendi sözlerimizle yazılmıştır; metin, tablo ya da kod kopyalanmamıştır. Beceri yatırım, vergi ya da hukuki görüş vermez; yalnız verilen değerlerle aritmetik yapar.

Zincirdeki yeri: `csv-table-read` → `compound-interest` → `table-xlsx-write` (057-02, 057-03, 057-05). Yalnız bu hesap adımını tanımlar; okuma, sıralama, toplama, eşik ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "principal_column": ad, "rate_column": ad, "years_column": ad, "compounding": tam sayı | "compounding_column": ad, "contribution_column": ad, "future_value_column": ad, "interest_column": ad, "effective_column": ad, "decimals": 0–8 tam sayı, "rate_decimals": 0–8 tam sayı}`; başka alan yok.

- Zorunlu alanlar: `table`, `id_column`, `principal_column`, `rate_column`, `years_column`, `future_value_column`, `interest_column`, `effective_column`, `decimals`, `rate_decimals`.
- Bileşik sıklığı için `compounding` ve `compounding_column` alanlarından tam olarak biri bulunur; ikisi birden ya da hiçbiri yoksa girdi geçersizdir. Bir alanın anahtarı yazılmışsa verilmiş sayılır; `null` değer geçersizdir.
- `contribution_column` isteğe bağlıdır; yoksa her satırda katkı 0'dır. Yazılmışsa geçerli bir sütun adı olmalıdır (`null` geçersiz).
- `compounding`, `decimals`, `rate_decimals` JSON tam sayısıdır (`12.0`, `"12"`, `true` geçersiz). `compounding` 1–365; `decimals` ve `rate_decimals` 0–8. Üçü de satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Anapara` ≠ `anapara`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `principal_column`, `rate_column`, `years_column` ve verilmişse `compounding_column`, `contribution_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (`future_value_column`, `interest_column`, `effective_column`) tabloda bulunmaz ve birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır, yalnız boşluktan oluşan hücre geçerli bir kimliktir. Kimlikler birbirinden farklıdır (birebir dizgi eşitliği); yinelenen kimlik girdiyi geçersiz yapar. Kimlik hesaba katılmaz.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boşluk, `+`, virgül, üs gösterimi (`1E5`) ve boş hücre geçersizdir.
- Anapara P: ondalık metin, P ≥ 0.
- Yıllık nominal oran r: ondalık metin, kesir olarak (`0.4500` = %45; `45` yüzde değil 45 katı sayılır, dönüşüm yoktur). Negatif olabilir, ama dönem oranı i = r / m kesin olarak −1'den büyük olmalıdır (r > −m); r ≤ −m girdiyi geçersiz yapar.
- Yıl y: tam sayı metni, desen `^(0|[1-9][0-9]{0,2})$`, 0 ≤ y ≤ 100 (`1.0`, `05`, `-0`, `+1` geçersiz).
- Sıklık m: istekte `compounding` ya da her satırda `compounding_column` hücresi; hücre deseni `^[1-9][0-9]{0,2}$`, 1 ≤ m ≤ 365 (`12.0`, `012` geçersiz). Sütundan verilirse satırdan satıra değişebilir.
- Katkı C (verilmişse): ondalık metin, C ≥ 0; her dönem sonunda eklenen tutardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. Dönem sayısı tam sayı olduğundan üs alma kesindir.

- i = r / m; n = m × y.
- Vade sonu değeri: i ≠ 0 ise FV = P × (1 + i)^n + C × ((1 + i)^n − 1) / i; i = 0 ise FV = P + C × n. n = 0 ise FV = P.
- Toplam faiz: I = FV − P − C × n; FV'nin kesin değerinden bulunur, yuvarlanmış FV'den değil. r < 0 ise I negatif olabilir.
- Efektif yıllık oran: E = (1 + i)^m − 1 (yıl sayısından, anaparadan ve katkıdan bağımsızdır; y = 0 olsa da hesaplanır). Kesir olarak yazılır (`0.1268`), yüzde olarak değil.
- Yuvarlama: FV ve I `decimals`, E `rate_decimals` kesir basamağına, kesin değerden tek adımda `half_up` ile (tam yarıda sıfırdan uzağa: `10.005`→`10.01`, `-10.005`→`-10.01`) yuvarlanır. Ara yuvarlama yoktur. Üçü birbirinden bağımsız yuvarlandığı için yuvarlanmış FV − P − C × n, yuvarlanmış I'ya eşit olmayabilir (Örnek 2, B3).
- Yazım: her zaman tam `decimals` (E için `rate_decimals`) kesir basamağıyla; basamak 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (`-0.004`, 2 basamak → `0.00`).
- Sonuç sınırı: yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa (|değer| ≥ 10^32) bütün girdi geçersizdir.
- Kapsam dışı: sürekli bileşik, kesirli yıl ya da kesirli dönem, değişken oran, dönem başı katkı, vergi/stopaj, enflasyon ve masraf. Bunlar için ayrı beceri gerekir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `future_value_column`, `interest_column`, `effective_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır (`0.4500` `0.4500` kalır).
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır; istek alanları ve sütun adları yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, çift anahtar ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

### Örnek 1: istekte sıklık, katkısız

Girdi:

```json
{"table":{"columns":["hesap","anapara","oran","yil"],"rows":[["M1","10000","0.12","1"],["M2","5000","0.4500","2"]]},"id_column":"hesap","principal_column":"anapara","rate_column":"oran","years_column":"yil","compounding":12,"future_value_column":"vade_sonu","interest_column":"faiz","effective_column":"efektif","decimals":2,"rate_decimals":4}
```

Hesap:

- M1: i = 0.12 / 12 = 0.01, n = 12. 1.01^12 = 1.12682503…; FV = 11268.25030131… → `11268.25`; I = 1268.25030131… → `1268.25`; E = 0.12682503… → `0.1268`.
- M2: i = 0.45 / 12 = 0.0375, n = 24. 1.0375^24 = 2.41943817…; FV = 12097.19088492… → `12097.19`; I = 7097.19088492… → `7097.19`; E = 1.0375^12 − 1 = 0.55545433… → `0.5555`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hesap","anapara","oran","yil","vade_sonu","faiz","efektif"],"rows":[["M1","10000","0.12","1","11268.25","1268.25","0.1268"],["M2","5000","0.4500","2","12097.19","7097.19","0.5555"]]}}}
```

### Örnek 2: sütundan sıklık, katkı, sıfır ve negatif oran, sıfır yıl

Girdi (`not` sütunu adı geçmediği için denetlenmez):

```json
{"table":{"columns":["kod","anapara","oran","yil","siklik","katki","not"],"rows":[["B1","1000","0.06","2","4","100",""],["B2","1000","0","1","12","50","x"],["B3","1000.005","0.1","1","1","0",""],["B4","1000","-0.01","1","1","0",""],["B5","2500","0.30","0","365","0",""]]},"id_column":"kod","principal_column":"anapara","rate_column":"oran","years_column":"yil","compounding_column":"siklik","contribution_column":"katki","future_value_column":"vs","interest_column":"faiz","effective_column":"ear","decimals":2,"rate_decimals":4}
```

Hesap:

- B1: i = 0.06 / 4 = 0.015, n = 8. 1.015^8 = 1.12649258…; P × 1.015^8 = 1126.49258659…; C × (1.015^8 − 1) / 0.015 = 843.28391063…; FV = 1969.77649723… → `1969.78`; C × n = 800; I = 1969.77649723… − 1000 − 800 = 169.77649723… → `169.78`; E = 1.015^4 − 1 = 0.06136355… → `0.0614`.
- B2: i = 0 → FV = 1000 + 50 × 12 = 1600 → `1600.00`; I = 1600 − 1000 − 600 = 0 → `0.00`; E = 0 → `0.0000`.
- B3: i = 0.1, n = 1. FV = 1000.005 × 1.1 = 1100.0055 → `1100.01`; I kesin FV'den: 1100.0055 − 1000.005 = 100.0005 → `100.00`. Yuvarlanmış FV'den çıkarılsaydı 1100.01 − 1000.005 = 100.005 bulunurdu; bu yol kullanılmaz. E = 0.1 → `0.1000`.
- B4: i = −0.01 (> −1, geçerli), n = 1. FV = 990 → `990.00`; I = −10 → `-10.00`; E = −0.01 → `-0.0100`.
- B5: y = 0 → n = 0, FV = P = 2500 → `2500.00`; I = 0 → `0.00`; E = (1 + 0.30/365)^365 − 1 = 0.34969248… → `0.3497`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","anapara","oran","yil","siklik","katki","not","vs","faiz","ear"],"rows":[["B1","1000","0.06","2","4","100","","1969.78","169.78","0.0614"],["B2","1000","0","1","12","50","x","1600.00","0.00","0.0000"],["B3","1000.005","0.1","1","1","0","","1100.01","100.00","0.1000"],["B4","1000","-0.01","1","1","0","","990.00","-10.00","-0.0100"],["B5","2500","0.30","0","365","0","","2500.00","0.00","0.3497"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 1'in isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hesap","anapara","oran","yil","vade_sonu","faiz","efektif"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de yıl hücresi `"1.5"` ya da `"101"`.
- Örnek 1'de hem `compounding` hem `compounding_column` verilmiş; ya da ikisi de yok.
- `compounding` `0`, `366` ya da `12.0`.
- m = 1 iken oran `"-1"` (i = −1).
- Anapara `"-5"`, katkı `"-1"` ya da boş hücre `""`.
- İki satırda aynı kimlik `"M1"`.
- `future_value_column` tabloda zaten var, ya da `interest_column` ile aynı ad.
- `decimals` `9` ya da `"2"`; satır olmasa da.
- Yuvarlanmış vade sonu değerinin tam kısmı 32 basamağı aşıyor.
