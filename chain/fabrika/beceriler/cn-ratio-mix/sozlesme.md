# cn-ratio-mix 0.1.0 sözleşmesi

Görev: bileşen satırlarından (yaş kütle, nem, kuru madde bazında karbon ve azot yüzdesi) karışım başına toplam yaş kütleyi, karışım nemini ve C/N oranını hesaplar. Kaynak: kompost karışımı için kütle dengesi genel tanımı; C/N = Σ(Q·(100 − M)·C) / Σ(Q·(100 − M)·N) ve karışım nemi = Σ(Q·M) / ΣQ (ABD Tarım Bakanlığı NRCS, National Engineering Handbook Part 637, Chapter 2 "Composting", ABD hükümeti belgesi, kamu malı; aynı genel formül Cornell Waste Management Institute kompost yayınlarında da geçer). Yalnız tanım ve formül kullanılır; kaynakların metni ve malzeme tabloları (tipik C, N, nem değerleri) kopyalanmaz ve gömülmez, bütün malzeme değerleri istekte verilir. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "mass_column": ad, "moisture_column": ad, "carbon_column": ad, "nitrogen_column": ad, "mix_column": ad, "decimals": 0–8 tam sayı}`; `mix_column` isteğe bağlıdır (yoksa bütün tablo tek karışımdır), diğerleri zorunludur; başka alan yok; verilen bütün sütun adları (4 ya da 5) birbirinden farklıdır.

Kapsam: yalnız karışımın C/N, nem ve toplam yaş kütle hesabı. Hedef C/N'ye ulaşmak için oran çözme (ters problem), hedefe göre işaretleme (table-threshold-flag'in işidir), birim dönüşümü, hacim/yoğunluk, kuru madde ya da toplam C/N sütunlarının ayrıca yazılması kapsam dışıdır.

## Girdi değerleri ve birimler

Bir satır = bir bileşen.

- Yaş kütle m (`mass_column`): kg (birim dönüşümü yoktur; başka bir birim tutarlı verilirse oranlar değişmez, `wet_mass_kg` o birimde olur). Ondalık metin, m ≥ 0. `0` geçerlidir: bileşen toplamlara hiçbir şey katmaz.
- Nem w (`moisture_column`): yaş kütlenin yüzdesi (yaş baz), ondalık metin, 0 ≤ w < 100 (`100` ve üstü geçersiz; `99.99999999` geçerli).
- Karbon C (`carbon_column`): kuru madde bazında kütlece yüzde, ondalık metin, 0 ≤ C ≤ 100.
- Azot N (`nitrogen_column`): kuru madde bazında kütlece yüzde, ondalık metin, 0 < N ≤ 100 (`0` ve `-0` geçersiz).
- C + N toplamı ya da C ≥ N gibi alanlar arası tutarlılık denetlenmez.
- `-0` sıfırdır: m ≥ 0, w ≥ 0 ve C ≥ 0 koşullarını sağlar; N > 0 koşulunu sağlamaz.
- Karışım kimliği (`mix_column`, verilmişse): herhangi bir JSON metni; sayısal denetim yapılmaz. Boş metin `""` ve yalnız boşluklu metin geçerli birer kimliktir (kendi karışımlarını oluşturur). Eşitlik birebir dizgi eşitliğidir: harf duyarlı, kırpma ya da Unicode normalleştirmesi yok (`A` ile `a`, `A` ile `"A "` farklı karışımlardır).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `-1`, `9` geçersiz); satır olmasa da doğrulanır.

## Hesap (karışım başına)

Karışımın bileşenleri i için kuru kütle d_i = m_i · (1 − w_i / 100) ≥ 0 (w < 100 olduğundan d_i > 0 ⇔ m_i > 0).

- `wet_mass_kg` = Σ m_i.
- `moisture_pct` = Σ(m_i · w_i) / Σ m_i.
- `cn_ratio` = Σ(d_i · C_i) / Σ(d_i · N_i).
- Kütle toplamı sıfır olan karışım: karışımın bütün bileşenlerinde m = 0 ise Σ m = 0 ve kuru madde toplamı 0'dır; nem ve C/N tanımsızdır. Karar: böyle bir karışım bütün girdiyi INVALID_INPUT yapar (boş hücre ya da sıfır yazılmaz). Σ m > 0 olan her karışımda payda Σ(d_i · N_i) > 0'dır (N > 0 kuralı), C/N her zaman tanımlıdır; bütün C'ler 0 ise C/N = 0.
- Bütün ara adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik); kayan nokta ve ara yuvarlama yoktur. Toplama sırası sonucu etkilemez.

## Yazım

- Üç sonuç kendi kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; tam yarı yalnız kesin değer tam yarıysa olur: `30.25` → 1 basamakta `30.3`, `half_even` olsaydı `30.2`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `150` → 2 basamakta `150.00`). Sonuçlar ≥ 0'dır; sıfır `0`, `0.00` vb. yazılır, `-0` yazılmaz.
- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi INVALID_INPUT olur (ör. çok sayıda 32 haneli kütlenin toplamı).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur; girdi sütunları taşınmaz. Sütunlar bu sırayla: `mix_column` (yalnız verilmişse, girdideki adıyla), `wet_mass_kg`, `moisture_pct`, `cn_ratio`.
- Satırlar: karışım başına bir satır; karışımlar girdi tablosunda ilk göründükleri sırayla. Kimlik hücresi girdideki metnin aynısıdır. `mix_column` yoksa tek satır.
- Yinelenen anahtar: aynı karışım kimliği birden çok satırda geçerse bu satırlar aynı karışımın bileşenleridir (gruplama budur); birebir aynı bileşen satırı iki kez gelirse iki kez sayılır (tekilleştirme yok). Bileşen adı kavramı yoktur.
- `mix_column` üç sabit addan (`wet_mass_kg`, `moisture_pct`, `cn_ratio`) biriyse girdi geçersizdir (çıkış sütunları birbirinden farklıdır). Sabit adların girdi tablosunda başka bir sütun olarak bulunması sorun değildir.
- Satırsız tablo (`rows` `[]`): satırsız sonuç; sütunlar yukarıdaki gibidir (`mix_column` verilmişse 4, verilmemişse 3). `mix_column` yokken de satırsız tablo sıfır kütleli karışım sayılmaz, hata değildir. `decimals`, adı geçen sütunların varlığı ve ad farklılığı yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); dört sayısal sütunun bütün hücreleri buna uyar. Boş hücre `""`, yalnız boşluklu ya da başı/sonu boşluklu değer (`" 2"`), `+2`, `.5`, `2.`, `1,5`, `1e2`, `%40` desene uymaz ve geçersizdir; eksik değer sıfır sayılmaz, satır atlanmaz.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Nem` ile `nem` farklıdır), kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Yalnız adı geçen sütunların hücreleri denetlenir; diğer sütunların hücreleri (bileşen adı gibi; boş dahil, herhangi bir metin) denetlenmez ve çıkışa taşınmaz.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre ya da tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, kayan nokta yok; aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki kütle, nem, C ve N değerleri yalnız elle hesap için uydurulmuştur; hiçbir kaynaktan ya da malzeme tablosundan alınmamıştır ve sözleşmenin parçası değildir.

