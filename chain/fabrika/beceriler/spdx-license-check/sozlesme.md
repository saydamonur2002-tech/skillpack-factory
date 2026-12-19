# spdx-license-check 0.1.0 sözleşmesi

Görev: her satırdaki SPDX lisans ifadesini ayrıştırır, izin verilen lisans ve istisna kimlikleri listesine göre izinli, izinsiz ya da geçersiz olarak etiketler ve etiketi yeni sütun olarak en sona ekler. Kaynak: SPDX Specification 2.3, Annex D (SPDX License Expressions) sözdizimi ve öncelik tanımı (atıf bellekten, doğrulanmadı; belirtim metni ve lisans metinleri kopyalanmaz, kurallar kendi sözlerimizle yazılmıştır).

Girdi: `{"table": ortak tablo, "expression_column": ad, "allowed_licenses": [metin, ...], "allowed_exceptions": [metin, ...], "labels": {"allowed": metin, "denied": metin, "invalid": metin}, "output_column": ad, "normalized_column": ad}`; `allowed_exceptions` (yoksa boş liste sayılır) ve `normalized_column` isteğe bağlıdır, diğerleri zorunludur; başka alan yok; `labels` nesnesinde tam bu üç alan.

Not: Hiçbir çıktı hukuki lisans görüşü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.

Beceri lisans uyumluluğu kararı vermez; yalnız verilen listeye göre sözdizimsel bir denetimdir. Kimliklerin gerçek SPDX lisans listesinde bulunup bulunmadığı denetlenmez (gömülü liste yoktur); `Foo-1` gibi uydurma bir kimlik sözdizimce geçerlidir ve listede yoksa izinsizdir.

Sözcükleme (her ifade hücresi için):

- İzinli karakterler: ASCII harf ve rakam, `.`, `-`, `+`, `:`, `(`, `)` ve ayraç olarak yalnız boşluk (U+0020). Başka her karakter (sekme, satır sonu, U+00A0, `/`, `,`, ASCII dışı harf) ifadeyi geçersiz yapar.
- Boşluklar sözcükleri ayırır; baştaki, sondaki ve ardışık boşluklar yok sayılır. `(` ve `)` kendi başına sözcüktür, çevresinde boşluk gerekmez (`(MIT)`, `)AND` geçerli ayrımdır). Geri kalan en uzun `[A-Za-z0-9.+:-]` dizileri birer sözcüktür.
- Tam olarak `AND`, `OR`, `WITH` sözcükleri işleçtir. İşleçler büyük harf zorunludur (SPDX 2.3 D.2 işleçlerin harf duyarlı eşleşmesini ister); `and`, `or`, `with` işleç değildir, kimlik sözcüğü sayılır ve bu yüzden ifade genellikle sözdizimce bozulur (`MIT and Apache-2.0` geçersiz).
- Lisans terimi şu üç biçimden biridir (önekler ASCII harf duyarsız tanınır):
  - Kimlik: `^[A-Za-z0-9.-]+$`, isteğe bağlı olarak hemen bitişik tek `+` ile (`GPL-2.0+`; `MIT +` ya da `MIT++` geçersiz). `LicenseRef-` ya da `DocumentRef-` ile başlayan sözcük bu biçime girmez, aşağıdaki iki biçimden birine uymalıdır.
  - `LicenseRef-` ile başlayan kimlik: önekten sonra en az bir `[A-Za-z0-9.-]` karakteri gelir; sonuna `+` eklenemez (`LicenseRef-x+` geçersiz). Kabul edilir.
  - Belge başvurusu: `DocumentRef-<idstring>:LicenseRef-<idstring>`, iki idstring boş olmayan `[A-Za-z0-9.-]+`; `+` eklenemez. Kabul edilir ve tek terim sayılır. `:` yalnız bu biçimde geçebilir.
