---
name: skillpack-eslestirici
description: "Skillpack arşivindeki girdi ve çıktı etiketlerini asal bölünebilirlik ve özellik sırasıyla eşleyerek istenen çıktıya giden aday zincirleri geriye doğru listeler; isteğe bağlı işlev adıyla son adımı süzer; paket çağırmaz; hangi paketlerin zincirlenebileceği sorulduğunda seçilir."
---

# skillpack-eslestirici

## Görev

Arşivdeki etiketlere bakarak istenen çıktı etiketine giden aday Skillpack zincirlerini listeler.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `cikti`: İstenen çıktının etiket adı.
- `girdiler`: Başlangıç alanı -> sözlükteki etiket adı veya takma adı.
- `islev`: İsteğe bağlı işlev adı (sözlükteki `islevler` tablosundan). Verilirse zincirin son adımındaki paketin işlevi bu işlevin çarpımına bölünmeli ve sırasını korumalı. Bilinmeyen işlev adı INVALID_INPUT verir.
- `kabul`: gelistirme: kararı FAIL olmayan ve kendi testleri geçen (`on_test` PASS) paket. yayin: yalnız RELEASE_READY. Varsayılan: `"gelistirme"`.
- `maks_aday`: integer Varsayılan: `20`.
- `maks_derinlik`: integer Varsayılan: `4`.
- `uygulama`: Küme önekini seçen uygulama adı.

Birimler: uzunluklar Unicode kod noktası, öğe sayıları adettir. Saat dilimi, yerel ayar ve ondalık sayı kullanılmaz; yuvarlama yoktur.

## Önkoşullar

Linux x86_64 üzerinde Python 3.13.18. Çalışma zamanı bağımlılığı yoktur. Ağ kullanılmaz.

## Kapsam kimlikleri

### Girdi sınıfları

- `zincir-var`: Hedefe arşivde en az bir zincir var.
- `zincir-yok`: Hedefe kabul edilen paketlerle zincir yok; boş aday listesi döner.
- `islev-suzgeci`: `islev` verildi; yalnız son adımının işlevi bu işlevi taşıyan zincirler döner.

### Sınırlar

- `derinlik-asgari`: maks_derinlik 1 yalnız tek adımlı zincirleri verir; 0 ve 6 INVALID_INPUT.

### Bilinen uç durumlar

- `bilinmeyen-etiket`: Sözlükte olmayan etiket adı INVALID_INPUT verir (alan kuralı).
- `takma-ad`: Takma ad (ör. ifade) sözlükteki etikete çözülür.
- `varsayilan-kabul`: `kabul` verilmezse `gelistirme` uygulanır. Arşivde RELEASE_READY paket olmadığı sürece `yayin` boş döner.
- `bilinmeyen-islev`: Sözlükte olmayan işlev adı INVALID_INPUT verir (alan kuralı).
- `alt-tur`: Alt tür etiketi (ör. cnf-formulu@aima) üst türün özelliklerini aynı sırayla taşıdığı için üst tür istendiğinde aday olur.

## Kurallar

- Etiket, sıralı özellik listesidir; her özelliğin bir asalı vardır, çarpım bölünebilirlik içindir. Çarpım sırayı kaybettiği için sıra ayrı tutulur.
- Eşleşme: istenen etiketin çarpımı sağlanan etiketin çarpımını tam böler **ve** istenen özellik sırası sağlananın içinde bozulmadan geçer.
- İşlev etiketi de aynı kuralla eşlenir. Aynı küme içinde aynı işlev etiketini taşıyan iki farklı paket arşivde benzersizlik ihlalidir: işlev INTERNAL_ERROR (çıkış 3) ile durur ve nedeni stderr'e yazar. Aynı işlev başka kümede serbesttir.
- Sözlükte iki etiket veya iki işlev aynı özellik sırasına sahipse (eş anlamlı) arşiv kurulmaz, INTERNAL_ERROR verir; eş anlamlı ad için `takma_adlar` kullanılır.
- Plan adımı paket ZIP olarak varsa `archive_sha256`, yalnız klasör olarak varsa `manifest_sha256` taşır.
- Adaylar adım sayısı, sonra planın JCS metni sırasıyla dizilir. Yanıt 65.536 baytı aşacaksa sondaki adaylar düşülür ve `kesildi` true olur.
- Arama derinlik derinlik yapılır. Bir derinlikte 20.000 plan sınırı aşılırsa bir önceki derinliğin tam sonucu döner ve `kesildi` true olur.
- Paket çağrılmaz; doğrulama akış yürütücüsünündür.

## Hata davranışı

| Çıkış | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı, `{"ok":true,"result":…}` |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | UTF-8/JSON bozuk, BOM, yinelenen anahtar veya desteklenmeyen sayı. |
| 2 | `INVALID_INPUT` | Kök nesne, şema veya belgelenmiş alan kuralı sağlanmadı. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. |

## Geçerli çağrı örneği (vektör `tipik-zincir-var`)

Paket kökünde, nesneyi stdin'e yazıp kapatın; stdout ile çıkış kodunu birlikte okuyun:

```sh
printf '%s' '{"cikti":"kelime_listesi","girdiler":{"metin":"ifade"},"kabul":"gelistirme","maks_derinlik":2,"uygulama":"metin_araclari"}' | python -B tool/main.py; echo "çıkış: $?"
```

Beklenen stdout (çıkış 0):

```json
{"ok":true,"result":{"adaylar":[{"adim_sayisi":1,"plan":{"adim":{"archive_sha256":"e50e9cdb61d907100ade6c9ec044c5cf3d94b79fdd8521af1fd80e7e4b592472","cikti_alani":"kelimeler","girdiler":{"metin":{"baslangic":"metin"}},"paket":"metin-ayir","surum":"1.0.0"}}},{"adim_sayisi":2,"plan":{"adim":{"archive_sha256":"88e0d7792305d382a2b9e71eb19a401ea402937035efd8a9e66a6850b248b5af","cikti_alani":"sirali","girdiler":{"liste":{"adim":{"archive_sha256":"e50e9cdb61d907100ade6c9ec044c5cf3d94b79fdd8521af1fd80e7e4b592472","cikti_alani":"kelimeler","girdiler":{"metin":{"baslangic":"metin"}},"paket":"metin-ayir","surum":"1.0.0"}}},"paket":"liste-sirala","surum":"1.0.0"}}}],"kesildi":false}}
```

## Geçersiz çağrı örneği (vektör `gecersiz-eksik-cikti`)

```sh
printf '%s' '{"girdiler":{"metin":"metin"},"uygulama":"metin_araclari"}' | python -B tool/main.py; echo "çıkış: $?"
```

Beklenen stdout (çıkış 2):

```json
{"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."},"ok":false}
```