Örnek 1 (`mix_column` yok, `decimals` 2):

```json
{"table":{"columns":["bilesen","kg","nem","c","n"],"rows":[["çim","100","80","45","3"],["yaprak","50","40","50","1"]]},
 "mass_column":"kg","moisture_column":"nem","carbon_column":"c","nitrogen_column":"n","decimals":2}
```

- çim: d = 100 · 0.20 = 20; d·C = 900; d·N = 60; m·w = 8000.
- yaprak: d = 50 · 0.60 = 30; d·C = 1500; d·N = 30; m·w = 2000.
- Σm = 150 → `150.00`; nem = 10000 / 150 = 66.666… → `66.67`; C/N = 2400 / 90 = 26.666… → `26.67`.

```json
{"ok":true,"result":{"table":{"columns":["wet_mass_kg","moisture_pct","cn_ratio"],"rows":[["150.00","66.67","26.67"]]}}}
```

Örnek 2 (`mix_column` var, `decimals` 1; ilk görünüş sırası, sıfır kütleli bileşen, iki tam yarı):

```json
{"table":{"columns":["karisim","bilesen","kg","nem","c","n"],"rows":[
  ["B","gübre","20","75","40","2.5"],
  ["A","talaş","10","20","50","0.25"],
  ["B","saman","10.25","10","45","0.5"],
  ["A","mutfak","30","80","40","2"],
  ["A","kül","0","0","0","0.5"],
  ["C","karton","5","10","48.4","1.6"]]},
 "mass_column":"kg","moisture_column":"nem","carbon_column":"c","nitrogen_column":"n","mix_column":"karisim","decimals":1}
```

- B (ilk görünen): gübre d = 20 · 0.25 = 5, d·C = 200, d·N = 12.5, m·w = 1500; saman d = 10.25 · 0.90 = 9.225, d·C = 415.125, d·N = 4.6125, m·w = 102.5. Σm = 30.25 → tam yarı, `half_up` → `30.3` (`half_even` olsaydı `30.2`); nem = 1602.5 / 30.25 = 52.9752… → `53.0`; C/N = 615.125 / 17.1125 = 35.9459… → `35.9`.
- A: talaş d = 8, d·C = 400, d·N = 2, m·w = 200; mutfak d = 6, d·C = 240, d·N = 12, m·w = 2400; kül m = 0, katkı yok. Σm = 40 → `40.0`; nem = 2600 / 40 = 65 → `65.0`; C/N = 640 / 14 = 45.714… → `45.7`.
- C: d = 4.5; nem = 50 / 5 = 10 → `10.0`; C/N = 217.8 / 7.2 = 30.25 → tam yarı → `30.3`; Σm = 5 → `5.0`.

```json
{"ok":true,"result":{"table":{"columns":["karisim","wet_mass_kg","moisture_pct","cn_ratio"],"rows":[
  ["B","30.3","53.0","35.9"],["A","40.0","65.0","45.7"],["C","5.0","10.0","30.3"]]}}}
```

Örnek 3 (satırsız tablo): Örnek 2'nin alanları ve `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["karisim","wet_mass_kg","moisture_pct","cn_ratio"],"rows":[]}}}`; `mix_column` olmadan → `{"ok":true,"result":{"table":{"columns":["wet_mass_kg","moisture_pct","cn_ratio"],"rows":[]}}}`.

Örnek 4 (geçersiz): Örnek 2'de C karışımının tek satırında `kg` `"0"` (kütle toplamı sıfır olan karışım); bir `n` hücresi `"0"` ya da `"-0"`; bir `nem` hücresi `"100"`; bir `c` hücresi `"100.5"` ya da `""`; bir `kg` hücresi `"-1"` ya da `"1,5"`; tabloda `cn_ratio` adlı bir sütun varken `"mix_column":"cn_ratio"`; `"carbon_column":"n"` (iki alanda aynı sütun); `"decimals":9` ya da `"1"` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
