---
name: skillpack-dil-soru-cevap
description: "Evet/hayır sorusuna doğrulanmış konuşma kaydından evet ya da bilmiyorum cevabının ağacını kurar. Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir."
---

# skillpack-dil-soru-cevap

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

Tek işi: evet/hayır sorusuna doğrulanmış konuşma kaydından evet ya da bilmiyorum cevabının ağacını kurar.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Soru 2. kişiye soruluyorsa ve eylem ile nesne doğrulanmış kayıtta varsa cevap evet: ağaç sorunun ağacı, kip 1. tekil ve sorunun zamanı.
- Öteki her durumda cevap bilmiyorum: ağaç "bilmek", nesnesiz, 1. tekil şimdiki olumsuz. Hayır cevabı verilmez.
- Evet cevabında persona_yuvasi "soru": söylem işaretini persona şeması verir.

## Sınırlar

Yalnız evet/hayır sorusu; kimin, ne, nerede gibi sorulara cevap kurmaz. Kayıt yalnız bu konuşmanın doğrulanmış buyrukları.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
