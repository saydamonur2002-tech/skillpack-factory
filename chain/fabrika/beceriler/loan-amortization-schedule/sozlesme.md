# loan-amortization-schedule 0.1.0 sözleşmesi

Görev: kredi tablosundaki her kredi için anapara, dönem faiz oranı ve vadeden eşit taksitli (annüite) ödeme planını kuruş yuvarlamasıyla üretir ve kredi başına her dönem bir satır olan yeni bir tablo döndürür. Kaynak: eşit taksitli kredi (annüite) formülü genel finans bilgisidir, taksit = P·i / (1 − (1 + i)^−n); kamu malı dayanak: ABD 12 CFR Part 1026 (Regulation Z, CFPB; federal düzenleme, kamu malı) Ek J'deki aktüeryal yöntem: her ödeme önce kalan borca işleyen dönem faizine, kalanı anaparaya sayılır; eşit ödemeli durumda Ek J genel denkleminin çözümü yukarıdaki formüldür. Yuvarlama ve son taksit düzeltmesi bu sözleşmenin kuralıdır (kaynaktan alınmamıştır). Faiz oranı, vade ve basamak beceriye gömülmez; hepsi girdidir. Hiçbir banka tablosu kopyalanmaz.

Girdi: `{"table": ortak tablo, "loan_id_column": ad, "principal_column": ad, "rate_column": ad, "periods_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur, başka alan yok; dört sütun adı birbirinden farklıdır.

- Bir satır = bir kredi. Tek işlev: yalnız ödeme planı üretilir; masraf, sigorta, dosya ücreti, harç, ara ödeme, erken kapama, değişken faiz, ödemesiz dönem ve yıllık orandan dönem oranına dönüşüm yoktur. Bunlar zincirde ayrı adımdır (ör. yıllık yüzde oranı `table-column-divide` ile önceden dönem oranına çevrilir).
- Birimler: anapara ve bütün para çıkışları girdideki para birimindedir; dönüşüm yoktur. Dönem aylık, üç aylık vb. olabilir; beceri dönem süresini bilmez, oran dönem başınadır.
- `principal_column` (P): ondalık metin, > 0, ve değerce en çok `decimals` kesir basamağı taşır (P × 10^`decimals` tam sayıdır). `decimals` 2 iken `1000.50` ve `1000.5` geçerli, `1000.005` geçersiz; `decimals` 0 iken `1000.0` geçerli, `1000.5` geçersiz.
- `rate_column` (i): **dönem başına oran, yüzde değil** (%1 → `0.01`; `1` = %100). Ondalık metin, 0 ≤ i ≤ 1. `0` (ve `0.0`, `-0`) faizsiz kredidir.
- `periods_column` (n): dönem sayısı; ondalık metin, tam sayı değerli (`12.0` tam sayıdır ve 12 sayılır; `12.5` geçersiz), 1 ≤ n ≤ 600.
- Toplam çıkış satırı (bütün kredilerin n toplamı) en çok 6000'dir; aşarsa girdi geçersizdir.
- `loan_id_column` (kimlik): boş olmayan metin, en çok 64 karakter (Unicode kod noktası); hücreye birebir yazılır. Kimlikler tablo içinde birbirinden farklıdır: eşitlik birebir dizgi eşitliğidir (harf duyarlı, kırpma yok; `K1`, `k1` ve `" K1"` üç ayrı kimliktir). Yinelenen kimlik girdiyi geçersiz kılar. Yalnız boşluktan oluşan kimlik (ör. `" "`) boş değildir, geçerlidir. Kimlik sayısal denetlenmez.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8, ve satır olmasa da doğrulanır.

Hesap (kesin; kayan nokta yok; kuvvetler ve bölmeler `Fraction` ile tam rasyonel, ondalık metinler doğrudan kesre çevrilir):

- Yuvarlama `R(x)`: `decimals` = d kesir basamağına `half_up` (tam yarıda sıfırdan uzağa; bütün değerler ≥ 0 olduğundan R(x) = ⌊x·10^d + 1/2⌋ / 10^d): `1.005`→`1.01`, `6.6998`→`6.70`, `333.333…`→`333.33`.
- Taksit A: i > 0 ise A = R( P·i / (1 − (1 + i)^−n) ), (1 + i)^−n tam kesir olarak hesaplanır (eşdeğer biçim P·i·(1+i)^n / ((1+i)^n − 1)); i = 0 ise A = R(P / n). R'den önce hiçbir ara yuvarlama yapılmaz.
- Plan: B₀ = P. k = 1 … n için:
  - faiz Iₖ = R(Bₖ₋₁ × i) (Bₖ₋₁ × i kesin çarpımdır; i = 0 ise Iₖ = 0);
  - k < n ise: taksit Tₖ = A; anapara payı Cₖ = A − Iₖ; kalan Bₖ = Bₖ₋₁ − Cₖ;
  - **son dönem (k = n) düzeltmesi:** anapara payı Cₙ = Bₙ₋₁ (kalan borcun tamamı); taksit Tₙ = Iₙ + Bₙ₋₁; kalan Bₙ = 0. Son taksit A'dan büyük, küçük ya da eşit olabilir; n = 1 ise tek satırın taksiti I₁ + P'dir.
- Sonuç olarak her kredide Σ Cₖ = P tam olarak, Bₙ = 0 ve Σ Tₖ = Σ Iₖ + P'dir. P, A ve Iₖ 10^−d'nin katı olduğundan bütün çıkış değerleri d basamakta kesindir; plan içinde ikinci bir yuvarlama yoktur.
- **Negatif kalan:** A yukarı yuvarlandığında (özellikle küçük `decimals` ya da küçük P ile) son dönemden önce bir k < n için Bₖ < 0 olursa girdi geçersizdir (INVALID_INPUT; kısmi plan yazılmaz, kırpma ya da taksit küçültme yapılmaz). Bₖ = 0 olup sonraki dönemlerin bu kurala takılmaması mümkündür (ör. A = 0 ya da kalan tam son dönemden önce biter ve son taksit `0` olur); bu durum geçerlidir. i > 0 iken R monoton olduğundan A ≥ I₁ ≥ Iₖ ve Cₖ ≥ 0 olur; Cₖ < 0 çıkamaz.
- 32 tam basamak sınırı: herhangi bir çıkış değeri (taksit dahil; n = 1 ve i = 1 iken taksit 2P'dir) 32'den fazla tam basamak taşıyorsa bütün girdi geçersizdir.

Çıkış:

- Yeni tablo, sütunlar sırasıyla: `loan_id_column` (girdideki adıyla), `period`, `payment`, `interest`, `principal_paid`, `balance`. Girdinin diğer sütunları taşınmaz (gerekirse zincirde `table-join` ile kimlik üzerinden birleştirilir). Sabit adların girdi tablosunda bulunması sorun değildir, ama `loan_id_column` sabit adlardan biriyse girdi geçersizdir (çıkış sütunları birbirinden farklıdır).
- Satır sırası: krediler girdi tablosundaki sırayla; her kredinin satırları `period` 1'den n'ye artan sırayla, ardışık.
- `period`: 1'den başlayan ondalıksız tam sayı metni (`1`, `2`, … `600`; baştaki sıfır yok).
- `payment` (Tₖ), `interest` (Iₖ), `principal_paid` (Cₖ), `balance` (Bₖ): her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `10`, `10.00`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.51`); negatif sıfır yazılmaz (`0.00`).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Satırsız tablo: `decimals` doğrulanır, sonuç altı sütunlu satırsız tablodur.

