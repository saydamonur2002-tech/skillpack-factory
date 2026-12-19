# solar-position 0.1.0 sözleşmesi

Görev: her satırda UTC tarih-saat, enlem ve boylamdan güneşin yükseklik ve azimut açısını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: NOAA Global Monitoring Laboratory, "General Solar Position Calculations" (ABD hükümeti belgesi, kamu malı): kesirli yıl γ, zaman denklemi ve sapma için Spencer (1971) serileri, saat açısı, yükseklik ve azimut. Kod alınmaz; yalnız aşağıdaki tanım ve formüller uygulanır. Atmosferik kırılma düzeltmesi YOKTUR: yazılan yükseklik geometrik (gerçek) yüksekliktir, gözlenen yükseklik değildir.

Girdi: `{"table": ortak tablo, "datetime_column": ad, "latitude_column": ad, "longitude_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; dört alan da zorunlu; üç sütun adı birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `elevation` ve `azimuth` sütunları (bu sırayla) eklenmiş olarak.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`Lat` ≠ `lat`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen üç sütun tabloda olmalıdır.
- `elevation` ya da `azimuth` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `Elevation` sorun değildir).
- Tarih-saat hücresi tam olarak `YYYY-MM-DD HH:MM` ya da `YYYY-MM-DD HH:MM:SS` biçimindedir: tarih ile saat arasında tek boşluk; başta/sonda boşluk, `T`, `Z`, saat dilimi eki, saniye kesri yoktur. Yıl `0001`–`9999`, geçerli Gregoryen takvim günü (proleptik; artık yıl: 4'e bölünen, 100'e bölünüp 400'e bölünmeyenler hariç; `2023-02-29` geçersiz, `2024-02-29` ve `2000-02-29` geçerli, `1900-02-29` geçersiz). Saat `00`–`23`, dakika ve saniye `00`–`59` (artık saniye `60` geçersiz; `24:00` geçersiz). Değer her zaman UTC'dir; saat dilimi ya da yaz saati dönüşümü yapılmaz.
- Enlem ve boylam hücreleri ondalık metindir (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır). Enlem −90 ≤ φ ≤ 90 (kuzey artı), boylam −180 ≤ λ ≤ 180 (doğu artı); uçlar dahildir.
- Boş hücre (`""`) ya da yalnız boşluklu hücre, adı geçen üç sütunda geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Satırsız tablo: yalnız iki sütun adı eklenir, satır yoktur. Satır sırası korunur; aynı tarih-saat ya da konumun yinelenmesi serbesttir (her satır bağımsız hesaplanır).

## Hesap

Her satır için (bütün açılar aksi yazılmadıkça radyan; π matematiksel sabittir):

1. `doy` yılın günü (1 Ocak = 1); `N` = 366 (artık yıl) ya da 365. Ondalık saat `hr = HH + MM/60 + SS/3600` (saniye yoksa SS = 0).
2. Kesirli yıl: `γ = (2π/N) · (doy − 1 + (hr − 12)/24)`.
3. Zaman denklemi (dakika): `eqtime = 229.18 · (0.000075 + 0.001868·cos γ − 0.032077·sin γ − 0.014615·cos 2γ − 0.040849·sin 2γ)`.
4. Sapma (radyan): `δ = 0.006918 − 0.399912·cos γ + 0.070257·sin γ − 0.006758·cos 2γ + 0.000907·sin 2γ − 0.002697·cos 3γ + 0.00148·sin 3γ`. Katsayılar yazıldığı gibi kesin ondalıktır.
5. Zaman kayması (dakika, saat dilimi 0): `time_offset = eqtime + 4·λ` (λ derece). Gerçek güneş zamanı (dakika): `tst = HH·60 + MM + SS/60 + time_offset`. Saat açısı (derece): `ha = tst/4 − 180`; 360'a indirgeme yapılmaz (trigonometrik işlevler periyodiktir). `H` = ha'nın radyanı.
6. φ enlemin radyanı. `s = sin φ · sin δ + cos φ · cos δ · cos H` (yükseklik sinüsü); yatay bileşenler `x = −sin H · cos δ` (doğu), `y = sin δ · cos φ − cos δ · sin φ · cos H` (kuzey).
7. Yükseklik `e = asin(s)` derece cinsinden, aralık [−90, 90]. Güneş ufkun altındaysa yükseklik EKSİ yazılır (kesilmez, 0'a çekilmez). Matematikte `s = sin e`, `√(x² + y²) = cos e` olduğundan `e = atan2(s, √(x²+y²))` eşdeğerdir; asin ±1 yakınında kötü koşulludur, yöntem seçimi serbesttir ama doğruluk koşulu (aşağıda) her yükseklikte sağlanır.
8. Azimut `A = atan2(x, y)` derece cinsinden, kuzeyden saat yönünde (doğu 90, güney 180, batı 270); negatifse 360 eklenir, aralık [0, 360). NOAA belgesindeki arccos biçimi çeyrek seçimini açık bırakır; bu sözleşme eşdeğer atan2 biçimini bağlar (sabah doğu yarısı, öğleden sonra batı yarısı).
9. Dönüşümler: derece → radyan `x·π/180`, radyan → derece `x·180/π`. π kaynağı: matematiksel π = 3.14159265358979323846264338327950288419716939937510582097494459…; uygulama π'yi en az 60 doğru anlamlı basamakla kendisi hesaplar (ör. Machin: π = 16·arctan(1/5) − 4·arctan(1/239)) ya da en az 60 basamaklı değişmez olarak gömer. Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.

Sınır davranışı:

- Tam kutup (φ = ±90): cos φ = 0 olur ve formüller olduğu gibi uygulanır; x ve y birlikte sıfır olamaz (|δ| < 0.41), azimut tanımlıdır. Bu azimut verilen boylamın meridyenine göre tanımlı yöndür (kuzey kutbunda `A = (ha + 180) mod 360`, güney kutbunda `A = (−ha) mod 360`); kutupta fiziksel "kuzey" anlamı taşımaz. Yükseklik kutupta ±δ'dır.
- cos(yükseklik) = 0 (güneş tam başucunda ya da ayakucunda; x = y = 0, atan2(0, 0) tanımsız): yüksekliğin 30 kesir basamaklı ara değeri (aşağıda) tam `90` ya da `-90` ise `azimuth` hücresi boş metin `""` olur; `elevation` yine yazılır (ör. `90.000`). Bu tek boş hücre durumudur.
- Boylam ±180 aynı meridyendir ve aynı sonucu verir; tarih değişmez (yalnız UTC kullanılır).

Sayısal kesinlik ve yuvarlama:

- Tanım: her çıkış değeri, bu sözleşmedeki formüllerin matematiksel (sonsuz kesinlikli) değeri v*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır.
- Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |v − v*| < 1e-40 olan bir v yaklaşığı bulunur (mutlak hata koşulu bağlayıcıdır; gerekirse daha çok basamak kullanılır). Seri yöntemi (Taylor, argüman indirgeme, atan serisi vb.) serbesttir.
- Yazım: v önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Bu iki adım, v* 30 basamaklı ızgarada bir değerse (tam yarı dahil) ya da hedef yarım noktalardan en az 1e-30 uzaktaysa half_up(v*)'ı verir; test vektörleri yalnız bu iki türden girdi kullanır.
- Yuvarlanmış azimut 360 ise `0` yazılır (ör. `decimals` 3: `359.9996` → `0.000`). Negatif sıfır yazılmaz (`-0.000` → `0.000`).
- Her değer tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Değerler her zaman |değer| ≤ 360 olduğundan 32 tam basamak sınırı aşılmaz.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış; ara değerler 10 kesir basamağına kısaltılmıştır)

Örnek 1 (öğleden sonra, kuzey yarımküre, `decimals` 3):

Girdi: `{"table":{"columns":["yer","zaman","enlem","boylam"],"rows":[["Ankara","2025-06-21 10:00","39.93","32.86"]]},"datetime_column":"zaman","latitude_column":"enlem","longitude_column":"boylam","decimals":3}`

Ara değerler: doy = 172, N = 365, hr = 10, γ = 2.9421947637, eqtime = −1.3099684980 dk, δ = 0.4093048508 rad (23.4514404858°), tst = 730.1300315020 dk, ha = 2.5325078755°, s = 0.9582388610, e = 73.3832192186°, A = 188.1491678295°.

Çıktı: `{"ok":true,"result":{"table":{"columns":["yer","zaman","enlem","boylam","elevation","azimuth"],"rows":[["Ankara","2025-06-21 10:00","39.93","32.86","73.383","188.149"]]}}}`

Örnek 2 (gece, güneş ufkun altında; eksi yükseklik; aynı tabloda ikinci satır kutup, artık yıl ve saniyeli zaman; `decimals` 3):

Girdi: `{"table":{"columns":["t","lat","lon"],"rows":[["2025-12-21 00:00","41.01","28.98"],["2024-03-20 12:00:30","90","0"]]},"datetime_column":"t","latitude_column":"lat","longitude_column":"lon","decimals":3}`

Satır 1: doy = 355, N = 365, γ = 6.0852219345, eqtime = 2.4029019154 dk, δ = −0.4086494099 rad (−23.4138864873°), ha = −150.4192745211°, e = −59.6501887468°, A = 63.7067889753°.
Satır 2: doy = 80, N = 366, hr = 12.0083333333…, γ = 1.3562126255, eqtime = −7.9243058040 dk, δ = −0.0026363644 rad (−0.1510525509°), ha = −1.8560764510°, e = δ = −0.1510525509°, A = ha + 180 = 178.1439235490°.

Çıktı: `{"ok":true,"result":{"table":{"columns":["t","lat","lon","elevation","azimuth"],"rows":[["2025-12-21 00:00","41.01","28.98","-59.650","63.707"],["2024-03-20 12:00:30","90","0","-0.151","178.144"]]}}}`

Örnek 3 (geçersiz): `"2025-06-21T10:00"`, `"2025-06-21 24:00"`, `"2023-02-29 12:00"`, enlem `"90.5"`, boylam `""`, `decimals` `9`, tabloda zaten `elevation` sütunu → her biri INVALID_INPUT, çıkış 2.
