---
name: skillpack-sema-zincir
description: "Paketlerin girdi ve çıktı şemalarına bakıp hangi paketin hangisini izleyebileceğini ve zincir adaylarını listeler. Bir paket kümesinden şemaya göre bağ ve zincir adayı çıkarmak gerektiğinde seçilir; adayı sınamaz ve çalıştırmaz."
---

# skillpack-sema-zincir

## Görev

Verilen paketlerin girdi ve çıktı şemalarından uyumluluk listesini ve zincir adaylarını çıkarır. İşlev ChainWeaver'ın chainweaver/analyzer.py dosyasından uyarlanmıştır (SOURCE.md). Model, ağ, rastgelelik yoktur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `paketler`: en az bir paket; her biri `ad`, `girdi_semasi`, `cikti_semasi` (JSON Schema nesneleri).
- `azami_derinlik`: zincirdeki en çok paket sayısı, en az 1; verilmezse 3.
- `baslangic`, `bitis`: isteğe bağlı paket adı; zincirin ilk ve son paketini sınırlar.
- Sonuç: `uyumluluk` (her paket için `ardillar`, veriliş sırasıyla) ve `zincirler` (derinlik öncelikli sırayla).

## Kodun yaptığı

1. Alan = şemanın `properties` anahtarı. Tür = alanın `type` değeri. Zorunlu = `required` listesi.
2. Çıktı şeması zarflıysa (oneOf içinde ok=true dalı) o dalın `result` şeması okunur.
3. B, A'yı izleyebilir: B'nin her girdi alanı için, alan A'nın çıktısında yoksa zorunlu olmamalı; varsa türü aynı olmalı. Ad ve tür birebir karşılaştırılır.
4. Paket kendini izlemez; bir zincirde aynı paket bir kez geçer; tek paketli zincirler de listelenir.
5. Paket adayları sınamaz, çalıştırmaz, seçmez.

## Kapsam kimlikleri

- input_partitions: bagli-paketler (en az bir bağ var), bagsiz-paketler (hiç bağ yok), uc-filtreli (baslangic ya da bitis verilmiş).
- boundaries: azami-derinlik (en küçük değer 1; 0 reddedilir).
- known_edge_cases: tur-farki (ad aynı, tür farklı: bağ yok), istege-bagli-eksik (zorunlu olmayan alan üreticide yok: bağ var), dongu (iki paket birbirini izler: zincirde yinelenmez), zarfli-cikti (Skillpack zarfı).
- Doğruluk düzeyi sozlesme: bağımsız kıyas yoktur; kaynak kıyası tests/oracle/upstream-kiyas.md dosyasındadır.

## Kullanım

Geçerli çağrı (vektör `kaynak-ornegi`):

```sh
printf '%s' '{"paketler": [{"ad": "double", "girdi_semasi": {"type": "object", "properties": {"number": {"type": "integer"}}, "required": ["number"]}, "cikti_semasi": {"type": "object", "properties": {"value": {"type": "integer"}}, "required": ["value"]}}, {"ad": "add_ten", "girdi_semasi": {"type": "object", "properties": {"value": {"type": "integer"}}, "required": ["value"]}, "cikti_semasi": {"type": "object", "properties": {"value": {"type": "integer"}}, "required": ["value"]}}, {"ad": "format_result", "girdi_semasi": {"type": "object", "properties": {"value": {"type": "integer"}}, "required": ["value"]}, "cikti_semasi": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}}], "azami_derinlik": 2}' | python3 -B tool/main.py; echo "çıkış $?"
```

Çıktı: `{"ok":true,"result":{"uyumluluk":[{"ad":"double","ardillar":["add_ten","format_result"]},{"ad":"add_ten","ardillar":["format_result"]},{"ad":"format_result","ardillar":[]}],"zincirler":[["double"],["double","add_ten"],["double","format_result"],["add_ten"],["add_ten","format_result"],["format_result"]]}}`, çıkış 0.

Geçersiz çağrı (vektör `bos-liste`): `{"paketler": []}` -> `INVALID_INPUT`, çıkış 2.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, yinelenen paket adı, listede olmayan baslangic ya da bitis), `INTERNAL_ERROR`.
