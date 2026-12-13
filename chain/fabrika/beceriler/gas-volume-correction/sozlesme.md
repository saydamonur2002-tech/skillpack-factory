# gas-volume-correction 0.1.0 sözleşmesi

Görev: her satırda ölçülen gaz hacmini sayaç basıncı, gaz sıcaklığı ve isteğe bağlı sıkıştırılabilirlik oranıyla standart koşullara düzeltir ve düzeltilmiş hacmi ile düzeltme katsayısını iki yeni sütun olarak en sona ekler. Kaynak: ideal gaz yasasından (birleşik gaz yasası, P·V/(Z·T) sabit; kamu malı fizik tanımı) türeyen genel hacim düzeltme tanımı Vn = V·(P/Pn)·(Tn/T)·(Zn/Z); kelvin dönüşümü T = t + 273.15 ve 1 bar = 1000 mbar, NIST SP 811 "Guide for the Use of the International System of Units" (ABD hükümeti belgesi, kamu malı) tanımlarıdır. Telifli hacim dönüştürücü standartlarından (ör. EN 12405) madde numarası, tablo ya da Z hesabı alınmaz; Z/Zn oranı hesaplanmaz, kullanıcıdan gelir. Kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır.

Girdi: `{"table": ortak tablo, "volume_column": ad, "pressure_column": ad, "temperature_column": ad, "compressibility_column": ad, "pressure_unit": "mbar_gauge" | "bar_abs", "atmospheric_pressure_mbar": ondalık metin, "standard_temperature": 0 | 15, "volume_decimals": 0–8 tam sayı, "factor_decimals": 0–8 tam sayı}`; başka alan yok.

- Zorunlu alanlar: `table`, `volume_column`, `pressure_column`, `temperature_column`, `pressure_unit`, `standard_temperature`, `volume_decimals`, `factor_decimals`.
- `compressibility_column` isteğe bağlıdır: yoksa her satırda Z/Zn = 1 alınır. Verilmişse sütun tabloda olmalıdır. `null` değeri alanın yokluğu sayılmaz, geçersizdir.
- `atmospheric_pressure_mbar`: `pressure_unit` `"mbar_gauge"` ise zorunludur; `"bar_abs"` ise BULUNMAMALIDIR (bulunursa girdi geçersizdir; sessizce yok sayılmaz).
- Adı geçen sütun adları (üç ya da dört) birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `corrected_volume` ve `correction_factor` sütunları (bu sırayla) eklenmiş olarak.

## Birimler ve sabitler

- Hacim V: m³ (sayaçta ölçülen, işletme koşullarında). Düzeltilmiş hacim Vn: Sm³ (standart m³).
- `pressure_unit` `"mbar_gauge"`: basınç hücresi mbar cinsinden gösterge (atmosfere göre) basıncıdır; mutlak basınç `P = (p_g + p_atm) / 1000` bar, p_atm = `atmospheric_pressure_mbar` (mbar, mutlak). `"bar_abs"`: basınç hücresi doğrudan mutlak basınçtır, `P = p` bar.
- Standart basınç Pn = 1.01325 bar (sabit, kesin; istekte verilmez).
- Standart sıcaklık: `standard_temperature` 15 ise Tn = 288.15 K, 0 ise Tn = 273.15 K. Gaz sıcaklığı hücresi t °C; T = t + 273.15 K.
- Sıkıştırılabilirlik hücresi `r = Z/Zn` boyutsuz orandır (işletme Z'sinin standart Zn'ye oranı); formüldeki (Zn/Z) çarpanı 1/r'dir.
- Birim metinleri birebir eşleşir: yalnız `"mbar_gauge"` ve `"bar_abs"` geçerlidir (`"mbar"`, `"bar"`, `"BAR_ABS"` geçersiz).

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`V` ≠ `v`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır.
- `corrected_volume` ya da `correction_factor` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `Corrected_Volume` sorun değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Hücreler ve `atmospheric_pressure_mbar` bu desene uyan JSON metinleridir (JSON sayısı `1013.25` geçersiz).
- Hücre aralıkları: hacim V ≥ 0 (sıfır geçerlidir); sıcaklık t > −273.15 (T > 0; `-273.15` geçersiz); r > 0. `bar_abs`'ta basınç p > 0. `mbar_gauge`'da gösterge basıncı eksi olabilir (vakum) ama p_g + p_atm > 0 olmalıdır; `atmospheric_pressure_mbar` > 0.
- Boş hücre (`""`), yalnız boşluklu hücre ya da başı/sonu boşluklu hücre adı geçen sütunlarda geçersizdir (Z sütununda boş hücre 1 sayılmaz). Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- `standard_temperature` JSON tam sayısıdır ve yalnız 0 ya da 15 olabilir (`15.0`, `"15"`, `20`, `true` geçersiz). `volume_decimals` ve `factor_decimals` JSON tam sayılarıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Birim, atmosfer basıncı, standart sıcaklık ve iki basamak alanı satır olmasa da doğrulanır.
- Satırsız tablo: yalnız iki sütun adı eklenir, satır yoktur. Satır sırası korunur; aynı değerlerin yinelenmesi serbesttir (her satır bağımsız hesaplanır, anahtar yoktur).

## Hesap

