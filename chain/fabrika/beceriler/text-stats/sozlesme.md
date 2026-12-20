# text-stats 0.1.0 sözleşmesi

Görev: metnin sayısal özetini verir. Özgün uygulama.

Girdi: `{"text": metin}`; alan zorunlu, metin boş olabilir.

- Satır bölme: satır sonu LF, CRLF ya da CR’dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `""` 0 satır, `"a"` 1, `"a\n"` 1, `"a\nb"` 2, `"\n"` 1 (boş satır), `"\n\n"` 2.
- Boşluk karakteri: U+0009–U+000D, U+001C–U+001F, U+0020, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, U+2029, U+202F, U+205F, U+3000 (Python 3.12 `str.isspace()` kümesi).
- `characters`: Unicode kod noktası sayısı (satır sonları dahil). `bytes_utf8`: metnin UTF-8 bayt uzunluğu.
- `lines`: yukarıdaki kurala göre satır sayısı. `blank_lines`: boş ya da yalnız boşluk karakterinden oluşan satır sayısı.
- `words`: boşluk karakteri olmayan karakterlerin en uzun kesintisiz dizileri (sözcük); noktalama sözcüğe dahildir (`"a,b c"` 2 sözcük).
- `longest_line`: en uzun satırın kod noktası sayısı (satır sonu hariç); satır yoksa 0.
- Çıktı: `{"ok":true,"result":{"characters":n,"bytes_utf8":n,"lines":n,"blank_lines":n,"words":n,"longest_line":n}}`; hepsi tam sayı.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"text":"Merhaba dünya\n\n  iki  kelime\r\nson"}` → satırlar `Merhaba dünya` (13), `` (0), `  iki  kelime` (13), `son` (3) →
`{"characters":33,"bytes_utf8":34,"lines":4,"blank_lines":1,"words":5,"longest_line":13}` (`ü` 2 bayt).

Geçersiz: `text` metin değil (`5`); `text` alanı yok → INVALID_INPUT, çıkış 2.
