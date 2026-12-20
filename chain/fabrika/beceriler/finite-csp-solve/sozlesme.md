# finite-csp-solve 0.1.0 sözleşmesi

Görev: sonlu tam sayı tanım kümeli kısıt sağlama problemine (CSP) sözlük sırasında ilk çözümü bulur. Kaynak: geri izlemeli arama (Russell ve Norvig, AIMA, 6. bölüm); özgün uygulama.

Girdi: `{"variables": {ad: [tam sayı, ...]}, "constraints": [kısıt, ...]}`; ikisi zorunlu.

- Değişken adı `[A-Za-z_][A-Za-z0-9_]*`, 1–30 değişken. Tanım kümesi 1–100 ayrık tam sayı, her biri −1.000.000..1.000.000.
- Kısıtlar (en çok 200, liste boş olabilir):
  - `{"type": "eq"|"neq"|"lt"|"le", "a": ad, "b": ad ya da tam sayı}`: a = b, a ≠ b, a < b, a ≤ b.
  - `{"type": "all_different", "vars": [ad, ...]}`: en az 2 ayrık ad; değerler birbirinden farklı.
  - `{"type": "sum_eq", "vars": [ad, ...], "value": tam sayı}`: en az 1 ayrık ad; değerlerin toplamı `value`. `value` −10⁹..10⁹.
  - Adlar `variables` içinde olmalıdır; başka alan ya da tür geçersizdir.
- Çözüm sırası: değişkenler adlarının Unicode kod noktası sırasıyla dizilir, her tanım kümesi küçükten büyüğe; bu dizilişteki değer dizilerinin sözlük sırasında ilk çözümü verilir.
- Çıktı: `{"ok":true,"result":{"solution": {ad: tam sayı, ...} ya da null}}`; nesne anahtarları JCS sırasıyla yazılır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"variables":{"x":[3,1,2],"y":[1,2,3],"z":[1,2,3]},"constraints":[{"type":"all_different","vars":["x","y","z"]},{"type":"lt","a":"x","b":"y"},{"type":"sum_eq","vars":["x","z"],"value":4}]}`:
sıra x, y, z; x=1 için y∈{2,3}, z=3 → (1,2,3) bütün kısıtları sağlar → `{"solution":{"x":1,"y":2,"z":3}}`.
`{"variables":{"a":[1]},"constraints":[{"type":"neq","a":"a","b":1}]}` → `{"solution":null}`.

Geçersiz: tanım kümesinde yinelenen değer; bilinmeyen ad; `type` `"gt"`; `all_different` tek adla → INVALID_INPUT, çıkış 2.
