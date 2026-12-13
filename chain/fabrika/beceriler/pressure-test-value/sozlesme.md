# pressure-test-value 0.1.0 sözleşmesi

Görev: her satırda tasarım basıncı ile test ve tasarım sıcaklığındaki izin verilen gerilmelerden, istekte verilen iki katsayıyla hidrostatik test basıncını P_t = max(k1·P_d·S_t/S_d, k2·P_d) olarak hesaplar ve test basıncıyla belirleyici terimi iki yeni sütun olarak en sona ekler. Kaynak: hidrostatik test basıncının genel tanımı (tasarım basıncının bir katsayı ve test sıcaklığındaki izin verilen gerilmenin tasarım sıcaklığındakine oranıyla çarpımı; ikinci bir taban terimle birlikte büyüğü alınır); kamu malı dayanak: ABD 46 CFR Part 54, §54.10-10 (federal düzenleme, kamu malı): hidrostatik test basıncı, izin verilen en yüksek çalışma basıncının bir katsayı ve test sıcaklığı/tasarım sıcaklığı gerilme oranıyla çarpımıdır. İki terimin büyüğünü alma yapısı için resmî mevzuat: Basınçlı Ekipmanlar Yönetmeliği (2014/68/AB) Ek-I madde 7.4 (resmî mevzuat metni; FSEK md. 31 gereği üzerinde fikrî hak yoktur). Katsayılar (1.25, 1.3, 1.43 gibi) ve EN 13445, ASME ya da İş Ekipmanları Yönetmeliği tablolarından hiçbir değer beceriye gömülmez; k1 ve k2 girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "design_pressure_column": ad, "test_stress_column": ad, "design_stress_column": ad, "k1": ondalık metin, "k2": ondalık metin, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur, başka alan yok; üç sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Bir satır = bir basınçlı ekipman (ya da bir bölmesi). Tek işlev: tek satır için test basıncı ve belirleyici terim.
- **Katsayılar sabit parametredir, sütun değildir** (`k1`, `k2`): bir çağrıdaki bütün satırlara aynı katsayılar uygulanır. Farklı kurala tabi ekipmanlar ayrı çağrıyla işlenir. Taban terimi istenmiyorsa `k2` `"0"` verilir; oran terimi istenmiyorsa `k1` `"0"` verilir.
- Gerilme oranı S_t/S_d satırdaki iki hücreden kesin hesaplanır. Birden çok malzemeli ekipmanda en küçük oranın seçilmesi, statik basınç yüksekliği (sıvı sütunu) eklenmesi, et kalınlığı ve gerilme hesabı, test sırasındaki gerilme denetimi, pnömatik test ve test süresi bu becerinin işi değildir; zincirde ayrı adımdır ya da önceden yapılır.
- **Birim dönüşümü yoktur**: basınç hangi birimde verilirse (bar, MPa, psi) test basıncı aynı birimde yazılır. S_t ve S_d aynı birimde olmalıdır (oranı birimsizdir); beceri birimi bilmez ve denetlemez.
- 030-04 ve 030-08 zincirleri: `csv-table-read` → `pressure-test-value` → `table-xlsx-write`.

## Girdi değerleri

- `k1`, `k2`: JSON metni olarak ondalık metin (`1.25` sayı tipi geçersiz), k1 ≥ 0 ve k2 ≥ 0 (`0` ve `-0` geçerlidir; negatif geçersiz). Üst sınır yalnız desendir. Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır.
- `design_pressure_column` (P_d): her hücre ondalık metin, P_d ≥ 0 (`0` ve `-0` geçerlidir; negatif, yani vakum tasarımı, geçersizdir).
- `test_stress_column` (S_t, test sıcaklığında izin verilen gerilme): her hücre ondalık metin, S_t > 0 (`0`, `-0`, negatif geçersiz).
- `design_stress_column` (S_d, tasarım sıcaklığında izin verilen gerilme): her hücre ondalık metin, S_d > 0 (`0`, `-0`, negatif geçersiz; bu yüzden bölümde sıfır olmaz).

## Hesap

Kesin hesap (Fraction ile tam rasyonel); kayan nokta yok, ara yuvarlama yok. Her satır için:

