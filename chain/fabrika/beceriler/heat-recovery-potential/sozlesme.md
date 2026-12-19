# heat-recovery-potential 0.1.0 sözleşmesi

Görev: her satırda bir atık ısı akışının kütle debisi, özgül ısısı, giriş ve çıkış sıcaklığı ve geri kazanım veriminden geri kazanılabilir ısı gücünü Q = ṁ·cp·(T_giriş − T_çıkış)·η/100 (kW) hesaplar ve yeni sütun olarak en sona ekler; istenirse yıllık çalışma saatiyle yıllık enerjiyi (MWh) de ikinci yeni sütun olarak ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: genel termodinamik tanımı (faz değişimi olmayan akışta duyulur ısı akısı Q = ṁ·cp·ΔT; enerji = güç × süre). Belirli bir standarda ya da yayına dayanmaz. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen değerler kadar doğrudur. Beceri cp'nin sıcaklıkla değişimini, yoğuşmayı (gizli ısı), çiğ noktası/asit yoğuşma alt sınırını, ısı değiştirici tasarımını, alıcı tarafta ısının kullanılabilirliğini ya da kayıpları modellemez; çıkış sıcaklığının ulaşılabilir olup olmadığını kullanıcı belirler. η, akıştan çekilebilecek duyulur ısının geri kazanılan yüzdesidir.

Birimler: ṁ kg/s, cp kJ/(kg·K), sıcaklıklar °C (fark K ile aynıdır; iki sıcaklık aynı ölçekte K olarak da verilebilir), η %, Q kW (= kJ/s), yıllık saat h, yıllık enerji MWh (= kW × h / 1000). Birim dönüşümü yoktur; başka birimle verilen değer aynı formülle hesaplanır ve birimi kullanıcının sorumluluğundadır.

Zincirdeki yeri (uygulama 015-04): `csv-table-read` → `heat-recovery-potential` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "mass_flow_column": ad, "cp_column": ad, "inlet_column": ad, "outlet_column": ad, "efficiency": {"column": ad} | {"constant": ondalık metin}, "output_column": ad, "decimals": 0–8 tam sayı, "annual": {"hours": {"column": ad} | {"constant": ondalık metin}, "column": ad, "decimals": 0–8 tam sayı}}`; `efficiency` ve `annual` isteğe bağlıdır, diğer yedi alan zorunludur; başka alan yok.

- `efficiency` verilmezse η = 100 alınır. Verilirse nesnede tam olarak bir alan (`column` ya da `constant`) bulunur, başka alan yok.
- `annual` verilirse içinde tam olarak `hours`, `column` ve `decimals` alanları bulunur, başka alan yok; `hours` nesnesinde tam olarak bir alan (`column` ya da `constant`).
- `null` hiçbir alanda geçerli değildir; istenmeyen isteğe bağlı alan hiç yazılmaz.

## Parametreler

- Bütün sütun adları boş olmayan JSON metinleridir. Girdi sütunları (`mass_flow_column`, `cp_column`, `inlet_column`, `outlet_column` ve varsa `efficiency.column`, `annual.hours.column`) birbirinden farklıdır ve tabloda vardır. Çıkış sütunları (`output_column` ve varsa `annual.column`) birbirinden farklıdır ve tabloda yoktur.
- `efficiency.constant` ve `annual.hours.constant` JSON metnidir (JSON sayısı geçersiz), ondalık metin desenine uyar ve aşağıdaki aralıktadır; satır olmasa da doğrulanır.
- `decimals` ve `annual.decimals` JSON tam sayısıdır, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Geçerlilik kuralları (satır başına)

- ṁ: ondalık metin, ṁ ≥ 0 (`0` geçerlidir ve Q = 0 verir).
- cp: ondalık metin, cp > 0.
- T_giriş, T_çıkış: ondalık metin; eksi değer geçerlidir (`-20`).
- T_çıkış ≤ T_giriş olmalıdır. T_çıkış > T_giriş olan tek bir satır (akış ısı veriyor değil, ısı alıyor demektir; çoğunlukla sütunlar ters seçilmiştir) bütün girdiyi INVALID_INPUT yapar; beceri eksi Q ya da 0 yazmaz. T_çıkış = T_giriş ise Q = 0.
- η (sütun ya da sabit): ondalık metin, 0 ≤ η ≤ 100.
- Yıllık saat (sütun ya da sabit): ondalık metin, 0 ≤ saat ≤ 8784 (artık yıl 366 × 24).

## Hesap

- Q = ṁ × cp × (T_giriş − T_çıkış) × η / 100, kesin kesirle (Fraction ya da hiçbir ara adımı yuvarlamayan eşdeğeri; kayan nokta yok).
- E = Q × saat / 1000 (yalnız `annual` verilmişse), **yuvarlanmamış kesin Q'dan**; yuvarlanmış Q'dan türetilmez.
- Q `decimals`, E `annual.decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `850.5`→`851`, `0.25`→`0.3`) birer kez yuvarlanır ve her zaman tam o sayıda kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz). Sonuçlar ≥ 0'dır; negatif sıfır yazılmaz (`0.00`).
- Yuvarlanmış Q ya da E'nin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Satırlar bağımsızdır; aynı akış adı birden çok satırda gelirse her biri ayrı hesaplanır; anahtar ya da yinelenme denetimi ve toplama yoktur (toplam gerekiyorsa zincirde `table-group-sum` kullanılır).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`, ardından (varsa) `annual.column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır (parametreler yine doğrulanır; adı geçen sütunlar tabloda olmalıdır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e3`, `75%` geçersizdir. η yüzde sayısı olarak verilir (`75`, `0.75` değil; `0.75` geçerli ama %0.75 demektir).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (verim ve yıllık saat sütundan; Q `decimals` 2, E `annual.decimals` 0):

