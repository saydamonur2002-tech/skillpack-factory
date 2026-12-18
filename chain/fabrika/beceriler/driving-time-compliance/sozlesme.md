# driving-time-compliance 0.1.0 sözleşmesi

Görev: sürücü etkinlik kayıtlarından (sürüş, mola, dinlenme, diğer) sürücü ve takvim günü başına günlük sürüş, kesintisiz sürüş molası, ISO haftası ve ardışık iki ISO haftası sürüş sınırlarının durumunu tek yeni tabloda verir. Kaynak: AB Tüzüğü (AT) No 561/2006, Madde 4 (mola, dinlenme, sürüş süresi, günlük ve haftalık sürüş süresi, hafta tanımları), Madde 6 (günlük, uzatılmış günlük, haftalık ve iki haftalık sürüş sınırları), Madde 7 (kesintisiz sürüşten sonra tek parça ya da iki parçalı mola); AB mevzuatı Komisyon'un 2011/833/AB yeniden kullanım kararı kapsamında yeniden kullanılabilir. Kurallar tüzüğün genel yapısından kendi sözlerimizle özetlenmiştir; tüzük metni, takograf üreticisi belgeleri ya da ticari takograf yazılımlarından metin veya tablo alınmamıştır. Hafta numarası ISO 8601 hafta tarihidir (hafta pazartesi başlar; yılın ilk perşembesini içeren hafta 1. haftadır); tüzükteki "hafta" (pazartesi 00:00 – pazar 24:00) bununla örtüşür.

Bu beceri bir yorum ya da hukuki değerlendirme aracı değildir; yalnız aşağıda yazılı aritmetik kuralları uygular. Tüzükteki "24 saatlik dönem" ve "günlük sürüş süresi" (iki günlük dinlenme arası) tanımları burada takvim günüyle (kaydın `date_column` değeri) yaklaşıklanır.

Girdi: `{"table": ortak tablo, "driver_column": ad, "date_column": ad, "activity_column": ad, "minutes_column": ad, "max_continuous": tam sayı, "break_full": tam sayı, "break_split_first": tam sayı, "break_split_second": tam sayı, "daily_max": tam sayı, "daily_ext": tam sayı, "ext_per_week": tam sayı, "weekly_max": tam sayı, "fortnight_max": tam sayı}`; on dört alanın hepsi zorunludur, başka alan yok. Dört sütun adı JSON metnidir ve birbirinden farklıdır.

## Sınır değerleri (istekte, dakika)

- Dokuz sınır alanı JSON tam sayısıdır (`270.0`, `"270"`, `true`, `null` geçersiz). Değerler kodda sabit değildir; her istekte verilir ve tablo satırsız olsa da doğrulanır.
- Aralıklar: `max_continuous` 1–20160; `break_full`, `break_split_first`, `break_split_second` 1–1440; `daily_max` ve `daily_ext` 1–1440 ve `daily_max` ≤ `daily_ext` (eşitse hiçbir gün uzatma sayılmaz); `ext_per_week` 0–7; `weekly_max` 1–10080; `fortnight_max` 1–20160. Başka alanlar arası koşul yoktur (ör. `break_split_first` + `break_split_second` ≠ `break_full` olabilir; `weekly_max` > `fortnight_max` olabilir).
- 561/2006'daki değerlerle örnek: `max_continuous` 270 (4,5 saat), `break_full` 45, `break_split_first` 15, `break_split_second` 30, `daily_max` 540 (9 saat), `daily_ext` 600 (10 saat), `ext_per_week` 2, `weekly_max` 3360 (56 saat), `fortnight_max` 5400 (90 saat).

## Tablo ve hücreler

