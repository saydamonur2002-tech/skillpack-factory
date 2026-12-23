# Kaynak kaydı: skillpack-sema-zincir 0.1.0

## Kaynak

- Depo: https://github.com/dgenio/ChainWeaver
- Commit: 08be8da9eff11875c78bf0c238f1098f251edffb (chainweaver sürüm 0.14.1; 23 Ara 2026'da varsayılan dalın ucu)
- Dosya: chainweaver/analyzer.py, lisans Apache-2.0 (licenses/Apache-2.0.txt)
- Değişmemiş kopya: references/upstream/chainweaver/analyzer.py

## Sembol eşlemesi

| Kaynak sembol | Paketteki sembol (tool/main.py) |
| --- | --- |
| _schema_field_types | _alan_turleri |
| _schema_required_fields | _zorunlu_alanlar |
| _is_compatible | _uyumlu |
| ChainAnalyzer.__init__ (yinelenen ad denetimi) | zincir_adaylari içinde |
| ChainAnalyzer.compatibility_matrix | uyumluluk_matrisi |
| ChainAnalyzer.find_chains | zincir_adaylari |

## Alınmayanlar

_auto_input_mapping, _normalize_field_name, _type_relation, MappingSuggestion, ChainAnalyzer.suggest_flows, ChainAnalyzer.suggest_schema_mappings, _match_field, Suggestion, suggest_optimizations ve yardımcıları; yürütücü, akış kaydı, MCP ve komut satırı. Pydantic kullanılmaz.

## Değişiklikler

1. Şema biçimi: kaynak Pydantic modeli okur; paket JSON Schema okur. Alan = properties anahtarı. Zorunlu = required listesi. Tür = alanın "type" değeri (JCS yazımıyla karşılaştırılır; "type" yoksa null). Kaynakta tür Python tür açıklamasıdır.
2. Zarflı çıktı: Skillpack çıktı şeması zarflıdır (standart Ek B). Çıktı şemasında oneOf varsa ok=true dalının result şeması okunur; yoksa şemanın kendisi. Bu kaynakta yoktur; Skillpack şemasını okuyabilmek için eklendi.
3. Hata: kaynak ValueError atar (yinelenen ad, bilinmeyen başlangıç ya da bitiş, max_depth < 1); paket INVALID_INPUT döndürür.
4. Çıktı: kaynak sözlük ve demet listesi döndürür; paket aynı sırayı koruyan iki dizi döndürür (uyumluluk, zincirler).

Kural değişmedi: tüketicinin her alanı için, alan üreticinin çıktısında yoksa ve zorunluysa uyumsuz; varsa ve türü farklıysa uyumsuz; aksi hâlde uyumlu. Tür zorlaması, alt tür ve eş anlamlı ad eşlemesi yoktur.

## Referans davranış

tests/oracle/upstream-kiyas.md: kaynak commit'teki ChainAnalyzer gerçek olarak çağrıldı; betik, girdi eşlemesi, ham çıktı ve yeniden çalıştırma komutu oradadır. zarfli-cikti vektörü kaynağa iletilemez (kaynakta zarf yok); sözleşmeyle sınanır.
