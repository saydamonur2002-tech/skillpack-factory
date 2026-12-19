# vin-check-digit 0.1.0 sözleşmesi

Görev: her satırda araç şasi numarasının (VIN) biçimini ve 9. konumdaki kontrol hanesini denetler, 10. konum kodundan model yılını çözer ve sonucu üç yeni sütun olarak en sona ekler. Kaynak: ABD federal düzenlemesi 49 CFR Part 565 "Vehicle Identification Number (VIN) Requirements", § 565.15 (karakter kümesi, kontrol hanesi için harf-sayı karşılıkları ve konum ağırlıkları, model yılı kodları); ABD devlet eseri, kamu malı. Kurallar burada kendi sözlerimizle yazılmıştır; ISO 3779 metni ve ticari VIN çözücülerinin tabloları kullanılmaz.

Girdi: `{"table": ortak tablo, "vin_column": ad, "status_column": ad, "check_column": ad, "model_year_column": ad}`; bütün alanlar zorunlu, başka alan yok.

## Ad kuralları

- `vin_column` tabloda vardır. `status_column`, `check_column`, `model_year_column` boş olmayan dizgilerdir, tabloda yoktur ve birbirinden farklıdır.
- Sütun adları birebir, harf duyarlı ve kırpılmadan eşleşir (`VIN` ile `vin` farklı). Yalnız boşluktan oluşan bir ad (`" "`) boş sayılmaz; geçerli bir addır ve yalnız kendisiyle eşleşir.

## Doğrulama bir işarettir

VIN hücresinin içeriği girdiyi hiçbir zaman geçersiz yapmaz; her hücre (boş dizgi dahil) aşağıdaki işaretlerden birini alır. Girdiyi geçersiz yapan yalnız şema ve ad kurallarıdır.

1. Biçim: hücre tam 17 karakterdir ve her karakter `0`–`9` rakamı ya da `I`, `O`, `Q` dışındaki büyük ASCII harftir (`^[A-HJ-NPR-Z0-9]{17}$`). Kırpma ve büyük harfe çevirme yapılmaz: küçük harf, boşluk, tire, ASCII dışı karakter, 16 ya da 18 karakter, boş dizgi biçim hatasıdır. Biçim hatasında `status` = `format`, `check` = `""`, `model_year` = `""`.
2. Kontrol hanesi (biçim doğruysa): her konumun sayı değeri bulunur — rakam kendi değeridir; harfler: A=1, B=2, C=3, D=4, E=5, F=6, G=7, H=8, J=1, K=2, L=3, M=4, N=5, P=7, R=9, S=2, T=3, U=4, V=5, W=6, X=7, Y=8, Z=9. Konum ağırlıkları 1'den 17'ye: 8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2 (9. konumun ağırlığı 0'dır, kendi değeri toplama girmez). Ağırlıklı toplamın 11'e bölümünden kalan 0–9 ise hane o rakamdır, 10 ise `X`'tir. `check` sütununa her zaman hesaplanan hane yazılır. 9. konumdaki karakter hesaplanan haneye eşitse `status` = `ok`, değilse `check` (9. konumda `X` dışında bir harf bulunması da `check`'tir).
3. Model yılı (biçim doğruysa, kontrol hanesi sonucundan bağımsız olarak): 10. konum kodu sırasıyla A, B, C, D, E, F, G, H, J, K, L, M, N, P, R, S, T, V, W, X, Y, 1, 2, 3, 4, 5, 6, 7, 8, 9 dizisindeki sırası k (0–29) ile çözülür. 7. konum rakamsa yıl = 1980 + k (1980–2009), harfse yıl = 2010 + k (2010–2039). Bu, 49 CFR 565'teki binek otomobil ve hafif ticari araç (brüt ağırlığı 10.000 lb ve altı) kuralıdır; beceri bunu araç türüne bakmadan her VIN'e uygular. 10. konum bu dizide değilse (`U`, `Z`, `0`) `model_year` = `""`. Yıl 4 haneli tam sayı metnidir.

## Uyarılar

- Kontrol hanesi Kuzey Amerika pazarı (ABD/Kanada) için üretilen araçlarda zorunludur; diğer üreticilerde 9. konum başka anlam taşıyabilir. Bu yüzden `check` işareti VIN'in sahte ya da hatalı olduğu anlamına gelmez; yalnız 49 CFR 565 hesabına uymadığını söyler. `ok` da aracın gerçekliğini kanıtlamaz.
- Model yılı kodu 30 yılda bir döner; 7. konum kuralı uymayan (ör. Kuzey Amerika dışı ya da ağır vasıta) VIN'lerde çözülen yıl 30 yıl kaymış olabilir.
- Kapsam dışı: üretici kodu (WMI, 1–3. konumlar) çözümü, ülke/bölge kodu, araç tanım bölümü (4–8), fabrika kodu, seri numarası çözümü ve ağır vasıta (10.000 lb üstü) model yılı kuralı.