Ortak kurallar:

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir, `0012` = 12). Boş hücre, baştaki/sondaki boşluk, `+`, virgül, binlik ayraç, `%` işareti ve üslü gösterim geçersizdir.
- Sütun adı birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad (ör. `" "`) tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. Adı geçen dört sütun tabloda vardır.
- Adı geçmeyen sütunlar denetlenmez (boş hücre, sayı olmayan metin dahil) ve çıkışa taşınmaz; yalnız ortak tablo şeması gereği her hücre JSON metnidir.
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre ya da tek bir kredi (negatif kalan, 32 basamak aşımı dahil) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — P = 1000, i = 0.01 (dönem başına %1), n = 3, `decimals` 2 (yalnız örnek değerleri):

```json
{"table":{"columns":["kredi","anapara","oran","vade"],"rows":[["K1","1000","0.01","3"]]},
 "loan_id_column":"kredi","principal_column":"anapara","rate_column":"oran","periods_column":"vade","decimals":2}
```

Hesap:
- (1.01)³ = 1.030301; A = 1000 × 0.01 × 1.030301 / 0.030301 = 10.30301 / 0.030301 = 340.02211… → `340.02`.
- k = 1: I = 1000 × 0.01 = 10 → `10.00`; C = 340.02 − 10.00 = 330.02; B = 669.98.
- k = 2: I = 669.98 × 0.01 = 6.6998 → `6.70`; C = 333.32; B = 336.66.
- k = 3 (son): I = 3.3666 → `3.37`; C = 336.66; T = 3.37 + 336.66 = 340.03 (A'dan 0.01 fazla); B = 0.
- Denetim: 330.02 + 333.32 + 336.66 = 1000.00.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kredi","period","payment","interest","principal_paid","balance"],
 "rows":[["K1","1","340.02","10.00","330.02","669.98"],
         ["K1","2","340.02","6.70","333.32","336.66"],
         ["K1","3","340.03","3.37","336.66","0.00"]]}}}
