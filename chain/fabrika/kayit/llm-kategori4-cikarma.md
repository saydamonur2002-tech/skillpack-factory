# LLM standardı, kategori 4: kalıpla bilgi çıkarma (2026-12-19)

Kullanıcı "Kategori 4'e geç" dedi. Hat: sözleşme → KUDÜS ve BABİL ayrı → kilit → hakem (gerçek CLI + pytest) → `--denetle` → kapı.

| Beceri | Vektör | Hakem | Yeniden üretim |
|---|---|---|---|
| text-extract-emails | 32 | PASS ilk koşu | ayni |
| text-extract-urls | 27 | PASS ilk koşu | ayni |
| text-extract-dates | 33 | PASS ilk koşu | ayni |
| text-extract-amounts | 33 | PASS ilk koşu | ayni |

Çıktı ortak tablo (`email/url/text…`, `start` kod noktası konumu). Doğruluk bağımsız. Kapı GECTI. Orta düzey açık bulgu 62’den 150’ye çıktı: 88’i text-extract-emails ve text-extract-urls vektörlerindeki uydurma e-posta adresleri (D-SIR eposta deseni; becerinin işi bu, adresler test için yazıldı). Kullanıcının "istisnasız" kararıyla istisna eklenmedi; kapı orta bulguda durmuyor.

## Sözleşmenin harfiyle çıkan, usta bakışı isteyen sonuçlar (kullanıcı "sana bırakıyorum" dedi; sözleşmenin harfi korundu)

- E-posta: kalıp yalnız ASCII komşuluğa bakar: `ünal@ornek.com` → `nal@ornek.com`, `x@y@ornek.com` → `y@ornek.com`.
- URL: `http://a.io,http://b.io` tek adres; `http://:80/` yazılır; `_http://j.io` eşleşir. Parantez sayımı her kırpmada o anki adaydan yapılır.
- Tarih: yalnız baş harfi büyük ve tamamı küçük ay adları; `ŞUBAT` tanınmaz.
- Tutar: `0,500 TL` → `0500` (binlik kuralı); `15 USDç` tanınır (tam sözcük kuralı ASCII harfe bakar); bir birim iki sayıya bağlanabilir (`5 TL5 USD`); önünde `.`/`,` olan sayı aday değildir.