- İstisna kimliği (`WITH`'in sağı): `^[A-Za-z0-9.-]+$`, `+` ve `:` içeremez.

Dilbilgisi ve öncelik (WITH > AND > OR):

- `ifade := ve-ifadesi ("OR" ve-ifadesi)*`; `ve-ifadesi := öğe ("AND" öğe)*`; `öğe := terim ["WITH" istisna] | "(" ifade ")"`.
- `WITH` yalnız tek bir terimden sonra gelir; parantezli ifadeye uygulanamaz (`(MIT OR Apache-2.0) WITH X` geçersiz). Boş parantez, kapanmayan ya da fazla parantez, art arda iki terim, işleçle başlayan ya da biten ifade, eksik istisna geçersizdir. İç içe parantez derinliği en çok 64'tür; daha derini geçersizdir.
- Boş hücre (`""`) ve yalnız boşluklu hücre geçersiz ifadedir.

Değerlendirme:

- Kimlik eşleşmesi ASCII harf duyarsızdır (A–Z ≡ a–z; SPDX 2.3 D.2 kimliklerin harf duyarsız eşleşmesini ister): `mit` listede `MIT` varsa izinlidir. Bütün terim dizgisi (`+` dahil) liste öğesiyle bütün olarak karşılaştırılır.
- Terim `X`, listede harf duyarsız `X` varsa izinlidir. `X+` yalnız listede aynı yazımla (harf duyarsız) `X+` varsa izinlidir; sürüm genişletmesi yapılmaz (sürüm sırası gömülü liste gerektirir): listede `X` olması `X+`'yı, `X+` olması `X`'i izinli yapmaz.
- `T WITH E`: T izinliyse ve E `allowed_exceptions` içinde (harf duyarsız) varsa izinlidir.
- `A AND B`: hepsi izinliyse izinli. `A OR B`: en az biri izinliyse izinli. Parantez gruplamayı değiştirir.
- Sonuç: sözdizimi geçerli ve izinliyse `labels.allowed`, geçerli ve izinli değilse `labels.denied`, sözdizimi geçersizse `labels.invalid` yazılır. Bozuk ifade satır etiketidir, bütün girdiyi geçersiz yapmaz (beceri denetleyicidir).

İstek doğrulaması (bütün girdiyi geçersiz yapar, satır olmasa da yapılır):

- `allowed_licenses` metin dizisidir (boş dizi kabul; o zaman her geçerli ifade izinsizdir). Her öğe tek bir lisans terimidir (yukarıdaki üç biçimden biri, çevresinde boşluk yok); `MIT OR Zlib` gibi bileşik öğe geçersizdir. `allowed_exceptions` her öğesi istisna kimliğidir. İki listenin her birinde harf duyarsız yinelenen öğe (`MIT` ve `mit`) geçersizdir.
- `labels` üç değeri boş olmayan, yalnız boşluktan oluşmayan ve birbirinden farklı metinlerdir.

Çıkış:

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla korunur; sona `output_column`, verilmişse ardından `normalized_column` eklenir.
- Normalize ifade (yalnız `normalized_column` verilirse): geçerli ifadenin sözcükleri tek boşlukla birleştirilir; `(`'dan sonra ve `)`'dan önce boşluk yazılmaz; kimliklerin harfleri değiştirilmez (gömülü liste olmadığından kanonik yazım bilinmez); işleçler zaten büyük harftir; gereksiz parantezler korunur (yazarın gruplaması; atmak değeri değiştirmez ama ek kural gerektirir). Geçersiz satırda normalize hücre `""` olur. Örnek: `( MIT  OR Apache-2.0 )AND Zlib` → `(MIT OR Apache-2.0) AND Zlib`.
- Satırsız tablo: yalnız yeni sütun adları eklenir, satır yok.
- Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi taşınır (ortak tablo kuralı gereği her hücre JSON metnidir; ifade hücresi metin değilse bütün girdi geçersizdir). Yinelenen ifade satırları hata değildir.
- Sütun adları birebir dizgi eşitliğiyle ve harf duyarlı eşleşir, kırpma yapılmaz. İstekteki her sütun adı boş olmayan ve en az bir boşluk dışı karakter içeren metindir; yalnız boşluk (U+0020), sekme, U+000A ya da U+000D karakterlerinden oluşan ad geçersizdir. `expression_column` tabloda vardır; yeni sütunlar tabloda yoktur ve birbirinden farklıdır.
- Her satır başlık genişliğindedir.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: harf katlama yalnız ASCII A–Z/a–z üzerindedir (yerel ayar kullanılmaz); aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1–5 ortak istek alanları: `"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum"`. Tablo sütunları `["bilesen","ifade"]`.

1. Tek kimlik, harf duyarsızlık, normalize; `"normalized_column":"normal"`.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[["BL-1","MIT"],["BL-2","mit"],["BL-3","  BSD-3-Clause "],["BL-4","Zlib"]]},"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum","normalized_column":"normal"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum","normal"],"rows":[["BL-1","MIT","izinli","MIT"],["BL-2","mit","izinli","mit"],["BL-3","  BSD-3-Clause ","izinli","BSD-3-Clause"],["BL-4","Zlib","izinsiz","Zlib"]]}}}`

