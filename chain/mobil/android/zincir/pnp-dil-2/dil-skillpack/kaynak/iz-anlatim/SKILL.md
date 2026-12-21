---
name: skillpack-dil-iz-anlatim
description: "Zincirin koşu izinden ve paketlerin kendi tanımlarından adım önermeleri kurar (tanık gösterme). Paket çağırmaz; dil arayüzünün paragraf katmanında seçilir."
---

# skillpack-dil-iz-anlatim

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026 09:13): "12 arketipi ekleyelim? hepsi konuşmada değişir? bu sayede tarzda değişir? Ama eksik bir şey var? => 400 kelimelik bir paragraf oluşturmadı?" Usta (20 Ara 11:44-11:46): "madem ki" karar bağı (işlem sonucunda oluşacak durumu anlatır); "bu yüzden, dolayısıyla, öyleyse" sonuç bağı.

Tek işi: zincirin koşu izinden ve paketlerin kendi tanımlarından adım önermeleri kurar (tanık gösterme).

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Her adım için "<sıra>. adımda <paket> <yüklem>: «<tanım>»" tümcesi kurar (tanık gösterme, paragraf-kurallari.txt K2, K3).
- Art arda aynı paket bir kez yazılır; tanımı olmayan adım sayılır, tümce olmaz. Tanım değiştirilmez.

## Sınırlar

İçeriği yalnız verilen iz ve tanımlardır; yorum eklemez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.

## 0.2.0 (21 Aralık 2026)

- Usta (21 Ara 2026 09:37): "Sistem sıralılığı nedensellikle karıştırıyor. Ardından: Zamansal sıralılık. Dolayısıyla: Mantıksal çıkarım. Bu yüzden: Nedensel ilişki. Bir paketin diğerinden sonra gelmesi, onun çalışmasına neden olduğunu kanıtlamaz. ... Sıradaki mimari gelişim, paketler arasındaki ilişki türüne göre bağlaç seçen deterministik bir söylem katmanı olmalı."
- Adımlar yalnız yürütme kaydında çalıştırılan paketler; tümce kayıt sırasını ve kaydın gösterdiği veri kaynaklarını yazar; bağ bu pakette konmaz (Claude'un seçimi, onay bekliyor).
