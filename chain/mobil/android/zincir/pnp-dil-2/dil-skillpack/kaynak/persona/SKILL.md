---
name: skillpack-dil-persona
description: "Arketipin hitabını ve tümce türüne göre söylem işaretini verir (deterministik persona şeması). Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir."
---

# skillpack-dil-persona

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

Tek işi: arketipin hitabını ve tümce türüne göre söylem işaretini verir (deterministik persona şeması).

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Arketip ve yuva (emir, soru, bildirme, selam) için şemadan hitap (sen/siz) ve tümcenin başına gelecek tek sözcüğü verir.
- Kaynaklar: arketipler Mark ve Pearson (2001); işaretler UD Turkish-BOUN discourse sözcükleri; selamlar MASSIVE general_greet.
- Hangi arketipe hangi sözcüğün düştüğü Claude'un seçimidir (onay bekliyor). Hazır tümce yoktur.

## Sınırlar

Yalnız tr. Hitap şemada durur; tümceyi hitaba göre çeken paket henüz yok.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
