# pump-power-calc 0.1.0 sözleşmesi

Görev: her satırda debi, toplam basma yüksekliği, pompa verimi ve isteğe bağlı motor verimiyle istekte verilen akışkan yoğunluğundan hidrolik gücü, mil gücünü ve şebekeden çekilen gücü (kW), çalışma süresi sütunu verilmişse enerjiyi (kWh) hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: hidrolik güç tanımı P_h = ρ · g · Q · H (genel fizik; pompa sistemleri için ABD Enerji Bakanlığı, Improving Pumping System Performance: A Sourcebook for Industry, ABD hükümeti belgesi, kamu malı); standart yerçekimi ivmesi g_n = 9.80665 m/s², 3. CGPM (1901) kararıyla kesin tanımlı değer (NIST SP 330, SI Birim Sistemi, ABD hükümeti belgesi, kamu malı). Mil gücü = P_h / η_p ve çekilen güç = P_h / (η_p · η_m) verimin tanımıdır (çıkış gücü / giriş gücü). Kod alınmamıştır; yalnız tanım ve formül. (ISO 9906 gibi telifli standartların tabloları kullanılmamıştır.)

Girdi: `{"table": ortak tablo, "flow_column": ad, "head_column": ad, "pump_efficiency_column": ad, "motor_efficiency_column": ad, "hours_column": ad, "density": ondalık metin, "decimals": 0–8 tam sayı}`; `motor_efficiency_column` ve `hours_column` isteğe bağlı ve birbirinden bağımsızdır, diğer altı alan zorunludur (`density` için varsayılan yoktur); başka alan yok (ör. `gravity` alanı geçersizdir, g sabittir); verilen bütün sütun adları birbirinden farklıdır.

Kapsam: yalnız bir satırın güç ve enerji hesabı. Basma yüksekliğinin boru kayıplarından hesabı (hazen-williams-headloss vb.), pompa eğrisi, verimin debiyle değişimi, birim dönüşümü (L/s, gpm, ft), enerji bedeli ve toplamlar kapsam dışıdır (toplam table-group-sum'ın, bedel table-column-multiply'ın, birim dönüşümü table-column-multiply/divide'ın işidir).

## Girdi değerleri ve birimler

- Debi Q (`flow_column`): m³/h, ondalık metin, Q ≥ 0 (`0` geçerlidir: duran pompa, bütün sonuçlar sıfır).
- Toplam basma yüksekliği H (`head_column`): m (akışkan sütunu metresi), ondalık metin, H ≥ 0.
- Pompa verimi η_p (`pump_efficiency_column`): birimsiz oran (yüzde değil: %75 için `0.75`), ondalık metin, 0 < η_p ≤ 1 (`1` dahil; `0`, `-0` ve `1.01` geçersiz).
- Motor verimi η_m (`motor_efficiency_column`): birimsiz oran, 0 < η_m ≤ 1. Alan verilmezse her satırda η_m = 1. Alan verilmişse o sütunun her hücresi geçerli bir η_m olmalıdır: boş hücre `""` varsayılan 1 sayılmaz, geçersizdir.
- Çalışma süresi t (`hours_column`): saat, ondalık metin, t ≥ 0. Alan verilmişse her hücre geçerli olmalıdır (boş hücre geçersiz).
- Yoğunluk ρ (`density`): kg/m³, JSON metni olarak ondalık metin (ör. `"1000"`, `"998.2"`; `1000` sayı olarak geçersiz), ρ > 0; bütün satırlara aynı değer uygulanır; satır olmasa da doğrulanır.
- g = 9.80665 m/s², kesin ve sabittir; girdiyle değiştirilemez.
- `-0` sıfırdır: Q ≥ 0, H ≥ 0, t ≥ 0 koşullarını sağlar; > 0 koşullarını (verimler, ρ) sağlamaz.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.
- İsteğe bağlı sütun alanı verilirse JSON metni olmalıdır; `null` geçersizdir (alan yok sayılmaz).

## Hesap (satır başına)

- `hydraulic_kw` = P_h = ρ · 9.80665 · Q · H / 3600 / 1000 (Q m³/h'den m³/s'ye 3600'e bölünür, W'tan kW'a 1000'e bölünür).
- `shaft_kw` = P_h / η_p.
- `input_kw` = P_h / (η_p · η_m) (motor verimi yoksa `shaft_kw` ile aynı kesin değerdir).
- `energy_kwh` = (P_h / (η_p · η_m)) · t (yalnız `hours_column` verilmişse).
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik; bölmeler sonlu ondalık bağlamına yapılmaz); kayan nokta ve ara yuvarlama yoktur. `shaft_kw`, `input_kw` ve `energy_kwh` yuvarlanmamış kesin P_h'den hesaplanır, yazılan hücrelerden değil.

## Yazım

