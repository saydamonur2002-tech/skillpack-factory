# text-normalize 0.1.0 sözleşmesi

Görev: metni seçilen kurallarla normalleştirir. Kaynak: Unicode Standard Annex #15 (NFC, NFKC); özgün uygulama.

Girdi: `{"text": metin, "unicode": "none"|"NFC"|"NFKC", "line_endings": "keep"|"lf"|"crlf", "tabs_to_spaces": 0–16 tam sayı, "collapse_spaces": mantıksal, "trim_trailing": mantıksal, "final_newline": "keep"|"ensure"|"strip"}`; hepsi zorunlu.

- Satır bölme: satır sonu LF, CRLF ya da CR’dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `""` 0 satır, `"a"` 1, `"a\n"` 1, `"a\nb"` 2, `"\n"` 1 (boş satır), `"\n\n"` 2.

İşlem sırası (her adım bir öncekinin sonucuna uygulanır):
1. `unicode`: `none` değiştirmez; `NFC`, `NFKC` metnin tamamına Unicode 15.0.0 normalleştirmesi uygular.
2. Metin satırlara bölünür; her satır kendi satır sonunu (LF, CRLF, CR ya da yok; yalnız son satırda yok olabilir) taşır.
3. `tabs_to_spaces` n > 0 ise her satırda her U+0009, sütunu bir sonraki n katına götürecek kadar U+0020 olur (sütun satır başından kod noktasıyla 0’dan sayılır; Python `str.expandtabs(n)`). 0 ise sekmeye dokunulmaz.
4. `collapse_spaces` doğruysa her satırda iki ya da daha çok ardışık U+0020 tek U+0020 olur (satır başı dahil). Başka boşluk karakterine dokunulmaz.
5. `trim_trailing` doğruysa her satırın sonundaki U+0020 ve U+0009 karakterleri silinir.
6. Satırlar birleştirilir: `keep` her satırın kendi satır sonunu korur; `lf` var olan her satır sonunu LF, `crlf` CRLF yapar.
7. `final_newline`: `keep` dokunmaz; `ensure` sonuç boş değilse ve CR ya da LF ile bitmiyorsa sona bir satır sonu ekler (`lf` → LF, `crlf` → CRLF, `keep` → metindeki ilk satır sonu, hiç yoksa LF); `strip` sondaki bütün CR ve LF karakterlerini siler (`"a\n\n"` → `"a"`). Boş metin boş kalır.

- Çıktı: `{"ok":true,"result":{"text": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"text":"a\t b  \r\nc\u00a0\n","unicode":"NFKC","line_endings":"lf","tabs_to_spaces":4,"collapse_spaces":true,"trim_trailing":true,"final_newline":"keep"}`:
NFKC U+00A0’ı U+0020 yapar → `a\t b  \r\n`, `c \n`; sekme `a` + 3 boşluk → `a    b  `; birleştirme `a b `, `c `; kırpma `a b`, `c`; LF → `{"text":"a b\nc\n"}`.

Geçersiz: `tabs_to_spaces` 17 ya da `2.5`; `unicode` `NFD`; `collapse_spaces` `"true"` → INVALID_INPUT, çıkış 2.
