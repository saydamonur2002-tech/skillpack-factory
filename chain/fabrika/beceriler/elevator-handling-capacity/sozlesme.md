# elevator-handling-capacity 0.1.0 sözleşmesi

Görev: her satırda bir asansör grubunun ortalama yolcu sayısı, ana kat üstündeki kat sayısı, kat yüksekliği, anma hızı ve asansör sayısından, istekte verilen durak kaybı ve yolcu geçiş süresiyle klasik yükseliş tepe trafiği tur süresini (RTT), bekleme aralığını ve 5 dakikalık taşıma kapasitesini hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: olası durak sayısı S = N·(1 − (1 − 1/N)^P) için Bassett Jones, "The probable number of stops made by an elevator", General Electric Review, 1923 (1929'dan önce ABD'de yayımlanmış eser, kamu malı); en yüksek dönüş katı H için temel olasılık türetmesi (bağımsız ve eşit olasılıklı kat seçiminde en büyük katın beklenen değeri, aşağıda kendi sözlerimizle türetilmiştir); RTT, aralık ve 5 dakikalık kapasite tanımları genel asansör trafik mühendisliği bilgisidir. EN 81, CIBSE Guide D ya da başka bir telifli standardın tablosu, katsayısı ya da önerilen süresi beceriye gömülmez; durak kaybı ve geçiş süresi girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "passengers_column": ad, "floors_column": ad, "floor_height_column": ad, "speed_column": ad, "cars_column": ad, "stop_time_s": ondalık metin, "passenger_time_s": ondalık metin, "decimals": 0–8 tam sayı}`; sekiz alanın hepsi zorunludur, başka alan yok; beş sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Bir satır = bir asansör grubu (aynı ana kattan aynı katlara hizmet eden, eş asansörlerden oluşan grup). Tek işlev: tek grup için yükseliş tepe trafiği RTT, aralık ve HC5.
- Model varsayımları (beceri bunları denetlemez, yalnız formülü uygular): bütün yolcular ana katta biner ve yukarı gider; her yolcu ana kat üstündeki N kattan birini birbirinden bağımsız ve eşit olasılıkla seçer (katlar eşit nüfusludur); kat yükseklikleri eşittir; kabin en yüksek dönüş katından ana kata durmadan iner.
- **Hızlanma ve yavaşlama ayrı modellenmez**: kabin her yolu anma hızıyla gider sayılır; hızlanma, yavaşlama, kapı açılma ve kapanma ile kalkış gecikmesi kayıpları durak başına kayıp süre `stop_time_s` (t_s) içinde sayılır. Çağıran t_s'yi buna göre verir.
- `passenger_time_s` (t_p) tek bir geçişin (bir biniş ya da bir iniş) süresidir; her yolcu bir kez biner ve bir kez iner, bu yüzden formülde 2·P·t_p yer alır.
- Ortalama yolcu sayısı P doğrudan sütundan okunur. Anma kabin kapasitesinden ortalama yükün (ör. kapasitenin belli bir yüzdesi) üretilmesi ve tam sayıya yuvarlanması bu becerinin işi değildir; zincirde önceden yapılır ve bu beceriye tam sayı P verilir.
- Ekspres bölge, ana kat altındaki katlar, eşit olmayan kat nüfusu, inen ve katlar arası trafik, çift katlı kabin, hedef kat seçimli (destination) kontrol ve dolaşım nüfusuna göre yüzde kapasite (HC5 / bina nüfusu) yoktur. Yüzde kapasite zincirde ayrı adımdır (ör. `table-column-divide`).
- 030-03 zinciri: `csv-table-read` → `elevator-handling-capacity` → `table-xlsx-write`.

## Girdi değerleri

- `stop_time_s` (t_s, saniye): JSON metni olarak ondalık metin (`10` sayı tipi geçersiz), t_s ≥ 0 (`0` geçerlidir). Satır olmasa da doğrulanır.
- `passenger_time_s` (t_p, saniye): JSON metni olarak ondalık metin, t_p ≥ 0 (`0` geçerlidir). Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır.
- `passengers_column` (P, kişi): her hücre ondalık metin, değerce tam sayı (`8`, `008`, `8.0` geçerli ve 8 sayılır; `8.5` geçersiz), **1 ≤ P ≤ 100** (`0`, `-0`, `101` geçersiz).
- `floors_column` (N, ana kat üstündeki kat sayısı): her hücre ondalık metin, değerce tam sayı, **1 ≤ N ≤ 200** (`0`, `201` geçersiz). P ve N üst sınırları kesin kesir hesabının (N^P paydası) 10 saniyelik çağrı sınırında kalması içindir; mühendislik sınırı değildir.
- `floor_height_column` (kat yüksekliği d_f, metre): her hücre ondalık metin, d_f > 0 (`0`, `-0`, negatif geçersiz).
- `speed_column` (anma hızı v, m/s): her hücre ondalık metin, v > 0 (`0`, `-0`, negatif geçersiz; bu yüzden bölümde sıfır olmaz).
- `cars_column` (L, gruptaki asansör sayısı): her hücre ondalık metin, değerce tam sayı, L ≥ 1 (`0` geçersiz); üst sınır yalnız desendir.
- Birimler: uzunluk metre, hız m/s, süreler saniye; RTT ve aralık saniye, HC5 kişi / 5 dakika. Birim dönüşümü yoktur; 300 sabiti 5 dakikanın saniye karşılığıdır, bu yüzden süreler saniye ve hız (kat yüksekliği birimi)/s olmalıdır.

## Hesap

Kesin hesap (Fraction ile tam rasyonel); kayan nokta yok, ara yuvarlama yok. Her satır için:

1. Olası durak sayısı S = N·(1 − (1 − 1/N)^P).
2. En yüksek dönüş katı H = N − Σ_{i=1}^{N−1} (i/N)^P.
   - Türetme (doğrulama için): k. kata ya da üstüne çıkılmaması olasılığı ((k−1)/N)^P olduğundan beklenen en büyük kat Σ_{k=1}^{N} (1 − ((k−1)/N)^P) = N − Σ_{i=1}^{N−1} (i/N)^P. Aynı biçimde S, her katın en az bir yolcu tarafından seçilme olasılığı 1 − (1 − 1/N)^P'nin N kat üzerinden toplamıdır.
   - Her zaman 1 ≤ S ≤ min(P, N) ve 1 ≤ H ≤ N; P = 1 ise S = 1 ve H = (N + 1)/2.
3. **N = 1 durumu**: (1 − 1/N) = 0 ve P ≥ 1 olduğundan 0^P = 0; toplam boştur (0). Bu yüzden S = 1, H = 1 ve RTT = 2·d_f/v + 2·t_s + 2·P·t_p. Özel durum işlemi gerekmez, formül bu değerleri verir.
4. Tur süresi RTT = 2·H·(d_f / v) + (S + 1)·t_s + 2·P·t_p. (S yukarı durak ve ana katta 1 durak; 2·H·d_f/v en yüksek dönüş katına çıkış ve iniş yolu.) d_f > 0, v > 0 ve H ≥ 1 olduğundan RTT > 0'dır.
5. Aralık = RTT / L.
6. HC5 = 300·P·L / RTT.
- Yuvarlama: üç değer de **kesin rasyonel değerden** ayrı ayrı d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125` → d = 2'de `0.13`, `half_even` olsaydı `0.12`; Örnek 1'deki `54.175` → `54.18`). Değerler pozitif olduğundan bu, ⌊x·10^d + 1/2⌋ / 10^d'dir. Aralık ve HC5 yuvarlanmış RTT'den değil, kesin RTT'den hesaplanır. Sınırlı duyarlıklı bir Decimal bölmesinden sonra yuvarlamak yetmez; yuvarlama kesin kesir üzerinden yapılır.
- 32 tam basamak sınırı: yuvarlanmış üç değerden birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük kat yüksekliği ya da çok küçük hız) bütün girdi geçersizdir. Çok küçük HC5 sıfıra yuvarlanabilir; bu geçerlidir ve `0.00` (d basamakla) yazılır.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`8.0` yine `8.0`, `003.50` yine `003.50`); sonuna sırasıyla sabit adlı `rtt_s`, `interval_s`, `hc5` sütunları eklenir. Satır sayısı ve sırası değişmez.
- Bu üç addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `RTT_s` sorun değildir ve aynen taşınır).
- Üç değer her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `30.4` → d = 2'de `30.40`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.50`); negatif değer çıkmaz, negatif sıfır yazılmaz.
- Satırsız tablo: `stop_time_s`, `passenger_time_s`, `decimals` doğrulanır, beş sütunun varlığı ve birbirinden farklılığı ile `rtt_s`/`interval_s`/`hc5` ad çakışması denetlenir, yalnız üç sütun adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Hiz` ≠ `hiz`), kırpma ve Unicode normalleştirmesi yapılmaz (`"hiz "` ≠ `"hiz"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. Beş sütun tabloda vardır ve birbirinden farklıdır (aynı sütunu iki role vermek geçersizdir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `007` = 7). Beş sütunun hücreleri ile `stop_time_s` ve `passenger_time_s` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 8"`), `+` işareti, `.5`, `5.`, virgül (`3,5`), binlik ayraç, birim eki (`3.5m`) ve üslü gösterim (`1e1`) geçersizdir. Eksik değere varsayılan verilmez.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen grup kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — t_s = 10 s, t_p = 1.2 s, `decimals` 2 (süreler yalnız örnek değeridir, standart değeri değildir):

