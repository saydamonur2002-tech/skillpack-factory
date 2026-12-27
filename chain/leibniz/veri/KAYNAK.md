# Veri kaynağı

| Alan | Değer |
| --- | --- |
| Depo | https://github.com/coltekin/TRmorph |
| Commit | fbceb1133fbdc51bd63693d448b7cb75672e2256 |
| Lisans | MIT — Copyright (c) 2011-2015 Çağrı Çöltekin (tam metin: `LICENSE-TRmorph`) |
| Alınan dosyalar | `analyzer.lexc`, `morph.lexc`, `number.lexc`, `exceptions.lexc`, `url.lexc`, `multi-char.lexc`, `lexicon/*`, `options.h-default` |
| Alınma biçimi | `kur.py`: kaynağın Makefile'ındaki `gcc -E -traditional -P -w -x c` ön işlemesi, sonra lexc ayrıştırması |

| Üretilen dosya | İçerik |
| --- | --- |
| `kokler.tsv` | Root sözlüğü: 76.071 kayıt (üst, alt, sonraki sözlük). Kaynağın bütün kök dosyaları; kayıt eklenmedi, çıkarılmadı. |
| `ekler.json` | Diğer 520 sözlük, 1.405 kayıt: eklerin etiketi, biçimi ve hangi ekten sonra gelebileceği; 54 çok karakterli simge. |
| `alinmayan.txt` | Alınmayan 32 düzenli ifadeli kayıt (tek harf, rakam ve sayı yazımı). |

Kaynak sözlük Türkçe kökler dışında şunları da içerir ve hepsi olduğu gibi alınmıştır: kişi ve yer adları
(yabancı adlar dahil), kısaltmalar, yaygın yazım yanlışları, `tinglish` ve `childes-forms` dosyaları.
"Yalnız Türkçe" için bunların ayıklanması yapılmadı; hangi dosyaların çıkarılacağı ustanın kararıdır.

`morph-phon.xfst` (ses kuralları) veri olarak alınmadı; kuralları `beceriler/leibniz-ayir/perform.py` içinde elle
Python'a aktarıldı (uyarlama). Aktarılmayan kurallar `LEIBNIZ.md` içinde sayılıdır.
