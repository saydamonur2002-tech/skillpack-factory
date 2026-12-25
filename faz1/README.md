# Faz 1 (ofis): aplikasyon aplikasyon paketleme

Ana fabrikayla (`chain/fabrika/`) üretilir; fabrikanın kodu, ana dal ve Runner değişmez. İmza ve usta onayı yok.
Kaynak kendi dilinde ve değişmeden kalır; paket onu çağıran kısa bir dosyadır. Dil altyapısı ve kaynak `bagimlilik/`
klasöründen, özeti kilitli dosyalardan kurulur.

| # | Aplikasyon | Durum | Sonuç |
| --- | --- | --- | --- |
| 1 | Marp | 2 beceri | `marp-marpit-render` 1.1.0 (Markdown → slayt HTML ve CSS, Marpit 3.2.3): hakem PASS 5/5. `marp-core-render` 1.1.0 (Marp Core 4.4.0; varsayılan tema, emoji, HTML izin listesi): hakem PASS 9/9. Runner iki koşu 16/16 ve aynı. Sürümler marp-cli'nin kilit dosyasındakilerdir; içlerindeki dört CSS paketi MIT-0 lisanslıdır (kullanıcı kararıyla kabul edildi) ve künyede, NOTICE'ta adıyla yazılıdır. **Kapı bu iki paketi reddediyor** (`kanit/kapi-mit0.txt`): MIT-0 izin listesinde yok. PDF ve sunum dosyası üretimi tarayıcı ister; açık. |
| 2 | Slidev | 1 beceri | `slidev-parse` (sunum metnini slaytlara ayırma): hakem PASS 9/9, Runner iki koşu 10/10 ve aynı. Sunumu görüntüye çevirme tarayıcı ve sunucu ister; açık. Ayrıştırıcının öteki işlevlerinin kaynakta örneği yok. |
| 3 | PDF.js | açık | Köprüye yüklenirken `Blob is not defined` hatasıyla durdu; tarayıcı arabirimleri (Blob, işçi, zamanlayıcı) ister ve bunları sağlamak ek kod gerektirir. |
| 4 | SILE | 3 beceri | `sile-format-number-roman` (Roma rakamı, ICU ile; hakem PASS 5/5), `sile-utf8-to-utf16be-hexencoded` (hakem PASS 4/4) ve `sile-sortedpairs` (hakem PASS 6/6); kaynak Lua dosyaları değişmeden, `lupa` içindeki Lua 5.4 ile. Runner iki koşu 18/18 ve aynı (ilk üç denemeden birinde, makine yüklüyken, bir çağrı hata verdi; yinelenmedi). SILE'ın yardımcı modülü yüklenirken ICU'ya (Unicode-3.0; kullanıcı kararıyla kabul edildi) bağlı bir modül de yükleniyor. Bağımlılık dosyası bu makineye özgü derlenmiş modüller içerir (Linux x86_64, sistemde ICU 74 ister). Öteki işlevler (kâğıt boyutu, ölçü, sayı biçimleme, heceleme) motorun tamamını ister; açık. |
| 5 | Typst | açık | Hazır kitaplık (PyPI `typst` 0.15.2, derleyici 0.15.1) ağsız çalıştı ve belge üretti; ama içine derlenmiş 334 bileşenin 35'inin lisansı standardın listesinde değil (Unicode-3.0 ×27, Zlib ×3, MPL-2.0, CC0-1.0, LLVM istisnası, 0BSD). Listedeki commit'in sürümü de değil. |
| 6 | Tectonic | açık | Python kitaplığı yok (PyPI'deki `tectonic` boş bir yer tutucu); ikiliyi dış süreç olarak çalıştırmak ve TeX paketlerini ağdan indirmek gerekir. Depo indirilmedi. |
| 7 | Thorium Reader | açık | Electron masaüstü uygulaması; ekran ister. Depo indirilmedi. |
| 8 | airscan | açık | Go kitaplığı, ağdaki tarayıcı cihazla konuşur; Python kitaplığı yok. Depo indirilmedi. |
| 9 | qpdf | açık | C++; tek Python köprüsü `pikepdf` MPL-2.0 lisanslı, listede değil. Depo indirilmedi. |
| 10 | pdfcpu | açık | Go; Python kitaplığı yok, dış süreç ister. Depo indirilmedi. |
| 11 | Etherpad | açık | Değişiklik kümesi kitaplığı (`Changeset.ts`) `pad_utils` üzerinden tarayıcı istemcisinin tamamını (jQuery, düzenleyici, eklentiler) içe aktarıyor; ayırmak ek kod ister. Sunucu ağ ister. |
| 12 | Apache OpenOffice | açık | C++ ofis paketi; kendi sürecini çalıştırmak gerekir. Depo indirilmedi. |

"Açık" = bu yolla (kaynak kendi dilinde ve değişmeden, hazır köprü kitaplığıyla, ağ ve dış süreç olmadan) henüz paketlenemedi.

Köprü notu: bağlamalar quickjs'in `Context.module` ve `Context.get` arabirimini kullanır. `Context.eval` adı kapıda yasak çağrı sayılır;
`quickjs.Function` ise iş parçacığı açtığı için kafesin süreç sınırına takılır (Runner `RESOURCE_LIMIT`). Bu iki denemenin ve Marp'ın eski sürümlerle (Marpit 3.0.0, Marp Core 4.0.0) kurulan ilk paketlerinin arşivleri `denemeler/` altındadır.

## Bağımlılık klasörü

- `quickjs-1.19.4` (MIT): Python içinde JavaScript çalıştırır.
- `slidev_parser_js-53.5.2`: npm'deki değiştirilmemiş `@slidev/parser 53.5.2` ve iki bağımlılığı (`@antfu/utils` MIT, `yaml` ISC).
- `marpit_js-3.2.3`: npm'deki değiştirilmemiş `@marp-team/marpit 3.2.3` ve bağımlılıkları (20 paket; MIT, BSD-2-Clause, ISC, dördü MIT-0).
- `marp_core_js-4.4.0`: npm'deki değiştirilmemiş `@marp-team/marp-core 4.4.0`, Marpit 3.2.3 ve bağımlılıkları (27 paket; MIT,
  BSD-2-Clause, BSD-3-Clause, ISC, Apache-2.0, dördü MIT-0).

JavaScript paketleri esbuild 0.28.2 ile tek dosyaya toplandı; yapım girdileri her birinin `yapim/` dizininde, lisans metinleri
`LICENSES.txt` içinde. Klasör 12 MB (en büyüğü Marp Core'un 6 MB'lık dosyası).

Her uygulamanın bağımlılıkları kendi klasöründedir (`bagimlilik/marp/`, `bagimlilik/slidev/`, …); ortak köprü `quickjs` her klasörde birer kopyadır.

Kurulum (ağsız): `cd bagimlilik/<uygulama> && uv pip install --python $PY --offline --no-index --no-deps --require-hashes --find-links . -r requirements.txt`