- Bir satır = bir etkinlik kaydı. Ortak tablo kuralları geçerlidir: sütun adları boş olmayan, birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metni. Dört adı geçen sütun tabloda vardır (ad eşitliği birebir ve harf duyarlı). Adı geçmeyen sütunların değerleri hiç denetlenmez ve çıktıya taşınmaz.
- Sürücü hücresi: boş olamaz; U+0020 boşluk, U+0009 sekme, U+000A ve U+000D karakterleri çıkarıldığında boş kalan değer (yalnız boşluklu ad) geçersizdir. Kırpma yapılmaz; eşitlik birebir dizgi eşitliğidir ve harf duyarlıdır (`A`, `a` ve `A ` üç ayrı sürücüdür). Başka boşluk karakterleri (ör. U+00A0) sıradan karakter sayılır.
- Tarih hücresi: tam olarak `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` biçiminde, Gregoryen takvimde var olan bir tarih (`2023-02-29` geçersiz) ve 1900-01-01 ile 9999-12-31 arasında (ikisi dahil). Saat, saat dilimi ya da boşluk içeremez.
- Etkinlik hücresi: tam olarak `drive`, `break`, `rest` ya da `other` (küçük harf, kırpma yok; `Drive`, ` drive`, `""` geçersiz).
- Süre hücresi: `^[1-9][0-9]{0,3}$` deseninde ondalıksız tam sayı metni ve değeri 1–1440 (`0`, `030`, `30.0`, `+30`, `-5`, `1441` geçersiz). Ortak ondalık metin deseni burada kullanılmaz: kesirli ya da başında sıfır olan değer, değeri tam sayı olsa da geçersizdir.
- Kronoloji: kayıtlar her sürücü için girdi sırasıyla kronolojik kabul edilir; beceri sıralama yapmaz. Aynı sürücünün bir kaydının tarihi o sürücünün önceki kaydının tarihinden küçükse girdi geçersizdir (eşit tarih serbesttir). Farklı sürücülerin satırları karışık sırada gelebilir.
- Aynı sürücü-tarih için birden çok kayıt olağandır; bütün hücreleri aynı olan iki satır da iki ayrı kayıt sayılır (birleştirme ya da tekilleştirme yok). Bir günün kayıt süreleri toplamının 1440'ı aşması ve kayıtlar arasında boşluk ya da örtüşme denetlenmez; beceri saat bilgisi taşımaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

## Kurallar

Bütün hesap tam sayı dakikayla kesindir; bölme ve kayan nokta yoktur, yuvarlanacak adım yoktur (half_up dahil hiçbir yuvarlama uygulanmaz), kesir basamağı 0'dır. Kurallar her sürücü için ayrı ayrı uygulanır.

