# data-to-text 0.1.0 sözleşmesi

Görev: ortak tablonun her satırını bir şablonla metne çevirir ve satırları birleştirir. Kaynak: şablonlu veri-metin üretimi (Reiter ve Dale 2000, şablon yöntemi); özgün uygulama; metni dil modeliyle yazmaz.

Girdi: `{"table": ortak tablo, "template": metin, "separator": metin}`; hepsi zorunlu. `template` 1–5000, `separator` 0–100 karakter.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre metin; en çok 1000 satır.
- Yer tutucu: `{{`, sonra `}` içermeyen bir dizi, sonra `}}`; iç dizinin baştaki ve sondaki U+0020’leri atılınca kalan metin bir sütun adıdır (harf duyarlı, birebir). Tabloda olmayan ad ya da boş ad geçersizdir. Tarama soldan sağa ve örtüşmesizdir; `}}` bulunmayan `{{` aynen kalır; eklenen hücre yeniden taranmaz.
- Her satır için şablondaki her yer tutucu o satırın hücresiyle değiştirilir; satır metinleri `separator` ile birleştirilir. Satırsız tablo boş metin verir.
- Çıktı: `{"ok":true,"result":{"text": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["şehir","sıcaklık"],"rows":[["Ankara","4"],["İzmir","15"]]},"template":"{{ şehir }}: {{sıcaklık}} °C","separator":"\n"}` →
`{"text":"Ankara: 4 °C\nİzmir: 15 °C"}`.

Geçersiz: şablonda `{{nem}}` (tabloda yok); `{{  }}` (boş ad); tablo satırı kısa → INVALID_INPUT, çıkış 2.