```

Örnek 2 — iki kredi, tam yarıda yuvarlama ve faizsiz kredi; fazladan `not` sütunu taşınmaz; `decimals` 2:

```json
{"table":{"columns":["id","P","i","n","not"],
 "rows":[["A","100.50","0.01","2",""],["B","100","0","3.0","x"]]},
 "loan_id_column":"id","principal_column":"P","rate_column":"i","periods_column":"n","decimals":2}
```

Hesap:
- `A`: (1.01)² = 1.0201; A = 100.5 × 0.01 × 1.0201 / 0.0201 = 1.025201 / 0.0201 = 51.0050248… → `51.01`. k = 1: I = 100.5 × 0.01 = 1.005 → `1.01` (tam yarı, yukarı); C = 50.00; B = 50.50. k = 2 (son): I = 0.505 → `0.51` (tam yarı); C = 50.50; T = 0.51 + 50.50 = 51.01; B = 0.
- `B`: i = 0, n = `3.0` = 3; A = R(100 / 3) = R(33.333…) = `33.33`. k = 1: I = 0, C = 33.33, B = 66.67. k = 2: C = 33.33, B = 33.34. k = 3 (son): C = 33.34, T = 33.34 (A'dan 0.01 fazla), B = 0.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["id","period","payment","interest","principal_paid","balance"],
 "rows":[["A","1","51.01","1.01","50.00","50.50"],
         ["A","2","51.01","0.51","50.50","0.00"],
         ["B","1","33.33","0.00","33.33","66.67"],
         ["B","2","33.33","0.00","33.33","33.34"],
         ["B","3","33.34","0.00","33.34","0.00"]]}}}
```

Örnek 3 — `decimals` 0 (tam lira): tablo `{"columns":["k","p","r","v"],"rows":[["Z","1000","0","3"]]}`, sütunlar `k`/`p`/`r`/`v`. A = R(333.333…) = 333. k = 1: C = 333, B = 667; k = 2: C = 333, B = 334; k = 3 (son): C = 334, T = 334, B = 0. Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["k","period","payment","interest","principal_paid","balance"],
 "rows":[["Z","1","333","0","333","667"],["Z","2","333","0","333","334"],["Z","3","334","0","334","0"]]}}}
```

Örnek 4 — kalan son dönemden önce sıfırlanır (geçerli): P = `2`, i = `0`, n = `3`, `decimals` 0. A = R(0.666…) = 1. k = 1: B = 1; k = 2: B = 0; k = 3 (son): C = 0, T = 0, B = 0. Satırlar (kimlik `Q`): `["Q","1","1","0","1","1"]`, `["Q","2","1","0","1","0"]`, `["Q","3","0","0","0","0"]`.

Örnek 5 — satırsız tablo `{"columns":["id","P","i","n"],"rows":[]}`, `decimals` 2 → `{"ok":true,"result":{"table":{"columns":["id","period","payment","interest","principal_paid","balance"],"rows":[]}}}`.

Örnek 6 — negatif kalan (geçersiz): P = `3`, i = `0`, n = `5`, `decimals` 0. A = R(0.6) = 1; B₁ = 2, B₂ = 1, B₃ = 0, B₄ = −1 < 0 (k = 4 < n) → ortak hata, çıkış 2.

Geçersiz örnekler (her biri ortak hata, çıkış 2): oran `"1.5"`, `"-0.01"`, `"%1"` ya da `""`; vade `"0"`, `"601"`, `"12.5"`; anapara `"0"`, `"-100"`, `decimals` 2 iken `"100.005"`; yinelenen kimlik (`"K1"` iki kez) ya da boş kimlik `""`; 65 karakterlik kimlik; vadeler toplamı 6000'i aşan tablo (ör. 11 kredi × 600); `decimals` `9`, `-1`, `2.0` ya da `"2"` (satırsız tabloda da); `loan_id_column` `"balance"`; iki alanda aynı sütun adı; tabloda olmayan sütun adı; fazladan alan (ör. `"fee"`).
