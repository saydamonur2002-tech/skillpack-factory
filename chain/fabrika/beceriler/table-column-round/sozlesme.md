# table-column-round 0.1.0 sözleşmesi

Görev: adı verilen bir ya da daha çok sayı sütununun her hücresini `decimals` kesir basamağına `half_up` ile yuvarlayıp aynı hücreye yazar; diğer sütunlar, sütun sırası ve satır sırası değişmez. Kaynak: General Decimal Arithmetic Specification (M. F. Cowlishaw, kamuya açık belirtim), `round-half-up` yuvarlama kipi: atılan basamaklar sonraki sol basamağın biriminin yarısına eşit ya da büyükse katsayı mutlak değerce bir artırılır, değilse atılır (yani tam yarıda sıfırdan uzağa). Genel çekirdek beceridir; birim ya da alan bilgisi taşımaz.

Girdi: `{"table": ortak tablo, "columns": [ad, ...], "decimals": 0–8 tam sayı}`; üç alan da zorunlu, başka alan yok. Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`. Yuvarlama kuralı sabittir (`half_up`); kural seçme alanı yoktur.

- `columns` en az 1 öğeli dizidir; her öğe tabloda bulunan bir sütun adıdır; öğeler birbirinden farklıdır (aynı ad iki kez yazılırsa girdi geçersizdir). `columns` içindeki sıra sonucu etkilemez: çıkışta sütunlar tablodaki sırasıyla kalır.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz); satır olmasa da doğrulanır.
- Seçili sütunlardaki her hücre ondalık metindir; işaretli değerler geçerlidir.
- Hesap kesindir (Decimal; kayan nokta yok): hücre değeri `decimals` kesir basamağına `half_up` ile yuvarlanır. Tam yarıda mutlak değerce yukarı: `1.005`→`1.01`, `-2.675`→`-2.68`, `2.5`→`3` (`decimals` 0), `-2.5`→`-3`. Yarıdan küçükse atılır: `0.49999999`→`0` (`decimals` 0).
- Yazım: her zaman tam `decimals` kesir basamağıyla yazılır; eksik basamaklar sıfırla tamamlanır (`3`→`3.00`, `1.5`→`1.500`); `decimals` 0 ise nokta yazılmaz (`7`→`7`). Sonuç sıfırsa işaret yazılmaz: `-0.004` (`decimals` 2) → `0.00`, `-0` (`decimals` 0) → `0`.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (`99999999999999999999999999999999.5`, `decimals` 0 → 33 basamak → INVALID_INPUT).
- Çıkış: aynı sütunlar aynı sırayla, aynı satırlar aynı sırayla; yalnız seçili sütun hücreleri değişir, öteki hücreler birebir korunur. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: `columns` adlarının tabloda olduğu ve `decimals` yine doğrulanır; sonuç girdiyle aynı satırsız tablodur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin geçersiz). Seçili sütunda boş hücre (`""`) geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad tabloda varsa geçerli bir addır.
- Her hücre JSON metnidir; her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Seçilmeyen sütunların hücre içeriği denetlenmez (sayı olmak zorunda değildir).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2'ye göredir.

## Elle hesaplanmış örnekler

Örnek 1 (iki sütun, `decimals` 2; `ad` sütunu seçilmediği için dokunulmaz):

```json
{"table":{"columns":["ad","a","b"],"rows":[["x","1.005","0.004"],["y","-2.675","-0.005"],["z","3","-0.004"]]},
 "columns":["b","a"],"decimals":2}
```
→ a: 1.005→`1.01`, -2.675→`-2.68`, 3→`3.00`; b: 0.004→`0.00`, -0.005→`-0.01`, -0.004→`0.00`.

```json
{"ok":true,"result":{"table":{"columns":["ad","a","b"],"rows":[["x","1.01","0.00"],["y","-2.68","-0.01"],["z","3.00","0.00"]]}}}
```

Örnek 2 (`decimals` 0):

```json
{"table":{"columns":["v"],"rows":[["2.5"],["-2.5"],["0.49999999"],["-0.5"],["10"]]},"columns":["v"],"decimals":0}
```
→ `3`, `-3`, `0`, `-1`, `10`.

```json
{"ok":true,"result":{"table":{"columns":["v"],"rows":[["3"],["-3"],["0"],["-1"],["10"]]}}}
```

Örnek 3 (geçersiz): `"columns":["a","a"]`, `"columns":[]`, `"decimals":9`, tabloda olmayan ad ya da seçili sütunda `"abc"` → INVALID_INPUT, çıkış 2.
