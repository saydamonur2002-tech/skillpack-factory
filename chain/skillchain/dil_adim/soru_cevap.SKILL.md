---
name: skillpack-dil-soru-cevap
description: "Soruya bilmiyorum cevabının ağacını kurar. Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir."
---

# skillpack-dil-soru-cevap

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

Tek işi: soruya bilmiyorum cevabının ağacını kurar.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Cevap bilmiyorum: ağaç "bilmek", nesnesiz, 1. tekil şimdiki olumsuz.
- 23 Ara 2026 (kullanıcı: "Evet, ikisini de kaldır"): "yalnız evet/hayır sorusu" sınırı ve "buyruk kayıtta varsa cevap evet" kuralı çıkarıldı; yerlerine kural konmadı. Buyruğun kayıtta olması işin yapıldığını göstermez.

## Sınırlar

Hiçbir soruya bilgi taşıyan cevap kurmaz; soru eklerini ve konuşma kaydını okumaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