2. OR ve AND (normalize sütunu yok).
   Hesap: `GPL-3.0-only OR MIT` → MIT izinli → izinli; `MIT AND GPL-3.0-only` → GPL-3.0-only izinsiz → izinsiz; `MIT AND Apache-2.0 AND BSD-3-Clause` → hepsi izinli; `GPL-3.0-only OR Zlib` → hiçbiri izinli değil.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[["BL-6","GPL-3.0-only OR MIT"],["BL-7","MIT AND GPL-3.0-only"],["BL-8","MIT AND Apache-2.0 AND BSD-3-Clause"],["BL-9","GPL-3.0-only OR Zlib"]]},"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum"],"rows":[["BL-6","GPL-3.0-only OR MIT","izinli"],["BL-7","MIT AND GPL-3.0-only","izinsiz"],["BL-8","MIT AND Apache-2.0 AND BSD-3-Clause","izinli"],["BL-9","GPL-3.0-only OR Zlib","izinsiz"]]}}}`

3. WITH.
   Hesap: lisans ve istisna izinli → izinli; lisans izinsiz → izinsiz; istisna listede yok → izinsiz; parantezli ifadeye WITH → geçersiz.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[["BL-11","GPL-2.0-only WITH Classpath-exception-2.0"],["BL-12","GPL-3.0-only WITH Classpath-exception-2.0"],["BL-13","GPL-2.0-only WITH LLVM-exception"],["BL-14","(MIT OR Apache-2.0) WITH Classpath-exception-2.0"]]},"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum"],"rows":[["BL-11","GPL-2.0-only WITH Classpath-exception-2.0","izinli"],["BL-12","GPL-3.0-only WITH Classpath-exception-2.0","izinsiz"],["BL-13","GPL-2.0-only WITH LLVM-exception","izinsiz"],["BL-14","(MIT OR Apache-2.0) WITH Classpath-exception-2.0","gecersiz"]]}}}`

4. Parantezli karışık öncelik; `"normalized_column":"normal"`.
   Hesap: `MIT OR GPL-3.0-only AND BSD-2-Clause` = `MIT OR (GPL-3.0-only AND BSD-2-Clause)` → MIT izinli → izinli (soldan sağa okunsaydı izinsiz çıkardı). `( MIT OR GPL-3.0-only )AND BSD-2-Clause` → BSD-2-Clause izinsiz → izinsiz. `Apache-2.0 AND GPL-3.0-only OR MIT AND BSD-3-Clause` = `(Apache-2.0 AND GPL-3.0-only) OR (MIT AND BSD-3-Clause)` → ikinci kol izinli → izinli.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[["BL-16","MIT OR GPL-3.0-only AND BSD-2-Clause"],["BL-17","( MIT OR GPL-3.0-only )AND BSD-2-Clause"],["BL-18","Apache-2.0 AND GPL-3.0-only OR MIT AND BSD-3-Clause"]]},"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum","normalized_column":"normal"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum","normal"],"rows":[["BL-16","MIT OR GPL-3.0-only AND BSD-2-Clause","izinli","MIT OR GPL-3.0-only AND BSD-2-Clause"],["BL-17","( MIT OR GPL-3.0-only )AND BSD-2-Clause","izinsiz","(MIT OR GPL-3.0-only) AND BSD-2-Clause"],["BL-18","Apache-2.0 AND GPL-3.0-only OR MIT AND BSD-3-Clause","izinli","Apache-2.0 AND GPL-3.0-only OR MIT AND BSD-3-Clause"]]}}}`

