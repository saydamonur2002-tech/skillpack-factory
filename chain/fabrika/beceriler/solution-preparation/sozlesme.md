# solution-preparation 0.1.0 sözleşmesi

Görev: her satırda hedef molarite, hedef hacim, mol kütlesi ve saflıktan tartılacak katı madde kütlesini (gram) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: IUPAC Gold Book (kamuya açık) "amount concentration" c = n / V ve "molar mass" M = m / n tanımları; birimler NIST SP 811 (ABD hükümeti belgesi, kamu malı) adlarıyla. Saflık kütle yüzdesidir: tartılacak kütle = saf madde kütlesi / (saflık / 100).

Girdi: `{"table": ortak tablo, "molarity_column": ad, "volume_column": ad, "molar_mass_column": ad, "purity_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; altı alan da zorunlu, başka alan yok; dört girdi sütun adı birbirinden farklıdır. Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`.

- Birimler sabittir ve dönüştürülmez: molarite mol/L, hacim mL, mol kütlesi g/mol, saflık % (kütlece), sonuç g.
- Her satırda: molarite > 0, hacim > 0, mol kütlesi > 0, 0 < saflık ≤ 100 (saflık `100` geçerli, `100.00000001` ve `0` geçersiz).
- Formül: kütle_g = molarite × (hacim / 1000) × mol_kütlesi × 100 / saflık. Hesap kesindir (Fraction ya da kesin Decimal; kayan nokta yok); ara adımda yuvarlama yoktur, tek yuvarlama en sondadır.
- Yuvarlama: kesin sonuç `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; sonuç > 0 olduğu için yukarı: `2.94185`→`2.9419`, `decimals` 4) ve her zaman tam `decimals` kesir basamağıyla yazılır (`40`→`40.0000`; `decimals` 0 ise nokta yazılmaz). Çok küçük sonuç sıfıra yuvarlanabilir; geçerlidir ve `0.0000` biçiminde yazılır.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun bütün sütunları aynı sırayla, sonuna `output_column`; satırlar girdi sırasıyla; diğer hücreler birebir korunur. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sütun adları ve `decimals` yine doğrulanır; sonuç yalnız `output_column` adı eklenmiş satırsız tablodur.
- Yinelenen madde adları ya da aynı satırlar denetlenmez; her satır bağımsız hesaplanır. Madde adı sütunu gerekli değildir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, `%99`, boşluklu metin geçersiz). Adı geçen dört sütunda boş hücre (`""`) geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad boş olmayan geçerli bir addır. `output_column` boş olmayan metindir.
- Her hücre JSON metnidir; her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Dört girdi sütunu tabloda vardır; `output_column` tabloda yoktur. Adı geçmeyen sütunların hücre içeriği denetlenmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2'ye göredir.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 4):

```json
{"table":{"columns":["madde","M","V_mL","MW","saflik"],
          "rows":[["NaCl","0.5","250","58.44","99.5"],["NaOH","1","1000","40.00","100"],
                  ["K2Cr2O7","0.1","100","294.185","100"],["KCl","0.25","50","74.55","98"]]},
 "molarity_column":"M","volume_column":"V_mL","molar_mass_column":"MW","purity_column":"saflik",
 "output_column":"tartim_g","decimals":4}
```
- NaCl: 0.5 × 0.250 = 0.125 mol; × 58.44 = 7.305 g; / 0.995 = 7.341708542…→ `7.3417`.
- NaOH: 1 × 1.000 × 40.00 / 1 = 40 → `40.0000`.
- K2Cr2O7: 0.1 × 0.100 = 0.01 mol; × 294.185 = 2.94185 (tam yarı) → `2.9419`.
- KCl: 0.25 × 0.050 = 0.0125 mol; × 74.55 = 0.931875; / 0.98 = 0.950892857…→ `0.9509`.

```json
{"ok":true,"result":{"table":{"columns":["madde","M","V_mL","MW","saflik","tartim_g"],
 "rows":[["NaCl","0.5","250","58.44","99.5","7.3417"],["NaOH","1","1000","40.00","100","40.0000"],
         ["K2Cr2O7","0.1","100","294.185","100","2.9419"],["KCl","0.25","50","74.55","98","0.9509"]]}}}
```

Örnek 2 (`decimals` 0): M `2`, V `500`, MW `58.44`, saflık `100` → 2 × 0.5 × 58.44 = 58.44 → `58`; M `1`, V `250`, MW `58.46`, saflık `100` → 14.615 → `15`.

Örnek 3 (geçersiz): saflık `0` ya da `101`, hacim `0`, molarite `-0.1`, `purity_column` ile `molarity_column` aynı ad → INVALID_INPUT, çıkış 2.
