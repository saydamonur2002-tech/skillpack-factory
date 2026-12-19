# cnf-sat-check 0.1.0 sözleşmesi

Görev: konjonktif normal biçimdeki (CNF) bir önermenin sağlanabilir olup olmadığını bulur, sağlanabilirse sözlük sırasında en küçük modeli verir. Kaynak: DIMACS CNF gösterimi, Davis–Putnam–Logemann–Loveland (DPLL) araması; özgün uygulama.

Girdi: `{"variables": n, "clauses": [[sabit, ...], ...]}`; ikisi zorunlu.

- `variables`: 1–64 tam sayı. Değişkenler 1..n.
- `clauses`: en çok 2000 cümle; her cümle en çok 64 tam sayı; her sabit sıfırdan farklı ve mutlak değeri ≤ n (`3` = x3 doğru, `-3` = x3 yanlış). Boş cümle olabilir (sağlanamaz). Aynı sabit bir cümlede yinelenebilir. Cümle listesi boş olabilir (sağlanabilir).
- Model sırası: atamalar (x1, x2, …, xn) dizileri olarak, yanlış < doğru olmak üzere sözlük sırasıyla karşılaştırılır; sonuç bütün cümleleri sağlayan en küçük atamadır (ör. hiç kısıt yoksa hepsi yanlış).
- Çıktı: `{"ok":true,"result":{"satisfiable": mantıksal,"model": [sabit, ...] ya da null}}`; model n öğelidir, i’inci öğe xi doğruysa `i`, yanlışsa `-i`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"variables":3,"clauses":[[1,2],[-1,3],[-2,-3]]}`: (0,0,·) ilk cümleyi bozar; (0,1,0) üçünü de sağlar →
`{"satisfiable":true,"model":[-1,2,-3]}`.
`{"variables":1,"clauses":[[1],[-1]]}` → `{"satisfiable":false,"model":null}`.

Geçersiz: `variables` 0 ya da 65; sabit `0`; sabit `4` ile `variables` 3 → INVALID_INPUT, çıkış 2.
