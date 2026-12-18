# depreciation-schedule 0.1.0 sözleşmesi

Görev: her satırı bir varlık olan tablodan, maliyet, hurda değeri, ömür ve yönteme göre yıl yıl doğrusal (SL) ya da azalan bakiyeler (DB) amortisman tablosunu yeni tablo olarak üretir. Kaynak: ABD Gelir İdaresi IRS Publication 946 "How To Depreciate Property" (doğrusal yöntem ve azalan bakiyeler yönteminin genel tanımı) ve ABD FASAB SFFAS 6 (maliyetin, hurda değeri düşülerek faydalı ömre sistematik dağıtımı); ikisi de ABD devlet eseridir, kamu malıdır. Tanımlar burada kendi sözlerimizle yazılmıştır; IRS'in MACRS oran tabloları, yarı yıl/çeyrek ortası kuralları ve sınıf ömürleri kullanılmaz.

Girdi: `{"table": ortak tablo, "asset_column": ad, "cost_column": ad, "salvage_column": ad, "life_column": ad, "method_column": ad, "db_factor": ondalık metin, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu, başka alan yok; beş sütun adı birbirinden farklıdır.

## Hücre kuralları (her satır bir varlık)

- Varlık kimliği (`asset_column`): boş (`""`) olamaz ve yalnız ASCII boşluk karakterlerinden (U+0020, U+0009, U+000A, U+000D) oluşamaz; kırpılmaz, çıkışa birebir yazılır. Kimlikler birbirinden farklıdır; eşitlik birebir dizgi eşitliğidir, harf duyarlıdır (`A1` ile `a1` farklı, `A1` ile `A1 ` farklı). Yinelenen kimlik bütün girdiyi geçersiz yapar.
- Maliyet C (`cost_column`): ondalık metin, C > 0.
- Hurda S (`salvage_column`): ondalık metin, 0 ≤ S ≤ C (`-0` sıfırdır ve kabul edilir).
- Ömür L (`life_column`): `^[1-9][0-9]{0,2}$` desenine uyan tam sayı metni ve 1 ≤ L ≤ 100 (yıl). `05`, `5.0`, `+5`, ` 5`, `0`, `101` geçersizdir.
- Yöntem (`method_column`): tam olarak `SL` ya da `DB` (harf duyarlı; `sl`, `Db`, ` SL`, `""` geçersiz). Aynı tabloda iki yöntem karışık bulunabilir.
- Boş hücre hiçbir hesap sütununda varsayılan değer almaz (0 sayılmaz); geçersizdir.
- Adı geçmeyen sütunlar denetlenmez, hesaba girmez ve çıkışa taşınmaz.

## İstek düzeyi alanlar

- `db_factor` f: ondalık metin (JSON sayısı geçersiz), 1 ≤ f ≤ 3 (`"2"` iki kat azalan bakiye, `"1.5"` yüzde 150 azalan bakiye). Hiç DB satırı olmasa da, satır olmasa da zorunludur ve doğrulanır; SL satırlarında kullanılmaz.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8 aralığındadır ve satır olmasa da doğrulanır.

## Hesap

Bütün hesap kesin kesirle (Fraction) yapılır; kayan nokta yoktur. `half_up` = `decimals` kesir basamağına tam yarıda sıfırdan uzağa yuvarlama (`2.125`→`2.13`).

1. Yazılmış maliyet C_w = half_up(C), yazılmış hurda S_w = half_up(S). Bundan sonraki bütün hesap C_w ve S_w ile yürür; ham C ve S yalnız bu ikisini bulmak için kullanılır. (Yuvarlama tekdüze olduğundan S_w ≤ C_w; C_w = S_w ise bütün amortismanlar 0'dır.)
2. Yıl 1'in açılışı O_1 = C_w. Her t yılı için kapanış K_t = O_t − D_t (yazılmış değerlerle kesin), O_(t+1) = K_t.
3. Ham tutar: SL için R_t = (C_w − S_w) / L (her yıl aynı); DB için R_t = O_t × f / L.
4. t < L için D_t = min(half_up(R_t), O_t − S_w). Bu sınır kapanışın S_w'nin altına düşmesini önler; sınıra ulaşan yıldan sonraki yıllarda D_t = 0 olur. Sınır her iki yönteme de uygulanır (SL'de yuvarlama yukarı kaçtığında da devreye girer; örnek 4).
5. Son yıl (t = L): D_L = O_L − S_w (kalan fark); böylece son kapanış tam S_w'dir. Kural 4 sayesinde D_L ≥ 0'dır. L = 1 ise tek yıl doğrudan son yıldır: D_1 = C_w − S_w.
6. Birikmiş A_t = D_1 + … + D_t (= C_w − K_t).
7. Kıst amortisman (yıl ortası alım/satım), DB'den SL'ye geçiş kuralı, VUK'a özgü oranlar ve süreler, yeniden değerleme, enflasyon düzeltmesi kapsam dışıdır; beceri bunları uygulamaz.

## Çıkış

- Yeni tablo; sütunlar sırasıyla `asset`, `year`, `opening`, `depreciation`, `accumulated`, `closing`. Sütun adları sabittir; girdi sütun adlarından bağımsızdır (girdi tablosunda bu adların bulunması sorun değildir).
- `asset`: kimlik hücresi birebir. `year`: 1..L, ondalıksız tam sayı metni (`1`, `10`). `opening` O_t, `depreciation` D_t, `accumulated` A_t, `closing` K_t: her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); negatif sıfır yazılmaz (`0.00`).
- Satır sırası: varlıklar girdi satır sırasıyla, her varlıkta `year` artan.
- Toplam çıkış satırı (bütün varlıkların L toplamı) en çok 10.000'dir; aşarsa girdi geçersizdir.
- Sonuç sınırı: yazılan her değer en çok 32 tam basamaklı olmalıdır; aşan bir değer (ör. `decimals` 0 iken C = `99999999999999999999999999999999.5` → C_w 33 basamak) bütün girdiyi geçersiz yapar.
- Satırsız tablo: altı sütunlu satırsız sonuç `{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[]}}}`.
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); C, S ve `db_factor` buna uyar.
- Ortak tablo: sütun adları boş olmayan, benzersiz dizgilerdir; her satır başlık genişliğindedir, her hücre dizgidir. Sütun adları birebir, harf duyarlı ve kırpılmadan eşleşir; yalnız boşluktan oluşan bir ad (`" "`) geçerli bir addır ve yalnız kendisiyle eşleşir.
- Adı geçen beş sütun tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar, ortam okunmaz.

## Elle hesaplanmış örnekler

Örnek 1 — SL'de son yıl farkı, DB'de hurda sınırı ve sonraki sıfır yıllar.

Girdi:
```json
{"table":{"columns":["arac","maliyet","hurda","omur","yontem","not"],"rows":[["A1","1000","0","3","SL","x"],["B2","9000","3000","6","DB",""]]},"asset_column":"arac","cost_column":"maliyet","salvage_column":"hurda","life_column":"omur","method_column":"yontem","db_factor":"2","decimals":2}
```
Hesap: A1: R = 1000/3 = 333.333… → 333.33; yıl 2 kapanışı 333.34; yıl 3 son yıl: 333.34 − 0.00 = 333.34. B2: f/L = 2/6; yıl 1: 9000 × 1/3 = 3000.00; yıl 2: 6000 × 1/3 = 2000.00; yıl 3: 4000 × 1/3 = 1333.333… → 1333.33, ama O − S_w = 1000.00 → D = 1000.00 (kapanış 3000.00 = hurda); yıl 4 ve 5: min(1000.00, 0.00) = 0.00; yıl 6 son yıl: 3000.00 − 3000.00 = 0.00. `not` sütunu denetlenmez.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[["A1","1","1000.00","333.33","333.33","666.67"],["A1","2","666.67","333.33","666.66","333.34"],["A1","3","333.34","333.34","1000.00","0.00"],["B2","1","9000.00","3000.00","3000.00","6000.00"],["B2","2","6000.00","2000.00","5000.00","4000.00"],["B2","3","4000.00","1000.00","6000.00","3000.00"],["B2","4","3000.00","0.00","6000.00","3000.00"],["B2","5","3000.00","0.00","6000.00","3000.00"],["B2","6","3000.00","0.00","6000.00","3000.00"]]}}}
```

