# Öğretim kaydı: skillpack-kosu-kaydedici

Sürüm: 0.1.0

## Kullanıcının sözleri

- 23 Ara 2026: "Kaydedici yapacaz.=>işin otomasyonunu bu paket üstlenecek."
- 23 Ara 2026, neyi kaydedeceği sorulunca: "Paketlerin koşusunu"

## Kurallar

1. Her adım için paket adı, sürümü, arşiv özeti, girdisi, çıkış kodu, sonucu ve çıktısı yazılır. Örnek: gecen-adimlar.
2. Sıra, adımların veriliş sırasıdır; sira 1'den başlar. Aynı paket iki kez geçerse iki ayrı adımdır. Örnek: ayni-paket-iki-kez.
3. Yanıt ok=true ise sonuc "gecti", cikti yanıtın result değeridir (nesne olmayan değer de olduğu gibi yazılır). Örnek: duz-sonuc.
4. Yanıt ok=false ise sonuc yanıttaki hata kodudur, cikti null. Başarısız adım da kayda girer, sonraki adımlar da. Örnek: hatali-adim.
5. Çıkış kodu ile yanıt çelişiyorsa (ok=true ve çıkış 0 değil, ya da ok=false ve çıkış 0) kayıt yazılmaz: INVALID_INPUT. Örnek: tutarsiz-cikis.
6. Paket bağ kurmaz, değer karşılaştırmaz, paketi yeniden koşmaz, saat ya da rastgele değer eklemez.

## Sınırlar

Paket koşuyu kendisi izleyemez; adımları çağıran verir. Girdi ve kayıt 65.536 baytı aşamaz.