Her satır için, bütünüyle kesin kesir (Fraction ya da eşdeğer kesin aritmetik) ile:

1. P (bar, mutlak) yukarıdaki birim kuralıyla; T = t + 273.15; Tn standart sıcaklıktan; r Z sütunundan ya da 1.
2. Düzeltme katsayısı `C = (P / 1.01325) · (Tn / T) · (1 / r)`.
3. Düzeltilmiş hacim `Vn = V · C`. Vn kesin C'den hesaplanır, yuvarlanmış katsayıdan DEĞİL.
4. Yazım: `corrected_volume` = Vn'nin `volume_decimals` kesir basamağına, `correction_factor` = C'nin `factor_decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `850.25`, 1 basamak → `850.3`) yuvarlanmışı. Her değer her zaman tam istenen kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz). Ara yuvarlama yoktur.
5. Değerler ≥ 0'dır; `0` hacim `0.000…` yazılır, eksi işaret çıkmaz.
6. Yazılan bir değer 32 tam basamağı aşarsa (çok büyük V ya da C) girdi INVALID_INPUT'tur (tablo.py `ondalik_yaz` kuralı). Kayan nokta hiçbir adımda kullanılmaz.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış; kesirler tam, ondalık açılımlar 12 kesir basamağına kısaltılmıştır)

Örnek 1 (gösterge basıncı mbar, atmosfer 1013.25 mbar, Tn = 15 °C, Z sütunu yok; sıfır hacim ve eksi gösterge basıncı; `volume_decimals` 3, `factor_decimals` 6):

Girdi: `{"table":{"columns":["sayac","V","p","t"],"rows":[["S1","100","21","10"],["S2","2500.5","300","-5"],["S3","0","21","15"],["S4","1250","-13.25","15"]]},"volume_column":"V","pressure_column":"p","temperature_column":"t","pressure_unit":"mbar_gauge","atmospheric_pressure_mbar":"1013.25","standard_temperature":15,"volume_decimals":3,"factor_decimals":6}`

Hesap (Pn = 1.01325, Tn = 288.15):
- S1: P = (21 + 1013.25)/1000 = 1.03425; T = 283.15; C = 1.03425·288.15/(1.01325·283.15) = 1.038749852464…; Vn = 103.874985246473… → `103.875`, `1.038750`.
- S2: P = 1.31325; T = 268.15; C = 1.392745037446…; Vn = 2500.5·C = 3482.558966134849… → `3482.559`, `1.392745`.
- S3: P = 1.03425; T = 288.15; C = 1.03425/1.01325 = 1.020725388601…; Vn = 0 → `0.000`, `1.020725`.
- S4: P = (−13.25 + 1013.25)/1000 = 1; T = 288.15; C = 1/1.01325 = 0.986923266716…; Vn = 1233.654083395016… → `1233.654`, `0.986923`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["sayac","V","p","t","corrected_volume","correction_factor"],"rows":[["S1","100","21","10","103.875","1.038750"],["S2","2500.5","300","-5","3482.559","1.392745"],["S3","0","21","15","0.000","1.020725"],["S4","1250","-13.25","15","1233.654","0.986923"]]}}}`

Örnek 2 (mutlak basınç bar, Tn = 0 °C, Z/Zn sütunu var; `half_up` tam yarı; `volume_decimals` 1, `factor_decimals` 5):

Girdi: `{"table":{"columns":["V","P","t","zr"],"rows":[["1000","4.01325","12.5","0.99"],["850.25","1.01325","0","1"],["10","2","-20","1.25"]]},"volume_column":"V","pressure_column":"P","temperature_column":"t","compressibility_column":"zr","pressure_unit":"bar_abs","standard_temperature":0,"volume_decimals":1,"factor_decimals":5}`

Hesap (Pn = 1.01325, Tn = 273.15):
- Satır 1: T = 285.65; C = (4.01325/1.01325)·(273.15/285.65)/0.99 = 3.825704165443…; Vn = 3825.704165443819… → `3825.7`, `3.82570`.
- Satır 2: P = Pn, T = Tn, r = 1 → C = 1 tam; Vn = 850.25 → `850.3` (tam yarı, sıfırdan uzağa; `half_even` olsaydı `850.2`), `1.00000`.
- Satır 3: T = 253.15; C = (2/1.01325)·(273.15/253.15)/1.25 = 1.703831501029…; Vn = 17.038315010292… → `17.0`, `1.70383`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["V","P","t","zr","corrected_volume","correction_factor"],"rows":[["1000","4.01325","12.5","0.99","3825.7","3.82570"],["850.25","1.01325","0","1","850.3","1.00000"],["10","2","-20","1.25","17.0","1.70383"]]}}}`

Örnek 3 (geçersiz): `bar_abs` ile birlikte `atmospheric_pressure_mbar` verilmesi; `mbar_gauge` ile `atmospheric_pressure_mbar` eksik; gösterge basıncı `"-1013.25"` (atmosfer 1013.25 iken P = 0); sıcaklık `"-273.15"`; hacim `"-1"`; Z hücresi `""` ya da `"0"`; `standard_temperature` `20` ya da `"15"`; `compressibility_column` `null`; `pressure_unit` `"bar"`; `factor_decimals` `9`; tabloda zaten `correction_factor` sütunu → her biri INVALID_INPUT, çıkış 2.