Örnek 2 — DB'de son yıl kalan farkı. `db_factor` istek düzeyinde tektir; bu yüzden f = 2 ve f = 1.5 iki ayrı istektir. Her ikisinde sütun adları ve diğer alanlar örnek 1'deki gibidir.

2a. İstek: satırlar `[["K7","10000","1000","5","DB","x"]]`, `"db_factor":"2"`, `"decimals":2`. Hesap: f/L = 0.4; 4000.00, 2400.00, 1440.00, 864.00; yıl 5 son yıl: 1296.00 − 1000.00 = 296.00.
```json
{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[["K7","1","10000.00","4000.00","4000.00","6000.00"],["K7","2","6000.00","2400.00","6400.00","3600.00"],["K7","3","3600.00","1440.00","7840.00","2160.00"],["K7","4","2160.00","864.00","8704.00","1296.00"],["K7","5","1296.00","296.00","9000.00","1000.00"]]}}}
```

2b. İstek: satırlar `[["K8","1000","100","3","DB","x"]]`, `"db_factor":"1.5"`, `"decimals":2`. Hesap: f/L = 0.5; 500.00, 250.00; yıl 3 son yıl: 250.00 − 100.00 = 150.00.
```json
{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[["K8","1","1000.00","500.00","500.00","500.00"],["K8","2","500.00","250.00","750.00","250.00"],["K8","3","250.00","150.00","900.00","100.00"]]}}}
```

Örnek 3 — girdinin `decimals`'tan fazla kesir basamağı. Satır `["R","1000.555","100.005","2","SL","x"]`, `"decimals":2`: C_w = 1000.56, S_w = 100.01; R = 900.55/2 = 450.275 → 450.28; yıl 2 son yıl: 550.28 − 100.01 = 450.27.
```json
{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[["R","1","1000.56","450.28","450.28","550.28"],["R","2","550.28","450.27","900.55","100.01"]]}}}
```

Örnek 4 — SL'de yukarı yuvarlamanın hurda sınırına takılması. Satır `["Z","0.05","0","7","SL","x"]`, `"decimals":2`: R = 0.05/7 = 0.00714… → 0.01; yıl 1–5: 0.01; yıl 6: min(0.01, 0.00) = 0.00; yıl 7 son yıl: 0.00.
```json
{"ok":true,"result":{"table":{"columns":["asset","year","opening","depreciation","accumulated","closing"],"rows":[["Z","1","0.05","0.01","0.01","0.04"],["Z","2","0.04","0.01","0.02","0.03"],["Z","3","0.03","0.01","0.03","0.02"],["Z","4","0.02","0.01","0.04","0.01"],["Z","5","0.01","0.01","0.05","0.00"],["Z","6","0.00","0.00","0.05","0.00"],["Z","7","0.00","0.00","0.05","0.00"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): hurda > maliyet; ömür `0`, `101` ya da `5.0`; yöntem `sl`; yinelenen kimlik `A1`, `A1`; boş maliyet hücresi; `db_factor` `"0.5"` ya da `"3.01"` ya da JSON sayısı `2`; `decimals` `9`; L toplamı 10.001; fazla alan (ör. `"convention":"half_year"`).