```json
{"table":{"columns":["grup","P","N","h","v","L"],
 "rows":[["G1","2","4","3.5","1","2"],["G2","1","1","4","1","1"],["G3","3.0","2","3","1.5","1"]]},
 "passengers_column":"P","floors_column":"N","floor_height_column":"h","speed_column":"v","cars_column":"L",
 "stop_time_s":"10","passenger_time_s":"1.2","decimals":2}
```

Hesap:
- `G1` (P = 2, N = 4): S = 4·(1 − (3/4)²) = 4·7/16 = 7/4; H = 4 − (1 + 4 + 9)/16 = 25/8. RTT = 2·(25/8)·(3.5/1) + (11/4)·10 + 2·2·1.2 = 21.875 + 27.5 + 4.8 = 54.175 → tam yarı, `half_up` → `54.18`. Aralık = 54.175/2 = 27.0875 → `27.09`. HC5 = 300·2·2/54.175 = 48000/2167 = 22.1504… → `22.15`.
- `G2` (N = 1): S = 1, H = 1. RTT = 2·1·4 + 2·10 + 2·1·1.2 = 30.4 → `30.40`; aralık `30.40`; HC5 = 300/30.4 = 9.8684… → `9.87`.
- `G3` (P = `3.0` = 3, N = 2): S = 2·(1 − (1/2)³) = 7/4; H = 2 − (1/2)³ = 15/8. RTT = 2·(15/8)·(3/1.5) + (11/4)·10 + 2·3·1.2 = 7.5 + 27.5 + 7.2 = 42.2 → `42.20`; aralık `42.20`; HC5 = 900/42.2 = 21.3270… → `21.33`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["grup","P","N","h","v","L","rtt_s","interval_s","hc5"],
 "rows":[["G1","2","4","3.5","1","2","54.18","27.09","22.15"],
         ["G2","1","1","4","1","1","30.40","30.40","9.87"],
         ["G3","3.0","2","3","1.5","1","42.20","42.20","21.33"]]}}}
