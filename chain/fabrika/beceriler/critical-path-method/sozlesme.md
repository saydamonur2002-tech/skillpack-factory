# critical-path-method 0.1.0 sözleşmesi

Görev: iş, süre ve bitiş-başlangıç öncül ilişkilerinden her işin en erken başlama/bitiş (ES, EF) ve en geç başlama/bitiş (LS, LF) zamanlarını, toplam bolluğunu ve kritik olup olmadığını kritik yol yöntemiyle (CPM) hesaplar ve altı yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki CPM ileri/geri geçiş kuralları; kamu malı ABD GAO Schedule Assessment Guide (GAO-16-89G) kritik yol ve toplam bolluk (total float) tanımları. Tablo ya da kod kopyalanmaz; yalnız tanım ve formül kullanılır.

Girdi: `{"table": ortak tablo, "activity_column": ad, "duration_column": ad, "predecessors_column": ad}`; bütün alanlar zorunlu; başka alan yok; üç sütun adı birebir dizgi eşitliğiyle birbirinden farklıdır.

- Bir satır = bir iş. İş kimliği `activity_column` hücresidir: boş olmayan metin, birebir dizgi eşitliğiyle benzersiz (harf duyarlı: `A` ile `a` farklı iştir; kırpma yok: `"A "` ile `"A"` farklı iştir; yalnız boşluktan oluşan `" "` geçerli bir kimliktir). Yinelenen iş kimliği geçersizdir. Kimlik `;` karakterini içeremez (içerirse geçersiz). Kimlik ondalık metin olarak denetlenmez.
- Süre (`duration_column`) ondalık metin ve ≥ 0'dır; 0 süreli iş (kilometre taşı) geçerlidir. Birim girdidekidir (gün, hafta…); beceri takvim, tatil ya da tarih hesabı yapmaz; zamanlar proje başlangıcından itibaren aynı birimle sayılır.
- Öncül hücresi (`predecessors_column`) boş metin `""` ise işin öncülü yoktur. Değilse ayırıcı `;` (U+003B noktalı virgül) ile bölünür ve her parça bir iş kimliğidir; kırpma yapılmaz (`"A; B"` → `"A"` ve `" B"` parçaları; `" B"` adlı iş yoksa geçersiz). Boş parça (`"A;"`, `";A"`, `"A;;B"`), tabloda olmayan kimlik (bilinmeyen öncül) ve işin kendi kimliği (kendine öncül) geçersizdir. Aynı kimlik bir hücrede iki kez yazılmışsa bir kez sayılır (`"A;A"` = `"A"`). Yalnız boşluktan oluşan öncül hücresi (`" "`) boş değildir, `" "` kimlikli bir işe başvurur.
- İlişki türü yalnız bitiş-başlangıçtır (FS), gecikme (lag/lead) yoktur: bir iş, bütün öncülleri bittiği anda başlayabilir. Başka ilişki türü ya da gecikme ifadesi desteklenmez (ör. `"A+2"` bir kimlik olarak aranır, yoksa geçersizdir).
- Öncül grafiğinde döngü (iki ya da daha çok işin birbirine dolaylı öncül olması) varsa girdi geçersizdir.
- Hesap (kesin ondalık aritmetiği, yalnız toplama, çıkarma ve karşılaştırma; yuvarlama yok, kayan nokta yok):
  - İleri geçiş: proje başlangıcı 0'dır. Öncülü olmayan işte ES = 0; olanda ES = öncüllerin EF değerlerinin en büyüğü. EF = ES + süre.
  - Proje süresi T = bütün işlerin EF değerlerinin en büyüğüdür (tek bitiş işi gerekmez; birden çok bitiş işi olabilir).
  - Geri geçiş: ardılı olmayan (hiçbir işin öncül hücresinde geçmeyen) işte LF = T; olanda LF = ardılların LS değerlerinin en küçüğü. LS = LF − süre.
  - Toplam bolluk `total_float` = LS − ES (= LF − EF), her zaman ≥ 0.
  - `critical`: toplam bolluk sayısal değerce tam 0 ise `"true"`, değilse `"false"` (küçük harf JSON metni). Serbest bolluk (free float) hesaplanmaz.
