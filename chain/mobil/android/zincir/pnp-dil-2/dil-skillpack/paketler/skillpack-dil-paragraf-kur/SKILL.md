---
name: skillpack-dil-paragraf-kur
description: "Önerme tümcelerini giriş, gelişme, sonuç sırasına dizer ve sonuç bağlarını koyar; sözcük sayar, doldurmaz. Paket çağırmaz; dil arayüzünün paragraf katmanında seçilir."
---

# skillpack-dil-paragraf-kur

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026 09:13): "12 arketipi ekleyelim? hepsi konuşmada değişir? bu sayede tarzda değişir? Ama eksik bir şey var? => 400 kelimelik bir paragraf oluşturmadı?" Usta (20 Ara 11:44-11:46): "madem ki" karar bağı (işlem sonucunda oluşacak durumu anlatır); "bu yüzden, dolayısıyla, öyleyse" sonuç bağı.

Tek işi: önerme tümcelerini giriş, gelişme, sonuç sırasına dizer ve sonuç bağlarını koyar; sözcük sayar, doldurmaz.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Giriş = ana düşünce tümcesi; gelişme = önermeler sırasıyla; sonuç = ana düşüncenin tekrarı, başında "Öyleyse" (K1, nedensellik.txt).
- Önceki tümcenin sonucu olan gelişme tümcesinin başına sırayla "Bu yüzden", "Dolayısıyla"; karar ve durum ayrı verilmişse "Madem ki <karar>, <durum>".
- Sözcük sayar; hedefe ulaşmazsa doldurmaz, eksik sayıyı yazar.

## Sınırlar

Tümce kurmaz, önermeleri değiştirmez; yalnız dizer, bağ koyar ve sayar.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.

## 0.2.0 (21 Aralık 2026)

- Usta (21 Ara 2026 09:37): "Sistem sıralılığı nedensellikle karıştırıyor. Ardından: Zamansal sıralılık. Dolayısıyla: Mantıksal çıkarım. Bu yüzden: Nedensel ilişki. Bir paketin diğerinden sonra gelmesi, onun çalışmasına neden olduğunu kanıtlamaz. ... Sıradaki mimari gelişim, paketler arasındaki ilişki türüne göre bağlaç seçen deterministik bir söylem katmanı olmalı."
- Bağ otomatik konmaz; her öğenin bağını söylem paketi kayıttan seçer. Sonuç tümcesine "Öyleyse" konmaz.