Girdi:
`{"table":{"columns":["akis","m","cp","Tg","Tc","eta","saat"],"rows":[["baca","2.5","1.05","180","90","60","6000"],["sogutma","0.8","4.18","85","40","75","8000"],["bypass","1.2","1.02","250","250","80","7000"],["soguk","0.35","1.1","-5","-20","50","8760"],["yedek","3","1","120.5","100","100","0"]]},"mass_flow_column":"m","cp_column":"cp","inlet_column":"Tg","outlet_column":"Tc","efficiency":{"column":"eta"},"output_column":"Q_kW","decimals":2,"annual":{"hours":{"column":"saat"},"column":"E_MWh","decimals":0}}`

Hesap:
- baca: 2.5 × 1.05 × 90 × 60/100 = 141.75 → `141.75`; E = 141.75 × 6000/1000 = 850.5, tam yarı → `851`.
- sogutma: 0.8 × 4.18 × 45 × 0.75 = 112.86 → `112.86`; E = 902.88 → `903`.
- bypass: ΔT = 0 → `0.00`; `0`.
- soguk: ΔT = −5 − (−20) = 15; 0.35 × 1.1 × 15 × 0.5 = 2.8875 → `2.89`; E = 2.8875 × 8760/1000 = 25.2945 → `25`.
- yedek: 3 × 1 × 20.5 × 1 = 61.5 → `61.50`; saat 0 → E = 0 → `0`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["akis","m","cp","Tg","Tc","eta","saat","Q_kW","E_MWh"],"rows":[["baca","2.5","1.05","180","90","60","6000","141.75","851"],["sogutma","0.8","4.18","85","40","75","8000","112.86","903"],["bypass","1.2","1.02","250","250","80","7000","0.00","0"],["soguk","0.35","1.1","-5","-20","50","8760","2.89","25"],["yedek","3","1","120.5","100","100","0","61.50","0"]]}}}`, çıkış 0.

Örnek 2 (`efficiency` ve `annual` yok → η = 100, yalnız Q; `decimals` 1; denetlenmeyen boş hücre):

Girdi:
`{"table":{"columns":["kod","debi","cp","giris","cikis","not"],"rows":[["A","1.5","2.1","150","70",""],["B","0.25","1","101","100","x"],["C","10","0.9","60","59.995",""]]},"mass_flow_column":"debi","cp_column":"cp","inlet_column":"giris","outlet_column":"cikis","output_column":"Q","decimals":1}`

Hesap:
- A: 1.5 × 2.1 × 80 = 252 → `252.0`.
- B: 0.25 × 1 × 1 = 0.25, tam yarı → `0.3` (yarımda çift kuralı `0.2` verirdi; bu yanlıştır).
- C: 10 × 0.9 × 0.005 = 0.045 → `0.0`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["kod","debi","cp","giris","cikis","not","Q"],"rows":[["A","1.5","2.1","150","70","","252.0"],["B","0.25","1","101","100","x","0.3"],["C","10","0.9","60","59.995","","0.0"]]}}}`, çıkış 0.

Örnek 3 (sabit verim ve sabit yıllık saat; Q `decimals` 2, E `annual.decimals` 1):

Girdi:
`{"table":{"columns":["akis","m","cp","Tg","Tc"],"rows":[["F1","2","1.2","90","40"]]},"mass_flow_column":"m","cp_column":"cp","inlet_column":"Tg","outlet_column":"Tc","efficiency":{"constant":"50"},"output_column":"Q_kW","decimals":2,"annual":{"hours":{"constant":"8000"},"column":"E_MWh","decimals":1}}`

Hesap: Q = 2 × 1.2 × 50 × 50/100 = 60 → `60.00`; E = 60 × 8000/1000 = 480 → `480.0`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["akis","m","cp","Tg","Tc","Q_kW","E_MWh"],"rows":[["F1","2","1.2","90","40","60.00","480.0"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["akis","m","cp","Tg","Tc","eta","saat","Q_kW","E_MWh"],"rows":[]}}}`, çıkış 0.

Örnek 5 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- baca satırında `Tc` `"190"` (T_çıkış > T_giriş); `m` `"-2.5"`; `cp` `"0"`; `eta` `"101"`; `saat` `"8785"`; herhangi bir adı geçen hücre `""`.
- `"efficiency":{"constant":"-1"}`, `"efficiency":{"constant":60}` (JSON sayısı), `"efficiency":null`, `"efficiency":{"column":"eta","constant":"60"}`.
- `"annual":{"hours":{"column":"saat"},"column":"Q_kW","decimals":0}` (çıkış adları aynı); `"annual":{"hours":{"column":"saat"},"column":"E_MWh"}` (`decimals` yok); `"outlet_column":"Tg"` (giriş sütunuyla aynı); `"output_column":"m"` (tabloda var); `"decimals":9`.
