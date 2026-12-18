# uic-wagon-check-digit 0.1.0 sözleşmesi

Görev: her satırda 12 haneli UIC demiryolu aracı (vagon) numarasının 12. hanesinin, ilk 11 haneden ağırlıklı (2-1) rakam toplamıyla hesaplanan kontrol hanesine eşit olup olmadığını doğrular ve iki yeni sütunu en sona ekler. Kaynak: genel bilinen mod 10 ağırlıklı rakam toplamı yöntemi (H. P. Luhn, ABD patenti 2,950,048, 1960; süresi dolmuş, kamuya açık); yöntem kendi sözlerimizle yazılmıştır, UIC broşürlerinden metin ya da tablo alınmaz.

Girdi: `{"table": ortak tablo, "number_column": ad, "digits_column": ad, "valid_column": ad}`; hepsi zorunlu; başka alan yok.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, `true`/`false` geçersiz; numara hücresi de metin olmalıdır, JSON sayısı `318066512340` geçersizdir).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad alanı boş olmayan JSON metnidir; yalnız boşluktan oluşan ad boş sayılmaz, birebir kullanılır.
- `number_column` tabloda vardır. `digits_column` ve `valid_column` tabloda yoktur ve birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez ve aynen korunur.

Hücre biçimi (veri doğrulama, satır hatası değil):

- Geçerli biçim: ASCII rakam gruplarının aralarında tek bir boşluk (U+0020) ya da tek bir tire (`-`) ile ayrılmasıdır, yani hücre `^[0-9]+([ -][0-9]+)*$` desenine uyar; boşluklar ve tireler atıldığında tam 12 rakam kalmalıdır. Grup uzunlukları serbesttir; boşluk ve tire karışık kullanılabilir (`"31 80 6651 234-0"`, `"318066512340"`, `"31-80-6651-2340"` geçerli biçimdir).
- Başka her hücre biçimsizdir: boş hücre `""`, baştaki ya da sondaki boşluk/tire, art arda iki ayırıcı, sekme ya da başka boşluk karakteri, nokta, harf, ASCII dışı rakam (ör. Arap-Hint rakamları) ve 12'den az ya da çok rakam. Biçimsiz hücre girdiyi geçersiz yapmaz: o satırda `digits_column` `""`, `valid_column` `"false"` yazılır.
- Yinelenen numara serbesttir; her satır bağımsız değerlendirilir.

Hesap (yalnız tam sayı aritmetiği):

- Rakamlar d1 … d12 (soldan sağa). d1 … d11 sırasıyla 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ağırlıklarıyla çarpılır. Her çarpımın rakamları toplanır (14 → 1 + 4 = 5; tek basamaklı çarpım kendisidir) ve bu rakam toplamları toplanarak S bulunur.
- Kontrol hanesi k = (10 − (S mod 10)) mod 10. k = d12 ise `valid_column` `"true"`, değilse `"false"` (küçük harf metin).
- Biçimi geçerli hücrede `digits_column` 12 rakamı ayırıcısız bitişik yazar (kontrol hanesi tutmasa da).
- Numaranın gerçekten tahsisli olup olmadığı denetlenmez.

Çıkış: girdi sütunları ve satır sırası aynen korunur; yeni sütunlar en sona `digits_column`, `valid_column` sırasıyla eklenir. Satırsız tablo: yalnız iki sütun adı eklenir.

Kapsam dışı: ülke kodu, araç tipi/kullanım kodu, teknik özellik haneleri, seri numarası ve araç sahibi/tutucu işaretinin anlamlandırılması. Beceri yalnız kontrol hanesi aritmetiğini doğrular; işletme onayı, güvenlik kararı ya da hukuki görüş vermez.

Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnek 1

Girdi:

```json
{"table":{"columns":["arac","numara"],"rows":[["V1","31 80 6651 234-0"],["V2","318066512345"],["V3","21 52 2474 008-8"],["V4",""],["V5"," 318066512340"],["V6","31  80 6651 234-0"],["V7","3180665123401"]]},"number_column":"numara","digits_column":"rakamlar","valid_column":"gecerli"}
```

Elle hesap: V1 ve V2'nin ilk 11 hanesi 3 1 8 0 6 6 5 1 2 3 4; çarpımlar 6, 1, 16, 0, 12, 6, 10, 1, 4, 3, 8; rakam toplamları 6 + 1 + 7 + 0 + 3 + 6 + 1 + 1 + 4 + 3 + 8 = 40; k = (10 − 0) mod 10 = 0. V1'in 12. hanesi 0 → `true`; V2'nin 12. hanesi 5 → `false` (biçim geçerli, rakamlar yazılır). V3: 2 1 5 2 2 4 7 4 0 0 8 → çarpımlar 4, 1, 10, 2, 4, 4, 14, 4, 0, 0, 16 → 4 + 1 + 1 + 2 + 4 + 4 + 5 + 4 + 0 + 0 + 7 = 32; k = (10 − 2) mod 10 = 8 = d12 → `true`. V4 boş, V5 baştaki boşluk, V6 art arda iki boşluk, V7 13 rakam: biçimsiz → `""`, `false`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["arac","numara","rakamlar","gecerli"],"rows":[["V1","31 80 6651 234-0","318066512340","true"],["V2","318066512345","318066512345","false"],["V3","21 52 2474 008-8","215224740088","true"],["V4","","","false"],["V5"," 318066512340","","false"],["V6","31  80 6651 234-0","","false"],["V7","3180665123401","","false"]]}}}
```

## Örnek 2 (tireli gruplar, satırsız tablo)

Girdi `{"table":{"columns":["no"],"rows":[["31-80-6651-2340"]]},"number_column":"no","digits_column":"d","valid_column":"v"}` → `{"ok":true,"result":{"table":{"columns":["no","d","v"],"rows":[["31-80-6651-2340","318066512340","true"]]}}}`.

Aynı istek tablo `{"columns":["no"],"rows":[]}` ile → `{"ok":true,"result":{"table":{"columns":["no","d","v"],"rows":[]}}}`.

## Geçersiz girdi

Aşağıdakilerin her biri INVALID_INPUT verir: zorunlu alan eksik, fazladan alan, yanlış JSON tipi; `number_column` tabloda yok; `digits_column` ya da `valid_column` tabloda var; `digits_column` ile `valid_column` aynı; tablo başlığı ya da satır genişliği kurala uymuyor; metin olmayan hücre. Biçimsiz numara hücresi INVALID_INPUT değildir (yukarıya bkz.).

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
