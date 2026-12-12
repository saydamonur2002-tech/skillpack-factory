# taylor-tool-life 0.1.0 sözleşmesi

Görev: her satırda kesme hızından Taylor takım ömrü denklemiyle (V·T^n = C) takım ömrünü dakika olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: F. W. Taylor, "On the Art of Cutting Metals", Transactions of the ASME, cilt 28, 1907 (1929 öncesi yayın, kamu malı); T = (C / V)^(1/n). Yalnız formül alınmıştır; genişletilmiş Taylor denklemi (ilerleme, talaş derinliği terimleri) kapsam dışıdır.

Girdi: `{"table": ortak tablo, "speed_column": ad, "taylor_n": {"column": ad} | {"constant": ondalık metin}, "taylor_c": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; `taylor_n` ve `taylor_c` nesnelerinde tam olarak birer alan (`column` ya da `constant`); başka alan yok.

- Birimler: V ve C aynı hız birimindedir (m/dak ya da ft/dak); C, 1 dakikalık ömrü veren kesme hızıdır; T dakikadır. Birim dönüşümü yoktur. n ve C, takım ve iş parçası malzemesine özgüdür; beceri tablo değeri sağlamaz (gerekirse önce table-join ile satıra eklenir).
- Değerler: V > 0; C > 0; 0 < n ≤ 1. V > C serbesttir (T < 1 dakika çıkar). Sabit (`constant`) değerler satır olmasa da doğrulanır; sütundan gelen değerler her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- Hesap yolu (bağlayıcıdır; `**` üs alma ya da kayan nokta kullanılmaz). V, n, C metinden kesin Decimal'e çevrilir. Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`:
  1. r = K.divide(C, V)
  2. l = K.ln(r)
  3. a = K.divide(l, n)
  4. T50 = K.exp(a)
  5. T = T50, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır.
  `ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN), bu yüzden T50 her platformda aynıdır. `half_up` matematiksel kesin değere değil T50'ye uygulanır.
- Taşma ve alt taşma: yuvarlanmış T 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. Adım 4'te `Overflow` oluşması da bu durumdur ve INVALID_INPUT verir. a > 75 ise T > e^75 > 10^32 olduğundan exp hesaplanmadan geçersiz sayılabilir (sonuç aynıdır). Alt taşma (`Underflow`, `Subnormal`) tuzak değildir: çok küçük T sıfıra yuvarlanır ve `0.00` gibi yazılır (`-0` yazılmaz).
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Çıkış: `{"table": ortak tablo}`; sütunlar girdi sütunları aynı sırayla, sonra `output_column`; satırlar girdi sırasıyla; diğer hücreler birebir korunur. Satırsız tablo: yalnız sütun adı eklenir, satır yoktur.
- Adlar: boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır. `speed_column` ile `column` olarak verilen adlar tabloda vardır ve birbirinden farklıdır; `output_column` tabloda yoktur.
- Boş hücre (`""`) ya da yalnız boşluk içeren hücre adı geçen sütunlarda ondalık desene uymadığı için geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır). Aynı takım adının birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır, anahtar teklik denetimi yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır); hücreler ve `constant` değerleri buna uyar.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnekler (elle hesaplı; T50 adım 4'ün 50 basamaklı değeridir):

1. Sabit n ve C, `decimals` 2. Girdi: `{"table":{"columns":["tool","V"],"rows":[["T1","200"],["T2","300"],["T3","500"]]},"speed_column":"V","taylor_n":{"constant":"0.25"},"taylor_c":{"constant":"400"},"output_column":"T_min","decimals":2}`.
   Hesap: (400/200)^4 = 2^4 = 16, T50 = `16.000000000000000000000000000000000000000000000000` → `16.00`; (400/300)^4 = 256/81 = 3.16049…, T50 = `3.1604938271604938271604938271604938271604938271604` → `3.16`; (400/500)^4 = 0.8^4 = 0.4096, T50 = `0.40960000000000000000000000000000000000000000000000` → `0.41`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["tool","V","T_min"],"rows":[["T1","200","16.00"],["T2","300","3.16"],["T3","500","0.41"]]}}}`, çıkış 0.
2. Sütundan n ve C, `decimals` 1. Girdi: `{"table":{"columns":["V","n","C"],"rows":[["200","0.5","300"],["120","0.125","400"],["250","1","250"]]},"speed_column":"V","taylor_n":{"column":"n"},"taylor_c":{"column":"C"},"output_column":"T","decimals":1}`.
   Hesap: (300/200)^2 = 1.5^2 = 2.25, T50 = `2.2500000000000000000000000000000000000000000000000` → `2.3` (half_up; half_even `2.2` verirdi); (400/120)^8 = (10/3)^8 = 100000000/6561, T50 = `15241.579027587258039932937052278616064624295076967` → `15241.6`; V = C → r = 1, l = 0, T50 = 1 → `1.0`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["V","n","C","T"],"rows":[["200","0.5","300","2.3"],["120","0.125","400","15241.6"],["250","1","250","1.0"]]}}}`, çıkış 0.
3. Satırsız: örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["tool","V","T_min"],"rows":[]}}}`. Satırsız olsa da `{"constant":"0"}` gibi geçersiz bir sabit INVALID_INPUT verir.
4. Geçersiz: `taylor_n` `{"constant":"1.5"}` (n > 1), `{"constant":"0"}` ya da `{"column":"n","constant":"0.25"}` (iki alan); bir V hücresi `""` ya da `"-200"`; `{"constant":"0.00000001"}` n ile V = 1, C = 10 (a = ln10 / 10^-8 > 75, T ≥ 10^32) → INVALID_INPUT, çıkış 2.
