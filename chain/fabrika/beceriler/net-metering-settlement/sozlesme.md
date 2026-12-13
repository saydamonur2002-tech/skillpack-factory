# net-metering-settlement 0.1.0 sözleşmesi

Görev: her satırda (dönemde) üretim ve tüketimden öz tüketimi, şebekeye verilen ve şebekeden alınan enerjiyi ve net tüketimi, birim fiyatlar verilmişse ödenecek ve alacak tutarlarını hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: net ölçüm (net metering) tanımı, 16 U.S.C. 2621(d)(11) (ABD 2005 Enerji Politikası Yasası §1251 ile PURPA §111(d)'ye eklenen hüküm; ABD federal mevzuatı kamu malıdır): tüketicinin yerinde ürettiği ve şebekeye verdiği enerji, uygulanan faturalama dönemi içinde şebekeden aldığı enerjiye mahsup edilir.

Girdi: `{"table": ortak tablo, "production_column": ad, "consumption_column": ad, "import_price": ondalık metin, "export_price": ondalık metin, "decimals": 0–8 tam sayı}`; `table`, `production_column`, `consumption_column` ve `decimals` zorunlu, `import_price` ve `export_price` isteğe bağlı ve birbirinden bağımsızdır (biri, ikisi ya da hiçbiri verilebilir); başka alan yok; iki sütun adı birbirinden farklıdır.

- Mahsuplaşma yalnız satır içinde yapılır: bir satır bir mahsuplaşma dönemidir (saat, gün, ay; dönemi kullanıcı seçer). Dönemler arası devir, birikmiş kredi, yıllık kapanış ya da satırlar arası herhangi bir hesap yoktur; her satır yalnız kendi P ve C değerinden hesaplanır.
- Gerçek bir ülkenin mevzuat oranı, tarifesi, vergi ya da fon payı gömülü değildir. Fiyatlar kullanıcıdan gelir; satış fiyatı alış fiyatından farklı olabilir (tam mahsup isteyen kullanıcı ikisine aynı değeri verir).
- Birimler: P (üretim) ve C (tüketim) kWh; fiyatlar para birimi/kWh; tutarlar fiyatın para birimindedir. Birim ya da para dönüşümü yoktur.
- Değer koşulları: her satırda P ve C ondalık metin ve ≥ 0. Verilen fiyat ondalık metin (JSON dizgisi; JSON sayısı, `null` geçersiz) ve ≥ 0; satır olmasa da doğrulanır.
- Hesap (kesin; ara yuvarlama yok, kayan nokta yok):
  - `self_consumption` = min(P, C)
  - `grid_export` = max(0, P − C)
  - `grid_import` = max(0, C − P)
  - `net_consumption` = C − P (negatifse dönem net üreticidir)
  - `import_cost` = kesin `grid_import` · `import_price` (yalnız `import_price` verilmişse)
  - `export_credit` = kesin `grid_export` · `export_price` (yalnız `export_price` verilmişse)
- Tutarlar kesin (yuvarlanmamış) enerjiden hesaplanır, yuvarlanmış hücreden değil.
- Yazım: her yeni hücre kendi kesin değerinden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `199.375`→`199.38`, `-0.5`, `decimals` 0 → `-1`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Negatif sıfır yazılmaz (`-0.4`, `decimals` 0 → `0`). Her sütun ayrı yuvarlandığı için yuvarlanmış hücrelerde `self_consumption` + `grid_export` = P eşitliği bozulabilir; bu beklenen davranıştır.
- Çıkış sütunları (bu sırayla en sona eklenir): `self_consumption`, `grid_export`, `grid_import`, `net_consumption`, ardından verilmişse `import_cost`, ardından verilmişse `export_credit`. Fiyat verilmemişse ilgili sütun hiç eklenmez (boş sütun da yazılmaz).
- Yazılan bir hücre desenin tam basamak sınırını (32) aşarsa (yuvarlamadan doğan elde dahil) bütün girdi INVALID_INPUT olur.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Satırlar birbirinden bağımsızdır; anahtar ya da gruplama yoktur, aynı dönem etiketi birden çok satırda geçse de her satır ayrı hesaplanır ve birleştirilmez. Toplam gerekirse zincirde `table-group-sum` kullanılır.
- Çıktı `{"ok":true,"result":{"table":{"columns":[...], "rows":[...]}}}`: girdi tablosunun bütün sütunları aynı sırada ve aynı içerikle, ardından yeni sütunlar; satır sırası değişmez.
- Satırsız tablo: yalnız yeni sütun adları (verilen fiyatlara göre 4, 5 ya da 6) eklenir (`rows` boş dizi).
- Yeni sütun adlarından eklenecek olanlar girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir; harf duyarlıdır. Eklenmeyecek bir adın (ör. `import_price` verilmemişken `import_cost`) tabloda bulunması sorun değildir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Ortak tablo: `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz dizgiler (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON dizgisidir.
- Yalnız adı geçen iki sütunun hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir dizgi) denetlenmez ve aynen kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem fiyatlar buna uyar. Boş hücre `""`, baştaki ya da sondaki boşluk, `+` işareti, `.5` ya da `5.` biçimi, üs gösterimi ve virgül ayraç desene uymaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Belirlenimli: aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (iki fiyat da verilmiş, `decimals` 2):

```json
{"table":{"columns":["donem","uretim","tuketim"],"rows":[["2026-06","120","80"],["2026-12","50.5","130.25"]]},"production_column":"uretim","consumption_column":"tuketim","import_price":"2.5","export_price":"1.25","decimals":2}
```

- 2026-06: öz tüketim min(120, 80) = 80; verilen 120 − 80 = 40; alınan 0; net 80 − 120 = −40; ödenecek 0 · 2.5 = 0; alacak 40 · 1.25 = 50.
- 2026-12: öz tüketim 50.5; verilen 0; alınan 130.25 − 50.5 = 79.75; net 79.75; ödenecek 79.75 · 2.5 = 199.375 → `199.38`; alacak 0.

```json
{"ok":true,"result":{"table":{"columns":["donem","uretim","tuketim","self_consumption","grid_export","grid_import","net_consumption","import_cost","export_credit"],"rows":[["2026-06","120","80","80.00","40.00","0.00","-40.00","0.00","50.00"],["2026-12","50.5","130.25","50.50","0.00","79.75","79.75","199.38","0.00"]]}}}
```

Örnek 2 (fiyat yok, `decimals` 0; tam yarı ve negatif sıfır):

```json
{"table":{"columns":["saat","p","c"],"rows":[["10","10.5","10"],["11","10.4","10"],["12","7","7.5"]]},"production_column":"p","consumption_column":"c","decimals":0}
```

- saat 10: öz tüketim 10 → `10`; verilen 0.5 → tam yarı, `half_up` → `1` (`half_even` olsaydı `0`); alınan `0`; net −0.5 → `-1`.
- saat 11: öz tüketim `10`; verilen 0.4 → `0`; alınan `0`; net −0.4 → yuvarlanınca sıfır → `0` (`-0` yazılmaz).
- saat 12: öz tüketim `7`; verilen `0`; alınan 0.5 → `1`; net 0.5 → `1`.

```json
{"ok":true,"result":{"table":{"columns":["saat","p","c","self_consumption","grid_export","grid_import","net_consumption"],"rows":[["10","10.5","10","10","1","0","-1"],["11","10.4","10","10","0","0","0"],["12","7","7.5","7","0","1","1"]]}}}
```

Örnek 3 (geçersiz): Örnek 2'de bir `p` hücresi `"-1"` (P < 0) ya da `""` (boş hücre) olursa, ya da `"export_price":"-0.1"` veya `"export_price":1.25` (JSON sayısı) verilirse sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
