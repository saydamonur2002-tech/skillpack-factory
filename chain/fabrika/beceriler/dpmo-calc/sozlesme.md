# dpmo-calc 0.1.0 sözleşmesi

Görev: her satırda hata sayısı, birim sayısı ve birim başına hata fırsatından birim başına hatayı (DPU), fırsat başına hatayı (DPO) ve milyon fırsatta hatayı (DPMO) hesaplar ve üç sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: Altı Sigma terminolojisindeki genel tanımlar, DPU = D / U, DPO = D / (U·O), DPMO = DPO·10⁶ (D hata, U birim, O birim başına fırsat). Bu tanımlar yalnız tanım ve formüldür, tablo ya da kod içermez; bu oturumda ağ olmadığı için belirli bir kamu malı belgede (ör. bir ABD hükümeti kalite/süreç iyileştirme kılavuzu) yeri doğrulanamadı. Bağlayıcı olan bu sözleşmedeki tanımlardır.

Girdi: `{"table": ortak tablo, "defects_column": ad, "units_column": ad, "opportunities_column": ad}`; dört alan da zorunludur; başka alan yok; üç sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

Kapsam (tek işlev): yalnız DPU, DPO, DPMO. Sigma düzeyi (ters normal dağılım ve 1.5 sigma kayması), verim (yield, e^−DPU), satırların toplanıp tek DPMO verilmesi ve hedefe göre işaretleme bu becerinin işi değildir. Birden çok satırın toplam DPMO'su gerekiyorsa zincirde önce table-group-sum ile hata ve birim·fırsat toplanır.

## Girdi değerleri

- Hata (D, `defects_column`): ondalık metin, tam sayı değerli (`12.0` = 12, `12.5` geçersiz) ve ≥ 0 (`-0` sıfırdır ve geçerlidir).
- Birim (U, `units_column`): ondalık metin, tam sayı değerli ve ≥ 1.
- Fırsat (O, `opportunities_column`, birim başına hata fırsatı): ondalık metin, tam sayı değerli ve ≥ 1. Ondalıklı (ortalama) fırsat sayısı desteklenmez.
- Alanlar arası kural: D ≤ U·O (bir fırsat en çok bir hata verir; DPO ≤ 1). D > U·O ise girdi geçersizdir. D > U geçerlidir (DPU 1'i aşabilir).
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen anahtar denetimi yapılmaz).

## Hesap ve yazım

- Kesin kesir (Python `fractions.Fraction` ya da eşdeğeri): DPU = D / U; DPO = D / (U·O); DPMO = D·1000000 / (U·O). Kayan nokta YASAKTIR.
- Her değer kendi kesin kesrinden doğrudan, tek adımda `half_up` (tam yarıda sıfırdan uzağa) ile sabit kesir basamağına yuvarlanır ve her zaman o kadar basamakla yazılır: `dpu` 4 kesir basamağı, `dpo` 8 kesir basamağı, `dpmo` 2 kesir basamağı. DPMO yuvarlanmış DPO'dan, DPO yuvarlanmış DPU'dan hesaplanmaz. (DPO'nun 8. basamağı DPMO'nun 2. basamağıyla aynı konumdur; bu yüzden `dpo` ve `dpmo` metinleri hep aynı rakamları taşır.)
- Kesir basamağı sayısı sabittir; parametre alınmaz (`decimals` alanı yoktur, verilirse fazla alandır → geçersiz).
- Sonuçlar ≥ 0'dır; negatif sıfır yazılmaz. DPO ≤ 1 ve DPMO ≤ 1000000 olduğundan, DPU ≤ O < 10³² olduğundan 32 tam basamak sınırı aşılamaz; yine de yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir.

## Çıkış

- Girdi sütunları, sırası ve satır sırası aynen korunur. Sona sırasıyla 3 sabit adlı sütun eklenir: `dpu`, `dpo`, `dpmo`.
- Bu 3 addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `DPMO` farklı bir addır).
- Satırsız tablo: yalnız 3 sütun adı eklenir, satırsız sonuç.
- Adı geçmeyen sütunlar denetlenmez; hücreleri (boş ya da sayısal olmayan dahil) aynen taşınır. Yalnız ortak tablo gereği metin olmaları gerekir.
- Zincir: 014-05'te sonraki adım yalnız table-xlsx-write'tır.

## Sınırlar ve geçersiz durumlar

- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre, boşluklu hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; adı geçen üç sütun tabloda vardır.
- Geçersiz: alanlardan birinin eksikliği ya da fazlası; üç addan ikisi aynı; hata < 0 ya da tam sayı değil; birim < 1 ya da tam sayı değil; fırsat < 1 ya da tam sayı değil; hata > birim·fırsat; sabit çıkış adlarından biri tabloda var.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde ve süreçte bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (üç hat; sonsuz ondalıklı kesir; sıfır hata):

Girdi: `{"table":{"columns":["hat","hata","birim","firsat"],"rows":[["H1","12","400","5"],["H2","7","300","3"],["H3","0","50","10"]]},"defects_column":"hata","units_column":"birim","opportunities_column":"firsat"}`

- H1: DPU = 12/400 = 0.03 → `0.0300`; DPO = 12/2000 = 0.006 → `0.00600000`; DPMO = 6000 → `6000.00`.
- H2: DPU = 7/300 = 0.023333… → `0.0233`; DPO = 7/900 = 0.0077777… → `0.00777778`; DPMO = 7000000/900 = 7777.777… → `7777.78`.
- H3: hepsi sıfır → `0.0000`, `0.00000000`, `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","hata","birim","firsat","dpu","dpo","dpmo"],"rows":[["H1","12","400","5","0.0300","0.00600000","6000.00"],["H2","7","300","3","0.0233","0.00777778","7777.78"],["H3","0","50","10","0.0000","0.00000000","0.00"]]}}}`

Örnek 2 (tam yarıda yuvarlama; DPU > 1; `6.0` tam sayı sayılır):

Girdi: `{"table":{"columns":["D","U","O"],"rows":[["1","32","5"],["1","512","1"],["9","4","6"],["6.0","10","1"]]},"defects_column":"D","units_column":"U","opportunities_column":"O"}`

- 1/32/5: DPU = 0.03125 → `0.0313` (tam yarı, yukarı); DPO = 1/160 = 0.00625 → `0.00625000`; DPMO = 6250 → `6250.00`.
- 1/512/1: DPU = DPO = 0.001953125 → `0.0020` ve `0.00195313` (tam yarı, yukarı); DPMO = 1953.125 → `1953.13`.
- 9/4/6: DPU = 2.25 → `2.2500`; DPO = 9/24 = 0.375 → `0.37500000`; DPMO = 375000 → `375000.00`.
- 6.0/10/1: DPU = DPO = 0.6 → `0.6000`, `0.60000000`; DPMO = 600000 → `600000.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["D","U","O","dpu","dpo","dpmo"],"rows":[["1","32","5","0.0313","0.00625000","6250.00"],["1","512","1","0.0020","0.00195313","1953.13"],["9","4","6","2.2500","0.37500000","375000.00"],["6.0","10","1","0.6000","0.60000000","600000.00"]]}}}`

Örnek 3 (geçersiz, her biri tek başına INVALID_INPUT, çıkış 2): birim `0`; fırsat `2.5`; hata `-1`; hata `7`, birim `2`, fırsat `3` (7 > 6); hata hücresi `""`; `units_column` ile `opportunities_column` aynı ad; tabloda `dpmo` adlı sütun var; fazladan `"decimals": 2` alanı.