- Her sonuç kendi kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `0.980665` → 5 basamakta `0.98067`, `half_even` olsaydı `0.98066`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1.96133` → 2 basamakta `1.96`). Sonuçlar ≥ 0'dır; sıfır ya da sıfıra yuvarlanan değer `0`, `0.00` vb. yazılır, `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi INVALID_INPUT olur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`36.0` yine `36.0`), ardından bu sırayla `hydraulic_kw`, `shaft_kw`, `input_kw`, ve `hours_column` verilmişse `energy_kwh`. Satır sayısı ve sırası değişmez.
- Eklenecek sütun adları girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir (harf duyarlı: `Shaft_kW` adlı sütun sorun değildir). `hours_column` verilmemişken tabloda `energy_kwh` adlı sütun bulunması sorun değildir.
- Satırlar bağımsızdır: anahtar ya da gruplama yoktur; aynı pompa adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız yeni sütun adları (3 ya da 4) eklenir, `rows` boş dizi kalır. `density`, `decimals`, adı geçen sütunların varlığı, ad farklılığı ve yeni adların tabloda olmaması yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem `density` buna uyar. Boş hücre `""`, yalnız boşluklu ya da başı/sonu boşluklu değer (`" 36"`), `+36`, `.5`, `36.`, `0,8`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Q` ile `q` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Yalnız adı geçen sütunların hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir metin) denetlenmez ve aynen kopyalanır.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, kayan nokta yok; aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (motor verimi ve süre sütunu var, ρ = 998.2, `decimals` 3):

```json
{"table":{"columns":["pompa","q","h","etap","etam","saat"],"rows":[["P1","36","10","0.8","0.9","10"],["P2","120","25","0.75","0.95","8"]]},"flow_column":"q","head_column":"h","pump_efficiency_column":"etap","motor_efficiency_column":"etam","hours_column":"saat","density":"998.2","decimals":3}
```

ρ · g = 998.2 · 9.80665 = 9788.99803.

- P1: P_h = 9788.99803 · 36 · 10 / 3 600 000 = 9788.99803 / 10 000 = 0.978899803 → `0.979`; mil = 0.978899803 / 0.8 = 1.22362475375 → `1.224`; çekilen = 0.978899803 / 0.72 = 1.3595830597… → `1.360`; enerji = 1.3595830597… · 10 = 13.595830597… → `13.596`.
- P2: P_h = 9788.99803 · 120 · 25 / 3 600 000 = 9788.99803 / 1200 = 8.1574983583… → `8.157`; mil = 8.1574983583… / 0.75 = 10.876664477… → `10.877`; çekilen = 8.1574983583… / 0.7125 = 11.449120502… → `11.449`; enerji = 11.449120502… · 8 = 91.592964023… → `91.593`.

```json
{"ok":true,"result":{"table":{"columns":["pompa","q","h","etap","etam","saat","hydraulic_kw","shaft_kw","input_kw","energy_kwh"],"rows":[["P1","36","10","0.8","0.9","10","0.979","1.224","1.360","13.596"],["P2","120","25","0.75","0.95","8","8.157","10.877","11.449","91.593"]]}}}
```

Örnek 2 (isteğe bağlı sütunlar yok → η_m = 1, `energy_kwh` yok; ρ = 1000, `decimals` 5, tam yarı ve sıfır debi):

```json
{"table":{"columns":["id","debi","hm","eta"],"rows":[["a","360","1","0.5"],["b","0","12","0.7"]]},"flow_column":"debi","head_column":"hm","pump_efficiency_column":"eta","density":"1000","decimals":5}
```

- a: P_h = 1000 · 9.80665 · 360 · 1 / 3 600 000 = 0.980665 → tam yarı, `half_up` → `0.98067`; mil = 0.980665 / 0.5 = 1.96133 → `1.96133`; çekilen = 1.96133 / 1 → `1.96133`.
- b: Q = 0 → bütün sonuçlar 0 → `0.00000`.

```json
{"ok":true,"result":{"table":{"columns":["id","debi","hm","eta","hydraulic_kw","shaft_kw","input_kw"],"rows":[["a","360","1","0.5","0.98067","1.96133","1.96133"],["b","0","12","0.7","0.00000","0.00000","0.00000"]]}}}
```

Örnek 3 (satırsız tablo): Örnek 2'nin alanları ve `{"table":{"columns":["id","debi","hm","eta"],"rows":[]},...}` → `{"ok":true,"result":{"table":{"columns":["id","debi","hm","eta","hydraulic_kw","shaft_kw","input_kw"],"rows":[]}}}`.

Örnek 4 (geçersiz): Örnek 1'de bir `etap` hücresi `"0"`, `"1.01"` ya da `"80"` (yüzde yazımı) ise; bir `etam` ya da `saat` hücresi `""` ise; bir `q` hücresi `"-1"` ise; `"density"` alanı yoksa, `"0"` ise ya da `998.2` (JSON sayısı) ise; `"motor_efficiency_column":null` ise; `"hours_column":"q"` ise (aynı sütun iki kez); `"gravity":"9.81"` alanı eklenmişse; ya da tabloda `input_kw` adlı bir sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
