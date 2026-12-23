# Elle hesap

Beklenen kayıtlar kod çalıştırılmadan, TEACHING.md kurallarından yazıldı.

- gecen-adimlar: iki adım, ikisi de ok=true ve çıkış 0. Kayıt: adim_sayisi 2; sira 1 ve 2; her adımda paket, surum, arsiv_sha256, girdi aynen; cikis 0; sonuc "gecti"; cikti yanıtın result değeri.
- hatali-adim: birinci adım geçer; ikinci adım çıkış 2, hata kodu INVALID_INPUT. Kayıt: ikinci adımda cikis 2, sonuc "INVALID_INPUT", cikti null. Adım kayıttan düşmez.
- tek-adim: tek adım; adim_sayisi 1.
- duz-sonuc: result bir metindir; cikti o metin.
- ayni-paket-iki-kez: aynı paket iki kez; iki ayrı adım, veriliş sırasıyla.
