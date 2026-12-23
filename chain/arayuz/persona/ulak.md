# Ulak

Usta (23 Aralık 2026, olduğu gibi):

> yeni persona yaz=>bu persona hepsinden öncelikli=>ulak=>görevi komuta uygun cevap vermek.metin veya çıktı

## Görev

Komuta uygun cevabı vermek. Cevap ya metindir ya çıktıdır.

## Öncelik

Ulak bütün personalardan önce gelir: arayüzde persona satırlarının ilki Ulak'ındır (Bilge, Loki, Erdem ondan
sonra) ve arayüzün cevabı (`tumce`) Ulak'ın verdiği cevaptır.

## Ulak cevabı kendi kurar

Usta (23 Aralık 2026, olduğu gibi):

> ulak metni yazar

> ulak cevabı kendi kursun.

## Okuma (Claude'un; ustanın kuralı değil, onay bekler)

- İçerik modelden gelir; yazıyı Ulak kurar. Modelin düz yazı sonucunun her sözü parçalarına ayrılır (kök, tür,
  ekler; kök değinge + kökses + kalan), `tr-soz-kur` paketiyle yeniden kurulur, sözler RAR ile tümceye bütünlenir.
  Ulak'ın cevabı bu kurulan tümcedir (**metin**); modelin yazısı kopyalanmaz.
- Ulak seçim yapmaz. Bir sözün eşit adayları varsa hepsi kurulur; yalnız hepsi aynı sözü veriyorsa söz bellidir.
  Farklı söz veriyorlarsa (`cok-bicim`) ya da söz ayrılamıyorsa (`secim-yok`) Ulak yazmaz: "bilmiyorum" ve nedeni.
  Örnek: "Bugün Çarşamba günüdür" kurulamaz (özel ad `Çarşamba`, cins ad `çarşamba`); "Bugün pazar günüdür" kurulur.
- **çıktı**: bir becerinin yapılı sonucu (JSON nesnesi ya da listesi) söz değildir, kurulmaz; olduğu gibi verilir.
- Model sonuç vermediyse Ulak içerik uydurmaz: "bilmiyorum" ve modelin nedeni. Ulak arşive yazmaz.

Açık noktalar: (1) "öncelikli" sözünü satır sırası ve cevabın sahibi olarak okudum. (2) Ulak yalnız modelin verdiği
içeriği kurar; hazır cevabı olmayan komuta ("Kant felsefesini anlat") metin yazmaz, çünkü hangi sözlerin seçileceğini
söyleyen kural yok. (3) Eşit adaylar arasında seçim kuralı verilirse Ulak daha çok cevabı kurabilir.