1. Kesintisiz sürüş molası (`break_status`). Her sürücü için bir sayaç (`c`, başta 0), bir "ilk parça görüldü" bayrağı (başta yanlış) ve bir "bu dönemde ihlal yazıldı" bayrağı (başta yanlış) tutulur. Sürücünün kayıtları girdi sırasıyla, tarih değişse de kesintisiz işlenir:
   - `drive m`: `c` ← `c` + m. Ardından `c` > `max_continuous` ve ihlal bayrağı yanlışsa bu kaydın tarihine mola ihlali yazılır ve ihlal bayrağı doğru olur. `c` = `max_continuous` ihlal değildir.
   - `break m`: sırayla bakılır. (a) m ≥ `break_full` ise sıfırla. (b) Değilse, ilk parça bayrağı doğruysa ve m ≥ `break_split_second` ise sıfırla. (c) Değilse, m ≥ `break_split_first` ise ilk parça bayrağı doğru olur (zaten doğruysa öyle kalır). (d) Değilse hiçbir şey değişmez (kısa mola sayacı da bayrakları da etkilemez).
   - `rest m`: süresi ne olursa olsun sıfırla.
   - `other m`: hiçbir şey değişmez (sayaç artmaz, bayraklar değişmez).
   - Sıfırla: `c` ← 0, ilk parça bayrağı ← yanlış, ihlal bayrağı ← yanlış.
   - Sonuç: bir sürücü-tarihe en az bir mola ihlali yazıldıysa `break_status` `missing`, değilse `ok`. Bir kesintisiz dönemde (iki sıfırlama arası) en çok bir ihlal yazılır ve bu, sayacın sınırı ilk aştığı kaydın tarihidir; aynı dönem sonraki tarihlere uzasa ve sayaç büyümeyi sürdürse de o tarihlere yeni ihlal yazılmaz.
   - Bölünmüş mola sıraya bağlıdır: önce en az `break_split_first`, sonra en az `break_split_second`. 561/2006 değerleriyle 15 + 30 sıfırlar; 30 + 15 sıfırlamaz (30'luk parça ilk parça sayılır, ardından gelen 15 ikinci parça koşulunu karşılamaz). İlk parça tek başına sıfırlamaz; iki parça arasındaki `drive` ve `other` kayıtları ilk parça bayrağını silmez.
2. Günlük sürüş (`drive_minutes`, `daily_status`). d = sürücü-tarihin `drive` dakikaları toplamı (hiç `drive` kaydı yoksa 0). d ≤ `daily_max` ise `ok`; d > `daily_ext` ise `over`; `daily_max` < d ≤ `daily_ext` olan gün bir uzatmadır: sürücünün aynı ISO haftasındaki uzatma günleri tarih sırasıyla numaralanır, ilk `ext_per_week` tanesi `extended`, sonrakiler `over` olur. d > `daily_ext` olan gün uzatma sayılmaz ve sayaç tüketmez. `ext_per_week` 0 ise her uzatma günü `over` olur. Uzatma sayımı her ISO haftasında sıfırdan başlar.
3. Haftalık sürüş (`week_minutes`, `week_status`). w = sürücünün o ISO haftasındaki bütün `drive` dakikaları toplamı (yalnız veride olan kayıtlar). w > `weekly_max` ise o sürücünün o haftadaki bütün satırlarında `over`, değilse `ok`. `week_minutes` o haftanın her satırında aynı w değeridir.
4. İki haftalık sürüş (`fortnight_status`). Bir ISO haftası H için önceki hafta, H'nin herhangi bir gününden 7 gün önceki tarihin ISO haftasıdır (yıl geçişinde önceki ISO yılının 52. ya da 53. haftası). w(H) + w(önceki hafta) > `fortnight_max` ise H'nin bütün satırlarında `over`, değilse `ok`. Önceki haftada sürücünün kaydı yoksa w(önceki hafta) = 0. Her hafta yalnız kendinden önceki haftayla eşlenir: (H, H+1) çiftinin aşımı yalnız H+1'in satırlarına yazılır, H'nin satırlarını değiştirmez.

## Çıkış

- Çıkış yeni tablodur; sütunlar bu sırayla ve bu sabit adlarla: `driver`, `date`, `iso_week`, `drive_minutes`, `daily_status`, `break_status`, `week_minutes`, `week_status`, `fortnight_status`. Girdi sütun adları çıktıya taşınmaz; sabit adların girdi tablosunda da bulunması sorun değildir.
- Girdide en az bir kaydı (hangi etkinlik olursa olsun) bulunan her sürücü-tarih için tam bir satır; kaydı olmayan takvim günleri için satır üretilmez. Satır sırası: sürücüler girdide ilk görüldükleri sırayla, her sürücüde tarih artan.
- `driver` ve `date` girdi hücresinin birebir kopyasıdır. `iso_week` `YYYY-Www` biçimindedir: ISO yılı 4 basamak, hafta 2 basamak sıfır dolgulu (`2024-W02`, `2025-W01`); ISO yılı takvim yılından farklı olabilir (`2024-12-30` → `2025-W01`).
- `drive_minutes` ve `week_minutes` başında sıfır olmayan ondalıksız tam sayı metnidir (sıfır `0`; negatif değer oluşmaz). Girdi boyutu sınırı (65.536 bayt) nedeniyle toplamlar ortak 32 tam basamak sınırına yaklaşamaz; ayrıca denetlenmez.
- Durum değerleri yalnız: `daily_status` için `ok` / `extended` / `over`; `break_status` için `ok` / `missing`; `week_status` ve `fortnight_status` için `ok` / `over`.
- Başarı yanıtı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sınırlar ve sütun adları yine doğrulanır; sonuç dokuz sütunlu satırsız tablodur.
- Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir: saat, saat dilimi, yerel ayar ya da bugünün tarihi kullanılmaz; ISO haftası yalnız girdi tarihinden hesaplanır.

## Geçersiz girdi

- Eksik ya da fazla alan; tipi yanlış alan; aralık dışı ya da `daily_max` > `daily_ext` olan sınır; tabloda olmayan ya da birbirinin aynı olan sütun adları; ortak tablo kuralına uymayan başlık ya da satır; adı geçen sütunlarda yukarıdaki kurala uymayan hücre; bir sürücüde geri giden tarih.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Günlük ve haftalık dinlenme süreleri denetimi (11/9 saatlik günlük, 45/24 saatlik haftalık dinlenme, telafi), çoklu sürücü (ekip sürüşü), feribot/tren istisnası, saat dilimi ve saat bilgisi, gerçek 24 saatlik dönemlerin hesaplanması, ulusal istisnalar ve muafiyetler, takograf dosyası çözümleme, ceza ya da ağırlık sınıflandırması. Bu adımlar tanımlanmaz; zincirde başka beceriler (ör. `table-threshold-flag`, `table-xlsx-write`) çıktıyı işleyebilir.

## Örnekler (elle hesaplandı)

### Örnek 1: bölünmüş mola ve ters sırada bölünmüş mola (561/2006 değerleri)

Girdi:

```json
{"table":{"columns":["driver","plate","day","act","min"],"rows":[["S1","34ABC01","2024-03-04","drive","120"],["S1","34ABC01","2024-03-04","break","15"],["S1","34ABC01","2024-03-04","drive","100"],["S1","34ABC01","2024-03-04","break","30"],["S1","34ABC01","2024-03-04","drive","200"],["S1","34ABC01","2024-03-04","other","60"],["S1","34ABC01","2024-03-04","drive","60"],["S1","34ABC01","2024-03-04","rest","660"],["S1","34ABC01","2024-03-05","drive","150"],["S1","34ABC01","2024-03-05","break","30"],["S1","34ABC01","2024-03-05","drive","60"],["S1","34ABC01","2024-03-05","break","15"],["S1","34ABC01","2024-03-05","drive","90"]]},"driver_column":"driver","date_column":"day","activity_column":"act","minutes_column":"min","max_continuous":270,"break_full":45,"break_split_first":15,"break_split_second":30,"daily_max":540,"daily_ext":600,"ext_per_week":2,"weekly_max":3360,"fortnight_max":5400}
```

Hesap (`plate` denetlenmez):
- 2024-03-04: drive 120 → c=120; break 15 (< 45, ≥ 15) → ilk parça; drive 100 → c=220; break 30 (ilk parça var, ≥ 30) → sıfır; drive 200 → c=200; other 60 → değişmez; drive 60 → c=260 (≤ 270); rest 660 → sıfır. İhlal yok. d = 120+100+200+60 = 480 ≤ 540 → `ok`.
- 2024-03-05: drive 150 → c=150; break 30 (< 45, ilk parça yok, ≥ 15) → ilk parça; drive 60 → c=210; break 15 (ilk parça var ama 15 < 30; ≥ 15 → bayrak zaten doğru) → sıfırlamaz; drive 90 → c=300 > 270 → 2024-03-05'e ihlal. d = 150+60+90 = 300 → `ok`.
- İkisi de 2024-W10 (pazartesi 2024-03-04): w = 780 ≤ 3360 → `ok`; önceki hafta 2024-W09 veride yok → 780 + 0 ≤ 5400 → `ok`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["driver","date","iso_week","drive_minutes","daily_status","break_status","week_minutes","week_status","fortnight_status"],"rows":[["S1","2024-03-04","2024-W10","480","ok","ok","780","ok","ok"],["S1","2024-03-05","2024-W10","300","ok","missing","780","ok","ok"]]}}}
```

### Örnek 2: üçüncü uzatma, uzatma sayılmayan aşım, dönem başına tek ihlal, iki sürücü (561/2006 değerleri)

Girdi:

```json
{"table":{"columns":["sofor","tarih","etkinlik","dakika"],"rows":[["A","2024-01-08","drive","600"],["A","2024-01-09","drive","570"],["B","2024-01-09","other","120"],["A","2024-01-09","rest","660"],["A","2024-01-10","drive","610"],["A","2024-01-10","rest","660"],["A","2024-01-11","drive","270"],["A","2024-01-11","break","45"],["A","2024-01-11","drive","270"],["A","2024-01-11","break","45"],["A","2024-01-11","drive","20"]]},"driver_column":"sofor","date_column":"tarih","activity_column":"etkinlik","minutes_column":"dakika","max_continuous":270,"break_full":45,"break_split_first":15,"break_split_second":30,"daily_max":540,"daily_ext":600,"ext_per_week":2,"weekly_max":3360,"fortnight_max":5400}
```

Hesap:
- A molası: drive 600 → c=600 > 270 → 2024-01-08'e ihlal (bayrak doğru); arada sıfırlama olmadan drive 570 → c=1170, aynı dönem → 2024-01-09'a ihlal yazılmaz; rest → sıfır; drive 610 → c=610 → 2024-01-10'a ihlal; rest → sıfır; drive 270 → c=270 (= sınır, ihlal değil); break 45 → sıfır; drive 270 → c=270; break 45 → sıfır; drive 20 → c=20.
- A günlük (hepsi 2024-W02): 01-08 d=600 → 1. uzatma `extended`; 01-09 d=570 → 2. uzatma `extended`; 01-10 d=610 > 600 → `over` (uzatma sayılmaz); 01-11 d=270+270+20=560 → 3. uzatma, `ext_per_week` 2 → `over`.
- A haftalık: w = 600+570+610+560 = 2340 ≤ 3360 → `ok`; 2024-W01 veride yok → 2340 ≤ 5400 → `ok`.
- B: yalnız `other` kaydı → d=0, mola `ok`, w=0. Satır sırası: A önce görüldü, sonra B.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["driver","date","iso_week","drive_minutes","daily_status","break_status","week_minutes","week_status","fortnight_status"],"rows":[["A","2024-01-08","2024-W02","600","extended","missing","2340","ok","ok"],["A","2024-01-09","2024-W02","570","extended","ok","2340","ok","ok"],["A","2024-01-10","2024-W02","610","over","missing","2340","ok","ok"],["A","2024-01-11","2024-W02","560","over","ok","2340","ok","ok"],["B","2024-01-09","2024-W02","0","ok","ok","0","ok","ok"]]}}}
```

