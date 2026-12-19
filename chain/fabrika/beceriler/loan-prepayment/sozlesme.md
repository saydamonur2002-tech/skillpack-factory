# loan-prepayment 0.1.0 sözleşmesi

Görev: her satırda (bir kredi) kalan anapara, işlemiş faiz ve erken ödeme komisyonu oranından tam erken kapamada ödenecek komisyonu ve kapama tutarını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: genel kredi matematiğinin kamuya açık erken kapama tanımı (kapama tutarı = kalan anapara + kapama gününe dek işlemiş faiz + erken ödeme komisyonu; komisyon kalan anapara üzerinden bir oranla bulunur); "payoff amount" ve "prepayment penalty" kavramları ABD Tüketici Finansal Koruma Bürosu'nun (CFPB) kamu malı tüketici açıklamalarında aynı biçimde anlatılır. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "id_column": ad, "balance_column": ad, "accrued_column": ad, "fee_rate": ondalık metin | "fee_rate_column": ad, "fee_column": ad, "total_column": ad, "decimals": tam sayı}`; `fee_rate` ile `fee_rate_column`'dan tam olarak biri bulunur (ikisi birden ya da hiçbiri geçersiz), diğer bütün alanlar zorunludur, başka alan yok.

## Kapsam

- Yalnız tam (bütün kalan anaparanın) erken kapaması hesaplanır. İşlemiş faiz girdidir; kullanıcı ya da zincirdeki önceki adım (ör. day-count-accrual) hesaplar, beceri faiz hesaplamaz.
- Kapsam dışı: kısmi erken ödeme, yasal komisyon tavanları, vadeye, faiz türüne (sabit/değişken) ya da kalan süreye göre komisyon oranı seçimi, kalan taksitlerin ya da ödeme planının yeniden hesabı, vergi, sigorta ve başka masraflar. Oranlar kodda sabit değildir, istekte ya da tabloda verilir.
- Beceri kredi, yatırım, faiz mevzuatı ya da hukuki görüş vermez; verilen komisyon oranının bir sözleşmeye ya da mevzuata uygunluğunu denetlemez.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma yok, harf duyarlı; yalnız `""` boş sayılır, yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- Girdi sütunları (`id_column`, `balance_column`, `accrued_column` ve verilmişse `fee_rate_column`) tabloda vardır ve birbirinden farklıdır. İki yeni sütun (`fee_column`, `total_column`) tabloda yoktur ve birbirinden farklıdır.
- Kimlik hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik geçersiz).
- Kalan anapara ondalık metin ve ≥ 0. İşlemiş faiz ondalık metin ve ≥ 0.
- Komisyon oranı kesirdir (`0.02` = %2), ondalık metin ve 0 ≤ oran ≤ 1 (`0` ve `1` geçerli; `1.0001`, `-0.01` geçersiz). `fee_rate` istekte JSON metnidir (`0.02` sayısı geçersiz, `"0.02"` geçerli) ve satır olmasa da doğrulanır; `fee_rate_column` verilmişse her satırın hücresi aynı kurala uyar ve satırlar farklı oran kullanabilir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve ≥ 0 kuralını sağlar). Boş hücre (`""`) ve boşluk içeren hücre geçersizdir.
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Komisyon (kesin, Fraction) = oran × kalan anapara.
- Kapama tutarı (kesin) = kalan anapara + işlemiş faiz + kesin komisyon. Yuvarlanmış komisyon toplamda kullanılmaz.
- Komisyon ve kapama tutarı ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `4.125`→`4.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Bu yüzden yazılan toplam, yazılan üç bileşenin toplamından son basamakta farklı olabilir (Örnek 1, P1). Sonuçlar ≥ 0'dır; `-0` yazılmaz.
- Yazılacak değer 32 tam basamağı aşarsa (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$` desenine sığmazsa) girdi geçersizdir.
- Kayan nokta kullanılmaz; sonuç işletim sisteminden bağımsız bayt bayt aynıdır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `fee_column`, `total_column`. Satır sırası ve girdi hücreleri değişmez.
- Satırsız tablo: yalnız iki sütun adı eklenir, satırsız sonuç döner (`fee_rate_column` verilmişse yine tabloda bulunmalıdır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplı)

Örnek 1 (istekte tek oran; ayrı yuvarlama farkı):

Girdi:

```json
{"table":{"columns":["kredi","kalan","faiz"],"rows":[["P1","333.33","1.105"],["P2","80000","1500.75"]]},"id_column":"kredi","balance_column":"kalan","accrued_column":"faiz","fee_rate":"0.0125","fee_column":"komisyon","total_column":"kapama","decimals":2}
```

Elle hesap:

- P1: komisyon = 0.0125 × 333.33 = 4.166625 → `4.17`. Kapama = 333.33 + 1.105 + 4.166625 = 338.601625 → `338.60`. (Yuvarlanmış bileşenlerle 333.33 + 1.105 + 4.17 = 338.605 → 338.61 olurdu; sözleşme kesin komisyonu kullanır, sonuç `338.60`.)
- P2: komisyon = 0.0125 × 80000 = 1000 → `1000.00`. Kapama = 80000 + 1500.75 + 1000 = 82500.75 → `82500.75`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kredi","kalan","faiz","komisyon","kapama"],"rows":[["P1","333.33","1.105","4.17","338.60"],["P2","80000","1500.75","1000.00","82500.75"]]}}}
```

Örnek 2 (satır başına oran sütunu; sınır oranlar 0 ve 1; sıfır anapara):

Girdi:

```json
{"table":{"columns":["id","kalan","faiz","oran"],"rows":[["R1","50000","812.4","0"],["R2","1200","0","1"],["R3","0","15.5","0.02"]]},"id_column":"id","balance_column":"kalan","accrued_column":"faiz","fee_rate_column":"oran","fee_column":"komisyon","total_column":"toplam","decimals":2}
```

Elle hesap:

- R1: komisyon 0 × 50000 = 0 → `0.00`; toplam 50000 + 812.4 + 0 = `50812.40`.
- R2: komisyon 1 × 1200 = 1200 → `1200.00`; toplam 1200 + 0 + 1200 = `2400.00`.
- R3: komisyon 0.02 × 0 = 0 → `0.00`; toplam 0 + 15.5 + 0 = `15.50`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","kalan","faiz","oran","komisyon","toplam"],"rows":[["R1","50000","812.4","0","0.00","50812.40"],["R2","1200","0","1","1200.00","2400.00"],["R3","0","15.5","0.02","0.00","15.50"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `fee_rate` ve `fee_rate_column` birlikte; ikisi de yok; `"fee_rate":"1.5"`; `"fee_rate":0.02` (sayı); kalan anapara `"-100"`; işlemiş faiz boş `""`; `decimals` `-1`; `total_column` tabloda zaten var; `fee_column` ile `total_column` aynı ad; yinelenen kimlik.
