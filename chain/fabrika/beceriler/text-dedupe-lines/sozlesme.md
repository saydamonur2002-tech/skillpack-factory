# text-dedupe-lines 0.1.0 sözleşmesi

Görev: yinelenen satırları atar, kalanları özgün sıralarında verir. Özgün uygulama.

Girdi: `{"text": metin, "keep": "first"|"last", "ignore_case": mantıksal, "ignore_whitespace": mantıksal}`; hepsi zorunlu.

- Satır bölme: satır sonu LF, CRLF ya da CR’dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `""` 0 satır, `"a"` 1, `"a\n"` 1, `"a\nb"` 2, `"\n"` 1 (boş satır), `"\n\n"` 2.
- Boşluk karakteri: U+0009–U+000D, U+001C–U+001F, U+0020, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, U+2029, U+202F, U+205F, U+3000 (Python 3.12 `str.isspace()` kümesi).
- Her satırın anahtarı: önce `ignore_whitespace` doğruysa baştaki ve sondaki boşluk karakterleri silinir, içteki her boşluk karakteri dizisi tek U+0020 olur; sonra `ignore_case` doğruysa Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değildir: `I` → `i`, `İ` → `i̇` yani i + U+0307, `ı` değişmez). İkisi de yanlışsa anahtar satırın kendisidir.
- Aynı anahtarlı satırlardan `first` ilkini, `last` sonuncusunu tutar. Tutulan satırlar metindeki sıralarıyla, özgün halleriyle (anahtar değil) yazılır. Boş satırlar da satırdır ve aynı kurala girer.
- Çıktı metni: tutulan satırlar LF ile birleştirilir; girdi bir satır sonuyla bitiyorsa ve en az bir satır tutulduysa sona LF eklenir. Satır sonları LF’ye döner.
- Çıktı: `{"ok":true,"result":{"text": metin,"removed": n}}`; `removed` atılan satır sayısıdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"text":"Elma\nelma\n armut\nElma\narmut\n","keep":"first","ignore_case":true,"ignore_whitespace":true}`: anahtarlar elma, elma, armut, elma, armut → 1. ve 3. satır kalır → `{"text":"Elma\n armut\n","removed":3}`.
Aynı girdi `keep` `last` → 4. ve 5. satır → `{"text":"Elma\narmut\n","removed":3}`.

Geçersiz: `keep` `"all"`; `ignore_case` `1` → INVALID_INPUT, çıkış 2.