```

Örnek 2 — t_s = 6.5 s, t_p = 1 s, `decimals` 1; adı geçmeyen `not` sütunu denetlenmez:

```json
{"table":{"columns":["id","yolcu","kat","kat_h","hiz","adet","not"],
 "rows":[["A","4","5","3","1","3",""],["B","1","3","3","1","1","x"]]},
 "passengers_column":"yolcu","floors_column":"kat","floor_height_column":"kat_h","speed_column":"hiz","cars_column":"adet",
 "stop_time_s":"6.5","passenger_time_s":"1","decimals":1}
```

Hesap:
- `A` (P = 4, N = 5): S = 5·(1 − (4/5)⁴) = 5·369/625 = 2.952; H = 5 − (1 + 16 + 81 + 256)/625 = 5 − 0.5664 = 4.4336. RTT = 2·4.4336·3 + 3.952·6.5 + 2·4·1 = 26.6016 + 25.688 + 8 = 60.2896 → `60.3`. Aralık = 60.2896/3 = 20.0965… → `20.1`. HC5 = 3600/60.2896 = 59.7117… → `59.7`.
- `B` (P = 1, N = 3): S = 3·(1 − 2/3) = 1; H = 3 − (1/3 + 2/3) = 2 (= (N + 1)/2). RTT = 2·2·3 + 2·6.5 + 2·1·1 = 27 → `27.0`; aralık `27.0`; HC5 = 300/27 = 11.11… → `11.1`.

```json
{"ok":true,"result":{"table":{"columns":["id","yolcu","kat","kat_h","hiz","adet","not","rtt_s","interval_s","hc5"],
 "rows":[["A","4","5","3","1","3","","60.3","20.1","59.7"],
         ["B","1","3","3","1","1","x","27.0","27.0","11.1"]]}}}