### Örnek 3: ISO yılı geçişi, haftalık ve iki haftalık sınır (haftalık sınırlar gösterim için küçültüldü)

Sınırlar 561/2006 değerleridir, yalnız `weekly_max` 700 ve `fortnight_max` 1200 verilmiştir.

Girdi:

```json
{"table":{"columns":["driver","date","activity","minutes"],"rows":[["K","2024-12-28","drive","270"],["K","2024-12-28","rest","660"],["K","2024-12-29","drive","250"],["K","2024-12-29","rest","660"],["K","2024-12-30","drive","270"],["K","2024-12-30","rest","660"],["K","2024-12-31","drive","270"],["K","2024-12-31","rest","660"],["K","2025-01-01","drive","150"],["K","2025-01-01","rest","660"],["K","2025-01-13","drive","270"],["K","2025-01-13","rest","660"],["K","2025-01-14","drive","270"],["K","2025-01-14","rest","660"],["K","2025-01-15","drive","200"]]},"driver_column":"driver","date_column":"date","activity_column":"activity","minutes_column":"minutes","max_continuous":270,"break_full":45,"break_split_first":15,"break_split_second":30,"daily_max":540,"daily_ext":600,"ext_per_week":2,"weekly_max":700,"fortnight_max":1200}
```

Hesap:
- Haftalar: 2024-12-28 (cumartesi) ve 2024-12-29 (pazar) → `2024-W52`; 2024-12-30 (pazartesi), 2024-12-31, 2025-01-01 → `2025-W01`; 2025-01-13, 01-14, 01-15 → `2025-W03`.
- Her `drive` ≤ 270 ve ardından `rest` → mola hep `ok`. Bütün günler ≤ 540 → `ok`.
- 2024-W52: w = 270+250 = 520 ≤ 700 → `ok`; önceki 2024-W51 yok → 520 ≤ 1200 → `ok`.
- 2025-W01: w = 270+270+150 = 690 ≤ 700 → `ok`; önceki 2024-W52: 690 + 520 = 1210 > 1200 → `over`.
- 2025-W03: w = 270+270+200 = 740 > 700 → `over`; önceki hafta 2025-W02'dir (2025-W01 değil) ve veride yok: 740 + 0 ≤ 1200 → `ok`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["driver","date","iso_week","drive_minutes","daily_status","break_status","week_minutes","week_status","fortnight_status"],"rows":[["K","2024-12-28","2024-W52","270","ok","ok","520","ok","ok"],["K","2024-12-29","2024-W52","250","ok","ok","520","ok","ok"],["K","2024-12-30","2025-W01","270","ok","ok","690","ok","over"],["K","2024-12-31","2025-W01","270","ok","ok","690","ok","over"],["K","2025-01-01","2025-W01","150","ok","ok","690","ok","over"],["K","2025-01-13","2025-W03","270","ok","ok","740","over","ok"],["K","2025-01-14","2025-W03","270","ok","ok","740","over","ok"],["K","2025-01-15","2025-W03","200","ok","ok","740","over","ok"]]}}}
```

### Örnek 4: satırsız tablo

Girdi: `{"table":{"columns":["driver","date","activity","minutes"],"rows":[]}, ...}` (sütun adları ve sınırlar Örnek 3'teki gibi). Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["driver","date","iso_week","drive_minutes","daily_status","break_status","week_minutes","week_status","fortnight_status"],"rows":[]}}}
```

### Örnek 5: geçersiz girdiler

Örnek 3'teki istekte satırlar `[["K","2024-01-09","drive","100"],["K","2024-01-08","drive","100"]]` olursa (K'nin tarihi geri gidiyor), ya da herhangi bir satırda etkinlik `Drive`, süre `30.0` veya `0`, sürücü `"  "` olursa, ya da `daily_max` 600 ve `daily_ext` 540 verilirse, ya da `max_continuous` `"270"` olursa:

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

çıkış 2.