## Çıkış

- Girdi sütunları, sırası ve bütün hücreleri değişmeden kalır; satır sırası korunur. Yeni sütunlar en sona, bu sırayla: `status_column`, `check_column`, `model_year_column`.
- `status` değerleri tam olarak `ok`, `check`, `format` (küçük harf). `check` değeri tek karakter `0`–`9` ya da `X`, ya da `""`. `model_year` 4 haneli yıl ya da `""`.
- Satırlar birbirinden bağımsızdır; aynı VIN'in birden çok satırda bulunması (yinelenen VIN) denetlenmez, her satır ayrı işaretlenir.
- Adı geçmeyen sütunlar denetlenmez.
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır.
- Başarı satırı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Ortak kurallar

- Ortak tablo: sütun adları boş olmayan, benzersiz dizgilerdir; her satır başlık genişliğindedir, her hücre dizgidir.
- Hesap tam sayı aritmetiğidir; kayan nokta yok. Karakter sınıfları yerel ayardan bağımsız, yalnız ASCII aralıklarıyla tanımlıdır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Kontrol hanesi hesabı, `1ABCD23EXFG123456`: değerler 1, 1, 2, 3, 4, 2, 3, 5, 7, 6, 7, 1, 2, 3, 4, 5, 6; çarpımlar 8, 7, 12, 15, 16, 6, 6, 50, 0, 54, 56, 7, 12, 15, 16, 15, 12; toplam 307; 307 mod 11 = 10 → `X`; 9. konum `X` → `ok`. 10. konum `F` (k = 5), 7. konum `3` rakam → 1985.

Diğerleri: `2XYZW4K70NA000123` toplam 337, mod 11 = 7, 9. konum `0` → `check`, hane `7`; 7. konum `K` harf, 10. konum `N` (k = 12) → 2022. `JT2AE91A0M3045678` toplam 275, mod 11 = 0 → `ok`, hane `0`; 7. konum `1`, 10. konum `M` (k = 11) → 1991. `3ZZZZZZZZUZ999999` toplam 708, mod 11 = 4, 9. konum `Z` → `check`, hane `4`; 10. konum `U` → yıl boş.

Örnek 1

Girdi:
```json
{"table":{"columns":["stok","vin","renk"],"rows":[["S1","1ABCD23EXFG123456","beyaz"],["S2","2XYZW4K70NA000123",""],["S3","JT2AE91A0M3045678","gri"],["S4","3ZZZZZZZZUZ999999","siyah"]]},"vin_column":"vin","status_column":"durum","check_column":"kontrol","model_year_column":"model_yili"}
```
Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["stok","vin","renk","durum","kontrol","model_yili"],"rows":[["S1","1ABCD23EXFG123456","beyaz","ok","X","1985"],["S2","2XYZW4K70NA000123","","check","7","2022"],["S3","JT2AE91A0M3045678","gri","ok","0","1991"],["S4","3ZZZZZZZZUZ999999","siyah","check","4",""]]}}}
```

Örnek 2 — biçim hataları girdiyi geçersiz yapmaz.

Girdi:
```json
{"table":{"columns":["vin"],"rows":[["1abcd23exfg123456"],["1IBCD23EXFG123456"],["1ABCD23EXFG12345"],[""],[" 1ABCD23EXFG123456"]]},"vin_column":"vin","status_column":"durum","check_column":"kontrol","model_year_column":"model_yili"}
```
Hesap: küçük harf; `I` içeriyor; 16 karakter; boş; baştaki boşlukla 18 karakter — hepsi `format`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["vin","durum","kontrol","model_yili"],"rows":[["1abcd23exfg123456","format","",""],["1IBCD23EXFG123456","format","",""],["1ABCD23EXFG12345","format","",""],["","format","",""],[" 1ABCD23EXFG123456","format","",""]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `vin_column` tabloda yok; `status_column` tabloda zaten var; `check_column` ile `model_year_column` aynı ad; yeni sütun adı `""`; eksik alan (ör. `model_year_column` yok); fazla alan (ör. `"decode_wmi":true`); satır başlıktan kısa.
