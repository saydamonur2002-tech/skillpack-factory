# template-fill 0.1.0 sözleşmesi

Görev: `{{ad}}` yer tutuculu şablonu verilen değerlerle doldurur. Özgün uygulama (Mustache benzeri yalın değişken sözdizimi; bölüm, döngü, kaçırma yok).

Girdi: `{"template": metin, "values": {ad: metin, ...}, "missing": "error"|"empty"|"keep"}`; hepsi zorunlu. `values` boş olabilir; her anahtar ad kuralına uyar, her değer metindir.

- Ad kuralı: `[A-Za-z_][A-Za-z0-9_]*` (ASCII, harf duyarlı).
- Yer tutucu: `{{`, sıfır ya da daha çok U+0020, ad, sıfır ya da daha çok U+0020, `}}`. Başka boşluk karakteri izinli değildir.
- Tarama soldan sağa yapılır: her konumda bir yer tutucu başlıyorsa o yer tutucu işlenir ve tarama ondan sonra sürer; başlamıyorsa o karakter aynen yazılır (Python `re.sub(r"\{\{ *([A-Za-z_][A-Za-z0-9_]*) *\}\}", ...)`). Yer tutucu oluşturmayan `{{` ve `}}` aynen kalır. Eklenen değer yeniden taranmaz.
- Değeri olmayan ad: `error` → INVALID_INPUT; `empty` → boş metin; `keep` → yer tutucu özgün haliyle (boşluklar dahil) kalır.
- `missing` listesi: değeri olmayan adlar, yinelenmesiz, Unicode kod noktası sırasıyla. Kullanılmayan değerler sorun değildir.
- Çıktı: `{"ok":true,"result":{"text": metin,"missing":[ad, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"template":"Merhaba {{ ad }}, {{tutar}} TL. {{ad}}! {{x-y}} {{{ad}}}","values":{"ad":"Ayşe","tutar":"1.250"},"missing":"error"}` → `{{x-y}}` yer tutucu değil; `{{{ad}}}` içinde yer tutucu ikinci `{`’den başlar →
`{"text":"Merhaba Ayşe, 1.250 TL. Ayşe! {{x-y}} {Ayşe}","missing":[]}`.
`{"template":"{{b}}-{{ a }}-{{b}}","values":{},"missing":"keep"}` → `{"text":"{{b}}-{{ a }}-{{b}}","missing":["a","b"]}`; aynı şablon `missing` `error` → INVALID_INPUT.

Geçersiz: `values` anahtarı `1a` ya da `a-b`; değer `5`; `missing` `"skip"` → INVALID_INPUT, çıkış 2.
