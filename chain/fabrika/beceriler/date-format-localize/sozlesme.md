# date-format-localize 0.1.0 sözleşmesi

Görev: ISO tarihini seçilen dilde ve uzunlukta yazar. Kaynak: Unicode CLDR’nin tr, en (ABD), de, fr tarih biçimlerinden alınıp burada sabitlenen kalıplar; özgün uygulama (CLDR sürümüne bağlı değildir, kalıplar aşağıdadır).

Girdi: `{"date": "YYYY-MM-DD", "language": "tr"|"en"|"de"|"fr", "style": "long"|"medium"|"short"}`; hepsi zorunlu. Tarih proleptik Gregoryen, yıl 0001–9999, geçerli gün.

Kalıplar (G gün dolgusuz, GG iki basamak, A ay sayısı dolgusuz, AA iki basamak, YYYY dört basamak, YY son iki basamak, `Ay` ay adı, `Ky` kısa ay adı, `Hg` haftanın günü):
- tr: long `G Ay YYYY Hg`; medium `G Ky YYYY`; short `GG.AA.YYYY`. Aylar Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık; kısa Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara; günler (pazartesiden) Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi Pazar.
- en: long `Hg, Ay G, YYYY`; medium `Ky G, YYYY`; short `A/G/YYYY`. Aylar January … December; kısa Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec; günler Monday … Sunday.
- de: long `Hg, G. Ay YYYY`; medium `GG.AA.YYYY`; short `GG.AA.YY`. Aylar Januar Februar März April Mai Juni Juli August September Oktober November Dezember; günler Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag.
- fr: long `Hg G Ay YYYY`; medium `G Ky YYYY`; short `GG/AA/YYYY`. Aylar janvier février mars avril mai juin juillet août septembre octobre novembre décembre; kısa janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.; günler lundi mardi mercredi jeudi vendredi samedi dimanche.
- Çıktı: `{"ok":true,"result":{"text": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"date":"2026-12-19","language":"tr","style":"long"}` → 19 Aralık 2026 cumartesi → `{"text":"19 Aralık 2026 Cumartesi"}`.
Aynı tarih en long `Saturday, December 19, 2026`; de long `Samstag, 19. Dezember 2026`; fr medium `19 déc. 2026`; en short `12/19/2026`; de short `19.12.26`.

Geçersiz: `2026-02-30`; `2026-1-05`; `language` `"es"`; `style` `"full"` → INVALID_INPUT, çıkış 2.