```

Örnek 3 — gerçekçi grup, t_s = 7.5 s, t_p = 1 s, `decimals` 1: satır P = 12, N = 16, d_f = 3.3, v = 1.6, L = 4. S = 16·(1 − (15/16)¹²) = 151728638820031/17592186044416 ≈ 8.6248; H = 16 − Σ_{i=1}^{15} (i/16)¹² = 535054916827623/35184372088832 ≈ 15.2072. RTT = 2·H·(3.3/1.6) + (S + 1)·7.5 + 24 = 44730710680100943/281474976710656 ≈ 158.9154 → `158.9`; aralık ≈ 39.7289 → `39.7`; HC5 = 14400/RTT ≈ 90.6142 → `90.6`. Tablo `{"columns":["P","N","h","v","L"],"rows":[["12","16","3.3","1.6","4"]]}` (sütun adları aynı adlı alanlara verilir) için çıktı:

```json
{"ok":true,"result":{"table":{"columns":["P","N","h","v","L","rtt_s","interval_s","hc5"],
 "rows":[["12","16","3.3","1.6","4","158.9","39.7","90.6"]]}}}
```

Örnek 4 — satırsız tablo `{"columns":["P","N","h","v","L"],"rows":[]}` (Örnek 3'ün alanlarıyla) → `{"ok":true,"result":{"table":{"columns":["P","N","h","v","L","rtt_s","interval_s","hc5"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): P `"0"`, `"2.5"`, `"101"`, `""` ya da `" 8"`; N `"0"` ya da `"201"`; L `"0"` ya da `"1.5"`; hız `"0"` ya da `"-1"`; kat yüksekliği `"0"`; `stop_time_s` `"-1"` ya da JSON sayısı `10` (satırsız tabloda da); `decimals` `9`, `-1` ya da `"2"`; iki role aynı sütun adı (ör. `speed_column` ve `floor_height_column` ikisi de `"h"`); tabloda olmayan sütun adı; tabloda zaten `hc5` sütunu bulunması; eksik alan (ör. `cars_column`); fazladan alan (ör. `"capacity_column"`, `"acceleration"`).