5. Sözdizimi bozuk satırlar; `"normalized_column":"normal"`.
   Hesap: işleçle biten, küçük harf işleç, boş hücre, kapanmayan parantez, izin dışı `/`, bitişik olmayan `+`, yalnız boşluk: hepsi `gecersiz`, normalize `""`; girdi geçerli kalır.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[["BL-21","MIT AND"],["BL-22","MIT and Apache-2.0"],["BL-23",""],["BL-24","MIT OR (Apache-2.0"],["BL-26","MIT/Apache-2.0"],["BL-27","MIT +"],["BL-28","   "]]},"expression_column":"ifade","allowed_licenses":["MIT","Apache-2.0","BSD-3-Clause","GPL-2.0-only"],"allowed_exceptions":["Classpath-exception-2.0"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum","normalized_column":"normal"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum","normal"],"rows":[["BL-21","MIT AND","gecersiz",""],["BL-22","MIT and Apache-2.0","gecersiz",""],["BL-23","","gecersiz",""],["BL-24","MIT OR (Apache-2.0","gecersiz",""],["BL-26","MIT/Apache-2.0","gecersiz",""],["BL-27","MIT +","gecersiz",""],["BL-28","   ","gecersiz",""]]}}}`

6. `+` kuralı ve başvurular; `allowed_exceptions` verilmemiş (boş liste), `"normalized_column":"normal"`.
   Hesap: `LGPL-2.1+` listede aynı yazımla var → izinli; `LGPL-2.1` listede yalnız `+`'lı var → izinsiz; `Apache-2.0+` listede yalnız `+`'sız var → izinsiz; `licenseref-IC-kod` harf duyarsız eşleşir → izinli; `LicenseRef-ic-kod+` → geçersiz; `DocumentRef-dis:LicenseRef-ic-kod` geçerli ama listede bu terim yok → izinsiz; istisna listesi boş olduğundan `LGPL-2.1+ WITH Classpath-exception-2.0` → izinsiz.
   Girdi: `{"table":{"columns":["paket","ifade"],"rows":[["P-1","LGPL-2.1+"],["P-2","LGPL-2.1"],["P-3","Apache-2.0+"],["P-4","licenseref-IC-kod"],["P-5","LicenseRef-ic-kod+"],["P-6","DocumentRef-dis:LicenseRef-ic-kod"],["P-7","LGPL-2.1+ WITH Classpath-exception-2.0"]]},"expression_column":"ifade","allowed_licenses":["Apache-2.0","LGPL-2.1+","LicenseRef-ic-kod"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum","normalized_column":"normal"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["paket","ifade","durum","normal"],"rows":[["P-1","LGPL-2.1+","izinli","LGPL-2.1+"],["P-2","LGPL-2.1","izinsiz","LGPL-2.1"],["P-3","Apache-2.0+","izinsiz","Apache-2.0+"],["P-4","licenseref-IC-kod","izinli","licenseref-IC-kod"],["P-5","LicenseRef-ic-kod+","gecersiz",""],["P-6","DocumentRef-dis:LicenseRef-ic-kod","izinsiz","DocumentRef-dis:LicenseRef-ic-kod"],["P-7","LGPL-2.1+ WITH Classpath-exception-2.0","izinsiz","LGPL-2.1+ WITH Classpath-exception-2.0"]]}}}`

7. Bütün girdi geçersiz: `"labels":{"allowed":"tamam","denied":"tamam","invalid":"bozuk"}` (iki etiket aynı), ya da `"allowed_licenses":["MIT","mit"]` (harf duyarsız yinelenen), ya da `"allowed_licenses":["MIT OR Zlib"]` (bileşik öğe): satır olmasa da `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

8. Satırsız tablo.
   Girdi: `{"table":{"columns":["bilesen","ifade"],"rows":[]},"expression_column":"ifade","allowed_licenses":["MIT"],"labels":{"allowed":"izinli","denied":"izinsiz","invalid":"gecersiz"},"output_column":"durum"}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["bilesen","ifade","durum"],"rows":[]}}}`
