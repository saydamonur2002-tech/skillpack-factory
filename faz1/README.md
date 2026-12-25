# Faz 1 (ofis): aplikasyon aplikasyon paketleme

Ana fabrikayla (`chain/fabrika/`) üretilir; fabrikanın kodu, ana dal ve Runner değişmez. İmza ve usta onayı yok.
Kaynak kendi dilinde ve değişmeden kalır; paket onu çağıran kısa bir dosyadır. Dil altyapısı ve kaynak `bagimlilik/`
klasöründen, özeti kilitli dosyalardan kurulur.

| # | Aplikasyon | Sonuç |
| --- | --- | --- |
| 1 | Marp | Atlandı: çekirdeği (Marpit 3.2.3) quickjs ile çalıştı, ama zorunlu dört CSS paketi MIT-0 lisanslı; MIT-0 standardın listesinde yok. |
| 2 | Slidev | 1 beceri: `slidev-parse` (sunum metnini slaytlara ayırma). Hakem PASS 9/9, Runner iki koşu 10/10 ve aynı. Sunumu görüntüye çevirme tarayıcı ve sunucu ister, paketlenmedi; ayrıştırıcının öteki işlevlerinin kaynakta örneği yok. |

## Bağımlılık klasörü

- `quickjs-1.19.4` (MIT): Python içinde JavaScript çalıştırır.
- `slidev_parser_js-53.5.2`: npm'deki değiştirilmemiş `@slidev/parser 53.5.2` ve iki bağımlılığı (`@antfu/utils` MIT, `yaml` ISC),
  esbuild 0.28.2 ile tek dosyaya toplanmış. Yapım girdileri `bagimlilik/slidev-parser-js/yapim/` içinde.

Kurulum: `cd bagimlilik && uv pip install --python $PY --offline --no-index --no-deps --require-hashes --find-links . -r requirements.txt`
