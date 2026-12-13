# cbam-embedded-emissions 0.1.0 sözleşmesi

Görev: her satırda bir ürünün (üretim sürecinin) doğrudan ve dolaylı emisyonu, üretim miktarı ve isteğe bağlı öncül malzemelerinden özgül gömülü emisyonu (SEE) doğrudan, dolaylı ve toplam olarak hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: Avrupa Birliği Tüzüğü (AB) 2023/956 (SKDM/CBAM) Ek IV'teki özgül gömülü emisyon tanımı ve Uygulama Tüzüğü (AB) 2023/1773 Ek III'teki basit ve karmaşık mallar için SEE formülleri (AB belgeleri Komisyon Kararı 2011/833/AB ile yeniden kullanılabilir). Metin ve tablo kopyalanmaz, kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır.

Kapsam dışı: AB varsayılan değerleri (default values) gömülü DEĞİLDİR; öncül SEE değerleri kullanıcıdan (gerçek ya da kendi seçtiği varsayılan değer olarak) tabloda gelir. Tesis emisyonlarının üretim süreçlerine atanması (ayrılabilir/atanmış emisyon hesabı), ölçülebilir ısı akışları, atık gazlar, elektrik ihracatı düzeltmesi, menşe ülkede ödenen karbon fiyatının düşümü, birim dönüşümü ve raporlama dönemine toplama yapılmaz. Satırdaki doğrudan ve dolaylı emisyon, o sürece zaten atanmış değerlerdir.

Girdi: `{"table": ortak tablo, "direct_column": ad, "indirect_column": ad, "production_column": ad, "precursors": [{"mass_column": ad, "see_direct_column": ad, "see_indirect_column": ad}, ...], "decimals": 0–8 tam sayı}`; başka alan yok. `precursors` isteğe bağlıdır; yoksa boş liste (`[]`) ile aynıdır. Diğer dört alan zorunludur. `precursors` 0–20 öğelik dizidir; her öğe tam olarak bu üç alanı taşıyan nesnedir (eksik ya da fazla alan geçersiz).

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna sabit adlı `see_direct`, `see_indirect`, `see_total` sütunları (bu sırayla) eklenmiş olarak.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`Uretim` ≠ `uretim`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır.
- İstekte adı geçen bütün sütun adları (`direct_column`, `indirect_column`, `production_column` ve her öncülün üç sütunu; toplam 3 + 3k ad) birbirinden farklıdır ve hepsi tabloda bulunur. Aynı öncül sütununu iki öğede kullanmak (ör. iki öncülün aynı kütle sütunu) geçersizdir.
- `see_direct`, `see_indirect` ya da `see_total` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `SEE_total` sorun değildir).
- Adı geçen bütün hücreler ondalık metindir: desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs gösterimi, virgül, baştaki/sondaki boşluk geçersizdir; `-0` sıfırdır.
- Değer aralıkları: doğrudan emisyon ≥ 0, dolaylı emisyon ≥ 0, üretim miktarı > 0, öncül kütlesi ≥ 0, öncül doğrudan SEE ≥ 0, öncül dolaylı SEE ≥ 0. Negatif değer ve üretim 0 geçersizdir.
- Boş hücre (`""`) ya da yalnız boşluklu hücre, adı geçen sütunlarda geçersizdir. Bir ürün bir öncülü kullanmıyorsa kütle hücresine `0` yazılır (o öncülün SEE hücreleri yine geçerli ondalık metin olmalıdır, ör. `0`). Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- Birimler: emisyonlar tCO2e, üretim miktarı ve öncül kütlesi ton (t), SEE tCO2e/t. Beceri birimi denetlemez ve dönüştürmez; sonuç girdiyle tutarlı birimdedir (emisyon birimi / miktar birimi).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır; `precursors` yapısı ve sütun adları da satır olmasa da doğrulanır.
- Satırsız tablo: yalnız üç sütun adı eklenir, satır yoktur. Satır sırası korunur. Ürün anahtarı yoktur: aynı ürün adının ya da aynı satırın yinelenmesi serbesttir, her satır bağımsız hesaplanır, birleştirme yapılmaz.

## Hesap

Her satır için, öncüller i = 1..k (k = `precursors` öğe sayısı), Mᵢ kütle, SEEᵢ,d ve SEEᵢ,i öncülün doğrudan ve dolaylı SEE'si, AL üretim miktarı:

- `see_direct` = (doğrudan emisyon + Σ Mᵢ · SEEᵢ,d) / AL
- `see_indirect` = (dolaylı emisyon + Σ Mᵢ · SEEᵢ,i) / AL
- `see_total` = `see_direct` + `see_indirect` (kesin değerlerin toplamı)
- k = 0 iken toplamlar 0'dır: `see_direct` = doğrudan / AL, `see_indirect` = dolaylı / AL (basit mal).

Sayısal kesinlik ve yuvarlama:

