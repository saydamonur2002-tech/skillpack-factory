# python-ast-metrics 0.1.0 sözleşmesi

Görev: Python kaynak kodunun yapısal ölçümlerini çıkarır; kodu çalıştırmaz. Kaynak: Python 3.12 `ast` ve `tokenize` modülleri (dil başvurusu 3.12); döngüsel karmaşıklık T. J. McCabe (1976) karar noktası sayımı; özgün uygulama.

Girdi: `{"source": metin}`; zorunlu, 1–50.000 karakter.

- Kaynak `ast.parse(source, mode="exec", feature_version=(3, 12))` ile ayrıştırılır; sözdizimi hatası, NUL karakteri ya da `tokenize` hatası geçersizdir. Kod hiçbir biçimde çalıştırılmaz veya içe aktarılmaz.
- `lines`: text-stats kuralıyla satır sayısı (LF, CRLF, CR; sondaki satır sonu yeni satır açmaz).
- `code_lines`: `tokenize` ile COMMENT, NL, NEWLINE, INDENT, DEDENT, ENCODING ve ENDMARKER dışında bir belirtecin geçtiği ayrı satır sayısı (çok satırlı belirteç kapsadığı her satırı sayar).
- `comment_lines`: en az bir COMMENT belirteci içeren satır sayısı.
- `functions`: FunctionDef ve AsyncFunctionDef düğümü sayısı (iç içe ve sınıf yöntemleri dahil; lambda hariç). `classes`: ClassDef. `imports`: Import ve ImportFrom düğümü sayısı.
- `decision_points`: If, IfExp, For, AsyncFor, While, ExceptHandler, match_case ve comprehension düğümlerinin sayısı, comprehension’lardaki her `if` koşulu ile her BoolOp için (değer sayısı − 1) eklenir. `cyclomatic_complexity` = 1 + `decision_points` (bütün modül için).
- `max_depth`: AST’de gövde içeren deyimlerin (FunctionDef, AsyncFunctionDef, ClassDef, If, For, AsyncFor, While, With, AsyncWith, Try, TryStar, Match) en derin iç içe geçme sayısı; böyle deyim yoksa 0.
- Çıktı: `{"ok":true,"result":{"lines":n,"code_lines":n,"comment_lines":n,"functions":n,"classes":n,"imports":n,"decision_points":n,"cyclomatic_complexity":n,"max_depth":n}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"source":"import os\n# not\ndef f(x):\n    if x and x > 1:\n        return [i for i in x if i]\n    return 0\n"}` → 6 satır; kod satırı 5 (yorum satırı hariç); yorum satırı 1; 1 işlev; 1 içe aktarma; karar noktası If 1 + BoolOp 1 + comprehension 1 + comprehension `if` 1 = 4; derinlik def → if = 2 →
`{"lines":6,"code_lines":5,"comment_lines":1,"functions":1,"classes":0,"imports":1,"decision_points":4,"cyclomatic_complexity":5,"max_depth":2}`.

Geçersiz: `source` `"def f(:\n"`; boş metin → INVALID_INPUT, çıkış 2.