1. Oran terimi A = k1·P_d·S_t / S_d (kesin kesir).
2. Taban terimi B = k2·P_d.
3. P_t = max(A, B).
4. Belirleyici terim: A > B (kesin değerlerle, kesin büyük) ise `oran`; aksi halde (A ≤ B, **eşitlik dahil**) `taban`. Seçim gerekçesi: oran terimi ancak tabanı kesin aştığında belirleyicidir. P_d = 0 ise A = B = 0 ve sonuç `taban`'dır; k1 = k2 = 0 ise de öyle.
- Karşılaştırma yuvarlamadan önce kesin değerlerle yapılır; yuvarlanmış P_t tabanın yuvarlanmışına eşit görünse de A > B ise `oran` yazılır.
- Yuvarlama: P_t **kesin rasyonel değerden** d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.005` → d = 2'de `1.01`; `half_even` olsaydı `1.00`). P_t ≥ 0 olduğundan bu ⌊P_t·10^d + 1/2⌋ / 10^d'dir. Sınırlı duyarlıklı bir Decimal bölmesinden sonra yuvarlamak yetmez; yuvarlama kesin kesir üzerinden yapılır.
- 32 tam basamak sınırı: yuvarlanmış P_t'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük katsayı ya da çok küçük S_d) bütün girdi geçersizdir.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`10.0` yine `10.0`, `-0` yine `-0`); sonuna sırasıyla sabit adlı `test_pressure`, `governing` sütunları eklenir. Satır sayısı ve sırası değişmez.
- `test_pressure` her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `14.3` → d = 2'de `14.30`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.50`); negatif sıfır yazılmaz (P_d `-0` → `0.00`).
- `governing` hücresi yalnız `oran` ya da `taban` metnidir (küçük harf, ASCII).
- Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `Governing` sorun değildir ve aynen taşınır).
- Satırsız tablo: `k1`, `k2`, `decimals` doğrulanır, üç sütunun varlığı ve birbirinden farklılığı ile `test_pressure`/`governing` ad çakışması denetlenir, yalnız iki sütun adı eklenir, satır yoktur (hata değildir).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Pd` ≠ `pd`), kırpma ve Unicode normalleştirmesi yapılmaz (`"pd "` ≠ `"pd"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. Üç sütun tabloda vardır ve birbirinden farklıdır (aynı sütunu hem S_t hem S_d olarak vermek geçersizdir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir). Üç sütunun hücreleri ile `k1` ve `k2` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 10"`), `+` işareti, `.5`, `5.`, virgül (`1,25`), binlik ayraç, birim eki (`10bar`) ve üslü gösterim (`1e1`) geçersizdir. Eksik değere varsayılan verilmez.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen ekipman kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — k1 = 1.25, k2 = 1.43, `decimals` 2 (katsayılar yalnız örnek değeridir; hangi katsayının uygulanacağı çağıranın kararıdır):

```json
{"table":{"columns":["kap","Pd","St","Sd"],
 "rows":[["V1","10","147","147"],["V2","10","200","130"],["V3","16.5","138","118"],["V4","0","100","90"],["V5","8","143","125"]]},
 "design_pressure_column":"Pd","test_stress_column":"St","design_stress_column":"Sd","k1":"1.25","k2":"1.43","decimals":2}
```

Hesap:
- `V1`: A = 1.25·10·147/147 = 12.5; B = 1.43·10 = 14.3; max = 14.3 → `14.30`; A < B → `taban`.
- `V2`: A = 1.25·10·200/130 = 250/13 = 19.2307…; B = 14.3; → `19.23`; `oran`.
- `V3`: A = 1.25·16.5·138/118 = 2846.25/118 = 24.1207…; B = 1.43·16.5 = 23.595; → `24.12`; `oran`.
- `V4`: P_d = 0 → A = B = 0 → `0.00`; eşitlik → `taban`.
- `V5`: A = 1.25·8·143/125 = 1430/125 = 11.44; B = 1.43·8 = 11.44; tam eşitlik → `11.44`; `taban`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kap","Pd","St","Sd","test_pressure","governing"],
 "rows":[["V1","10","147","147","14.30","taban"],
         ["V2","10","200","130","19.23","oran"],
         ["V3","16.5","138","118","24.12","oran"],
         ["V4","0","100","90","0.00","taban"],
         ["V5","8","143","125","11.44","taban"]]}}}
```

Örnek 2 — tam yarı yuvarlama ve taban kapalı; k1 = 1.005, k2 = 0, `decimals` 2; adı geçmeyen `not` sütunu denetlenmez:

```json
{"table":{"columns":["id","p","st","sd","not"],"rows":[["a","1","100","100",""],["b","2.4","3","7","x"],["c","-0","5","5","?"]]},
 "design_pressure_column":"p","test_stress_column":"st","design_stress_column":"sd","k1":"1.005","k2":"0","decimals":2}
```

Hesap:
- `a`: A = 1.005·1·100/100 = 1.005; B = 0 → tam yarı, `half_up` → `1.01`; `oran`.
- `b`: A = 1.005·2.4·3/7 = 7.236/7 = 1.03371…; B = 0 → `1.03`; `oran`.
- `c`: P_d = `-0` = 0 → A = B = 0 → `0.00` (`-0.00` yazılmaz); `taban`. Girdi hücresi `-0` aynen kalır.

```json
{"ok":true,"result":{"table":{"columns":["id","p","st","sd","not","test_pressure","governing"],
 "rows":[["a","1","100","100","","1.01","oran"],["b","2.4","3","7","x","1.03","oran"],["c","-0","5","5","?","0.00","taban"]]}}}
```

Örnek 3 — `decimals` 0, k1 = 0, k2 = 1.5: satır P_d = 12, S_t = S_d = 250 → A = 0, B = 18 → `18`, `taban`. Tablo `{"columns":["Pd","St","Sd"],"rows":[["12","250","250"]]}` → `{"ok":true,"result":{"table":{"columns":["Pd","St","Sd","test_pressure","governing"],"rows":[["12","250","250","18","taban"]]}}}`.

Örnek 4 — satırsız tablo `{"columns":["Pd","St","Sd"],"rows":[]}` (k1 `"1.25"`, k2 `"1.43"`, `decimals` 2) → `{"ok":true,"result":{"table":{"columns":["Pd","St","Sd","test_pressure","governing"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): P_d `"-1"`, `""` ya da `" 10"`; S_t ya da S_d `"0"` ya da `"-130"`; `k1` `"-1.25"` ya da JSON sayısı `1.25` (satırsız tabloda da); `decimals` `9` ya da `2.0`; `test_stress_column` ile `design_stress_column` aynı ad; tabloda olmayan sütun adı; tabloda zaten `test_pressure` ya da `governing` sütunu bulunması; eksik alan (ör. `k2`); fazladan alan (ör. `"unit"`, `"static_head_column"`).
