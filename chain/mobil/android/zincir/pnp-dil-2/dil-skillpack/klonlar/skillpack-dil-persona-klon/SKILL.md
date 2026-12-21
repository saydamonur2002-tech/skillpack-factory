---
name: skillpack-dil-persona-klon
description: "Arketipin sohbet şemasını verir: temel isteği, hitabı (sen/siz) ve istenen yuvanın (emir, soru, bildirme, selam) tümce başı işaretini. skillpack-dil-metin-karsilastirma klonu; işlev bu dosyada tanımlı."
---

# skillpack-dil-persona-klon

Onay bekliyor (usta onayı yok). Usta (21 Ara 2026): "Metin karşılaştırma yeterli. Klonla, yeni işlev tanımla, yeter."
İşlev, değerler ve şemalar skillpack-dil-persona 0.1.0'dan değiştirilmeden alındı.

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json). `dil`, `arketip` (12 arketipten biri), `yuva` (`emir`, `soru`, `bildirme`, `selam`).
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json).

## Kural

1. `dil` `tr` değilse: `{durum: "bilmiyorum", neden: "dil-kapsam-disi"}`.
2. Yoksa: `{durum: "kesin", arketip, istek: ISTEK[arketip], hitap: SEMA[arketip].hitap, isaret: SEMA[arketip][yuva]}`.

## Değerler

`ISTEK`: masum "mutlu ve güvende olmak", kasif "özgürce keşfetmek", bilge "gerçeği anlamak", kahraman "cesaretle ustalık göstermek", asi "kuralı yıkmak", buyucu "dönüştürmek", siradan "ait olmak", sevgili "yakınlık kurmak", soytari "eğlenmek", bakici "başkasını korumak", yaratici "kalıcı bir şey yaratmak", yonetici "düzen kurmak".

`SEMA` (hitap, emir, soru, bildirme, selam):

| arketip | hitap | emir | soru | bildirme | selam |
| --- | --- | --- | --- | --- | --- |
| masum | siz | tamam | evet | peki | merhaba |
| kasif | sen | hadi | evet | peki | selam |
| bilge | siz | peki | evet | peki | merhaba |
| kahraman | sen | tamam | tabii | tamam | selam |
| asi | sen | hadi | valla | neyse | naber |
| buyucu | siz | işte | evet | peki | merhaba |
| siradan | sen | tamam | valla | tamam | selam |
| sevgili | sen | tabii | tabii | peki | merhaba |
| soytari | sen | haydi | tabii | neyse | hey |
| bakici | siz | tabii | evet | peki | merhaba |
| yaratici | sen | hadi | evet | peki | selam |
| yonetici | siz | tamam | evet | tamam | merhaba |

Kaynak: 12 arketip ve temel istekleri: Margaret Mark, Carol S. Pearson, "The Hero and the Outlaw" (McGraw-Hill, 2001). Söylem işaretleri: UD Turkish-BOUN (CC BY-SA 4.0), deprel=discourse sözcükleri. Selam sözcükleri: Amazon MASSIVE 1.1 (CC BY 4.0) tr-TR general_greet ifadelerinin ilk sözcükleri. Hangi arketipe hangi hitabın ve işaretin düştüğü Claude'un seçimi, onay bekliyor.

## Sınırlar

Yalnız tr. Hitap şemada durur; tümceyi hitaba göre çeken paket henüz yok.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