- Bütün hesap kesin kesirle (Fraction ya da tam doğru Decimal) yapılır; kayan nokta yoktur. Yuvarlama yalnız yazımda, her çıkış değeri için bir kez yapılır.
- Her değer kesin değerinden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.5725` → `0.573`). `see_total`, yuvarlanmış `see_direct` ile `see_indirect`'in toplamı DEĞİL, kesin toplamın yuvarlanmışıdır; ikisi farklı çıkabilir (Örnek 1 satır 2, Örnek 3 satır 2).
- Değer her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (değerler ≥ 0).
- Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa (ör. çok küçük üretim miktarı) girdi geçersizdir.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (bir öncüllü karmaşık mal, `decimals` 4):

Girdi: `{"table":{"columns":["urun","dogrudan","dolayli","uretim","kutle","see_d","see_i"],"rows":[["Çelik boru","1000","200","500","400","1.5","0.25"],["Vida","12.5","3","7","2.2","1.85","0.34"]]},"direct_column":"dogrudan","indirect_column":"dolayli","production_column":"uretim","precursors":[{"mass_column":"kutle","see_direct_column":"see_d","see_indirect_column":"see_i"}],"decimals":4}`

Satır 1: see_direct = (1000 + 400·1.5)/500 = 1600/500 = 3.2; see_indirect = (200 + 400·0.25)/500 = 300/500 = 0.6; see_total = 3.8.
Satır 2: see_direct = (12.5 + 2.2·1.85)/7 = 16.57/7 = 2.36714285…; see_indirect = (3 + 2.2·0.34)/7 = 3.748/7 = 0.53542857…; see_total = 20.318/7 = 2.90257142… → `2.9026` (yuvarlanmışların toplamı 2.3671 + 0.5354 = 2.9025 olurdu).

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","dogrudan","dolayli","uretim","kutle","see_d","see_i","see_direct","see_indirect","see_total"],"rows":[["Çelik boru","1000","200","500","400","1.5","0.25","3.2000","0.6000","3.8000"],["Vida","12.5","3","7","2.2","1.85","0.34","2.3671","0.5354","2.9026"]]}}}`

Örnek 2 (öncülsüz basit mal, `precursors` alanı yok, `decimals` 2):

Girdi: `{"table":{"columns":["kod","d","i","q"],"rows":[["A","1","1","3"],["B","1","0","8"],["C","-0","0","5"]]},"direct_column":"d","indirect_column":"i","production_column":"q","decimals":2}`

A: 1/3 = 0.333… → `0.33`, 1/3 → `0.33`, 2/3 = 0.666… → `0.67`. B: 1/8 = 0.125 → `0.13` (tam yarı, yukarı), 0 → `0.00`, 0.125 → `0.13`. C: hepsi 0 → `0.00` (negatif sıfır yazılmaz).

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","d","i","q","see_direct","see_indirect","see_total"],"rows":[["A","1","1","3","0.33","0.33","0.67"],["B","1","0","8","0.13","0.00","0.13"],["C","-0","0","5","0.00","0.00","0.00"]]}}}`

Örnek 3 (iki öncül, birinde kütle 0, `decimals` 3):

Girdi: `{"table":{"columns":["urun","D","I","AL","m1","d1","i1","m2","d2","i2"],"rows":[["P1","2400","350.5","1200","800","1.9","0.4","0","2.5","0.6"],["P2","2400","350.5","1200","800","1.9","0.4","150","0.37","0.11"]]},"direct_column":"D","indirect_column":"I","production_column":"AL","precursors":[{"mass_column":"m1","see_direct_column":"d1","see_indirect_column":"i1"},{"mass_column":"m2","see_direct_column":"d2","see_indirect_column":"i2"}],"decimals":3}`

P1: see_direct = (2400 + 1520 + 0)/1200 = 3.26666… → `3.267`; see_indirect = (350.5 + 320 + 0)/1200 = 0.55875 → `0.559`; see_total = 4590.5/1200 = 3.82541… → `3.825`.
P2: see_direct = (2400 + 1520 + 55.5)/1200 = 3.31291… → `3.313`; see_indirect = (350.5 + 320 + 16.5)/1200 = 0.5725 → `0.573` (tam yarı, yukarı); see_total = 4662.5/1200 = 3.88541… → `3.885` (yuvarlanmışların toplamı 3.886 olurdu).

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","D","I","AL","m1","d1","i1","m2","d2","i2","see_direct","see_indirect","see_total"],"rows":[["P1","2400","350.5","1200","800","1.9","0.4","0","2.5","0.6","3.267","0.559","3.825"],["P2","2400","350.5","1200","800","1.9","0.4","150","0.37","0.11","3.313","0.573","3.885"]]}}}`

Örnek 4 (geçersiz): üretim `"0"`, doğrudan emisyon `"-1"`, öncül kütlesi `""`, `"1,5"`, `" 12"`, tabloda zaten `see_total` sütunu, iki öncülde aynı `mass_column`, `direct_column` ile `indirect_column` aynı ad, öncül nesnesinde `see_indirect_column` eksik ya da fazladan alan, 21 öğeli `precursors`, `decimals` `9`, doğrudan `"99999999999999999999999999999999"` ve üretim `"0.00000001"` (sonuç 32 tam basamağı aşar) → her biri INVALID_INPUT, çıkış 2.
