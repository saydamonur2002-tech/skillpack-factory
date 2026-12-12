# carton-blank-size 0.1.0 sözleşmesi

Görev: her satırda FEFCO 0201 tipi düzenli oluklu kutunun (RSC) iç ölçülerinden ve verilen kalınlık paylarından açınım uzunluğunu, açınım genişliğini ve karton alanını (m²) hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: RSC'nin genel geometrik tanımı: dört gövde paneli (uzunluk, genişlik, uzunluk, genişlik) tek sırada ve ucunda bir yapıştırma kanadı; her gövde panelinin üstünde ve altında birer kapak; bütün kapakların derinliği kutu genişliğinin yarısıdır, böylece dış kapaklar ortada birleşir. FEFCO kodu yalnız tip adı olarak anılır; FEFCO kod kataloğundan ölçü, tablo ya da çizim alınmamıştır. Bu sözleşme için doğrulanmış bir kamu malı belge (ör. bir USDA Forest Products Laboratory yayını) gösterilmemiştir. Kalınlık payları ve yapıştırma kanadı beceriye gömülmez; girdidir.

Girdi: `{"table": ortak tablo, "length_column": ad, "width_column": ad, "height_column": ad, "quantity_column": ad, "glue_flap": ondalık metin, "length_allowance": ondalık metin, "width_allowance": ondalık metin, "height_allowance": ondalık metin, "decimals": 0–8 tam sayı}`; `quantity_column` isteğe bağlıdır (ya hiç yazılmaz ya JSON dizgisi ad verir; `null` geçersiz), diğerleri zorunludur, başka alan yok. Sütun adı alanları JSON dizgisidir ve verilen sütun adları birbirinden farklıdır. Sabitler JSON dizgisi olarak ondalık metindir (`35` JSON sayısı geçersiz, `"35"` geçerli).

- Bir satır = bir kutu. Birim mm (alan çıkışı m²); birim dönüşümü yoktur. Anahtar sütunu yoktur: aynı değerli satırlar ayrı ayrı hesaplanır, yinelenen satır hata değildir.
- Anlamlar: iç uzunluk L, iç genişlik W, iç yükseklik H; yapıştırma kanadı G; uzunluk payı aL, genişlik payı aW, yükseklik payı aH (karton kalınlığından doğan, iç ölçüden kesim/bigi ölçüsüne geçiş payları; bir panel başına bir kez); adet Q.
- Değer koşulları: L, W, H > 0 ve L ≥ W (açıklığın uzun kenarı uzunluktur; W > L geçersizdir, L = W geçerlidir). G, aL, aW, aH ≥ 0. `quantity_column` verilmişse Q hücresi tam sayı değerli ondalık metindir (`100.0` 100 sayılır, `2.5` geçersiz) ve Q ≥ 1; verilmemişse Q = 1. Sabitler ve `decimals` satır olmasa da doğrulanır.
- Payların bağlanması: her uzunluk paneli L + aL, her genişlik paneli W + aW, gövde yüksekliği H + aH; her kapağın derinliği (W + aW)/2.
  - `blank_length` = 2·(L + aL) + 2·(W + aW) + G (aL iki kez, aW iki kez, G bir kez).
  - `blank_width` = (H + aH) + 2·((W + aW)/2) = H + aH + W + aW (aH bir kez, aW bir kez; iki kapak toplamı W + aW).
  - `area_m2` = `blank_length` · `blank_width` · Q / 10⁶ (kesim fire payı, birleşme kesiği, oluk yönü ve tabaka yerleşimi hesaba katılmaz).
- Hesap kesindir (Fraction ya da kesin Decimal; kayan nokta yok). `blank_length` ve `blank_width` toplamdır, yuvarlanmaz ve en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `1447.50`→`1447.5`, `1000.0`→`1000`). `area_m2` kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.325`→`0.33`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır oluşmaz.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- Yazılan herhangi bir sayı 32 tam basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri aynen, satır sırası aynen; sonuna sırasıyla `blank_length`, `blank_width`, `area_m2` eklenir. Bu üç addan biri girdi tablosunda varsa girdi geçersizdir.
- Satırsız tablo: yalnız üç sütun adı eklenir, satırsız sonuç.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: büyük/küçük harf duyarlı, kırpma yok (yalnız boşluktan oluşan ad tabloda varsa geçerli bir addır).
- Adı geçen sütunların her hücresi ve dört sabit ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ile eşleşir (nokta ayraç; `-0` sıfırdır; boş hücre, boşluk, `+`, virgül, üs gösterimi geçersizdir). Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yok).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Pay değerleri yalnız örnektir; beceri bir karton kalitesi için pay tablosu taşımaz.

Örnek 1 (`quantity_column` verilmiş, `decimals` 2): `{"table":{"columns":["kod","L","W","H","adet"],"rows":[["K1","400","300","250","100"],["K2","500","400","300","1"]]},"length_column":"L","width_column":"W","height_column":"H","quantity_column":"adet","glue_flap":"35","length_allowance":"3","width_allowance":"3","height_allowance":"6","decimals":2}`

- K1: uzunluk = 2·403 + 2·303 + 35 = 1447; genişlik = 256 + 303 = 559; alan = 1447·559·100/10⁶ = 80 887 300/10⁶ = 80.8873 → `80.89`.
- K2: uzunluk = 2·503 + 2·403 + 35 = 1847; genişlik = 306 + 403 = 709; alan = 1847·709·1/10⁶ = 1.309523 → `1.31`.

Çıktı `{"ok":true,"result":{"table":{"columns":["kod","L","W","H","adet","blank_length","blank_width","area_m2"],"rows":[["K1","400","300","250","100","1447","559","80.89"],["K2","500","400","300","1","1847","709","1.31"]]}}}`, çıkış 0.

Örnek 2 (`quantity_column` yok, Q = 1; kesirli ölçü; tam yarı): `{"table":{"columns":["kod","L","W","H"],"rows":[["K3","374.5","125","199"]]},"length_column":"L","width_column":"W","height_column":"H","glue_flap":"0","length_allowance":"0.5","width_allowance":"0","height_allowance":"1","decimals":2}`

- K3: uzunluk = 2·(374.5 + 0.5) + 2·(125 + 0) + 0 = 750.0 + 250 = 1000 → `1000`; genişlik = (199 + 1) + (125 + 0) = 325; alan = 1000·325/10⁶ = 0.325 → `half_up` → `0.33`.

Çıktı `{"ok":true,"result":{"table":{"columns":["kod","L","W","H","blank_length","blank_width","area_m2"],"rows":[["K3","374.5","125","199","1000","325","0.33"]]}}}`, çıkış 0. Aynı girdi `decimals` 0 ile `area_m2` `0` verir; `decimals` 4 ile `0.3250`.

Geçersiz örnekler (her biri çıkış 2, INVALID_INPUT): K1'de `W` `"450"` (W > L); `adet` `"0"` ya da `"1.5"`; `H` `"0"`; `"glue_flap": 35` (JSON sayısı); `"length_allowance": "-1"`; `"decimals": 9`; `"quantity_column": null`; tabloda `area_m2` adlı sütun bulunması.