- Yazım: `es`, `ef`, `ls`, `lf`, `total_float` kesin değerleriyle, en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `4.50`→`4.5`, `6.0`→`6`, sıfır `0`); negatif sıfır yazılmaz. Girdi süreleri en çok 8 kesir basamaklı olduğundan sonuçlar da en çok 8 kesir basamaklıdır.
- Sonuç sınırı: yazılacak bir değerin tam kısmı 32 basamağı aşarsa (süre toplamları çok büyükse) bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden (süre hücresi `2.00` olarak verilmişse öyle kalır), sonuna sırasıyla `es`, `ef`, `ls`, `lf`, `total_float`, `critical` eklenir. Satır sırası girdi sırasıdır (topolojik sıraya dizilmez; öncül, ardılından sonraki satırda olabilir). Bu altı ad girdi tablosunda bulunursa girdi geçersizdir. Proje süresi ayrı yazılmaz; en büyük `lf` değerine eşittir.
- Satırsız tablo: sütunlara altı ad eklenir, `rows` boş dizidir; üç sütun yine tabloda bulunmalıdır ve çıkış adları yine tabloda bulunmamalıdır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan sütun adı boş sayılmaz, yazıldığı gibi geçerli bir addır. Adı verilen üç sütunun her biri boş metin olamaz ve tabloda bulunmalıdır.
- Süre sütununda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Kimlik ve öncül sütunları yukarıdaki kurallarla denetlenir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve geçerli 0 süredir). `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, iki bitiş işi): girdi
`{"table":{"columns":["is","sure","oncul"],"rows":[["A","3",""],["B","2","A"],["C","4","A"],["D","1","B;C"],["E","2.5","C"]]},"activity_column":"is","duration_column":"sure","predecessors_column":"oncul"}`

- İleri: A ES 0, EF 3; B ES 3, EF 5; C ES 3, EF 7; D ES max(5, 7) = 7, EF 8; E ES 7, EF 9.5. T = max(3, 5, 7, 8, 9.5) = 9.5 (D ve E iki bitiş işidir).
- Geri: D ardılsız, LF 9.5, LS 8.5; E ardılsız, LF 9.5, LS 7; C ardılları D (LS 8.5) ve E (LS 7), LF 7, LS 3; B ardılı D, LF 8.5, LS 6.5; A ardılları B (LS 6.5) ve C (LS 3), LF 3, LS 0.
- Bolluk: A 0, B 3.5, C 0, D 1.5, E 0. Kritik yol A–C–E.

çıktı
`{"ok":true,"result":{"table":{"columns":["is","sure","oncul","es","ef","ls","lf","total_float","critical"],"rows":[["A","3","","0","3","0","3","0","true"],["B","2","A","3","5","6.5","8.5","3.5","false"],["C","4","A","3","7","3","7","0","true"],["D","1","B;C","7","8","8.5","9.5","1.5","false"],["E","2.5","C","7","9.5","7","9.5","0","true"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, topolojik olmayan satır sırası, 0 süreli bitiş, yinelenen öncül, `2.00` süre): girdi
`{"table":{"columns":["id","d","pre","not"],"rows":[["END","0","B;C",""],["A","1.25","","kazı"],["B","2.00","A;A",""],["C","0.5","",""]]},"activity_column":"id","duration_column":"d","predecessors_column":"pre"}`

- İleri: A ES 0, EF 1.25; B ES 1.25, EF 3.25; C ES 0, EF 0.5; END ES max(3.25, 0.5) = 3.25, EF 3.25. T = 3.25.
- Geri: END ardılsız, LF 3.25, LS 3.25; B ardılı END, LF 3.25, LS 1.25; C ardılı END, LF 3.25, LS 2.75; A ardılı B, LF 1.25, LS 0.
- Bolluk: END 0, A 0, B 0, C 2.75. `not` sütunu denetlenmez, boş hücresi olduğu gibi kopyalanır.

çıktı
`{"ok":true,"result":{"table":{"columns":["id","d","pre","not","es","ef","ls","lf","total_float","critical"],"rows":[["END","0","B;C","","3.25","3.25","3.25","3.25","0","true"],["A","1.25","","kazı","0","1.25","0","1.25","0","true"],["B","2.00","A;A","","1.25","3.25","1.25","3.25","0","true"],["C","0.5","","","0","0.5","2.75","3.25","2.75","false"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in parametreleriyle `{"columns":["is","sure","oncul"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["is","sure","oncul","es","ef","ls","lf","total_float","critical"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 1'de A satırı `["A","3","D"]` (döngü A→C→D→A), ya da B satırı `["B","2","X"]` (bilinmeyen öncül), ya da `["B","2","B"]` (kendine öncül), ya da `["B","2","A;"]` (boş parça), ya da E satırı `["A","2.5",""]` (yinelenen iş kimliği), ya da `["E","-1","C"]` (negatif süre), ya da `["E","","C"]` (boş süre), ya da `["E;1","2.5","C"]` (kimlikte `;`), ya da tabloda zaten `critical` sütunu varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
