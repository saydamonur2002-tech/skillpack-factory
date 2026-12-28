# Kategori 02 — Dosya ve Cihaz Yönetimi

Linear PAT-253, Kategori 02. İşçi içinde örtük dosya sistemi ve cihaz erişimi §6 uyarınca yasaktır. Açık çalışma alanı, dosya yolları ve işlemler koordinatör tarafından `skillchain.localfiles` katmanına verilir. Beceri paketleri mevcut JSON sözleşmeleri üzerinden giriş ve çıkış verisini işler.

## Yerel dosya işlemleri

Linux üzerinde `chain/` dizininden örnek kullanım:

```sh
python -m skillchain.localfiles --root /path/to/workspace filesystem-search <<'JSON'
{"directory":"source","pattern":"*.txt"}
JSON
```

`--root` koordinatörün verdiği kullanıcı çalışma alanıdır. İsteklerin tüm yolları bu köke göre görelidir. `.` kök dizini seçmek için yalnız dizin parametresinde kabul edilir. Alt dizinler ve düzenli tek bağlantılı dosyalar bağlantı izleme kapalı dosya tanıtıcıları üzerinden açılır. Dosya ağacında sembolik/çoklu bağlantı veya özel dosya reddedilir. Bağlantı sayısı, derinlik ve dosya boyutu denetlenir.

| Görev | Ortam işlemi | Beceri paketi ve veri aktarımı |
| --- | --- | --- |
| 2.1 | `filesystem-search` | Ad/yol glob araması `paths` listesi üretir. `include_text: true` seçeneğiyle UTF-8 belge içeriği alınır; `text-search-bm25` açık belge içeriğini sıralar. |
| 2.2 | `filesystem-move` | `file-rename-plan` tarafından planlanan tekil `from` ve `to` değerleri `source` ve `target` olarak verilir. Hedefin üzerine yazılmaz. |
| 2.7 | `filesystem-sync` | Dosya özetleri `file-sync-plan` girdisine dönüştürülür. `copy` sonuçları kaynak ve hedefin plan anındaki SHA-256 değerlerine bağlanır. Hedefteki fazladan dosyalar korunur. |
| 2.8 | `filesystem-backup` | `backup-manifest` paketinin `files` çıktısı `manifest` olarak verilir. Hedef ağacında yeni dosyalar yazılır, mevcut farklı dosyalar korunur. |
| 2.10 | `filesystem-stat` | `files` boyutları ve göreli yolları `directory-size-aggregate` girdisine dönüştürülür. Büyük dosyalarda `include_sha256: false` ile yalnız boyut okunur. |

CLI istek/yanıt alanları:

- `filesystem-search`: `{"directory":"source","pattern":"*.txt"}` → `{"paths":["a.txt"]}`. Glob göreli dosya yolu üzerinde büyük/küçük harfe duyarlıdır. `include_text` seçeneği 500 belge ve toplam 48 KiB serileştirilmiş belge bütçesi içinde `documents` alanını da üretir.
- `filesystem-move`: `{"source":"source/a.txt","target":"target/a.txt"}` → `{"from":"source/a.txt","to":"target/a.txt"}`. Çakışma varsa hata.
- `filesystem-stat`: `{"directory":"source","include_sha256":true}` → `{"files":[{"path":"a.txt","bytes":8,"sha256":"…"}]}`; `include_sha256` varsayılanı `true`.
- `filesystem-sync`: `{"source_directory":"source","target_directory":"target","copies":[{"path":"a.txt","source_sha256":"…","target_sha256":null}]}` → `{"copied":["a.txt"],"unchanged":[]}`. Mevcut hedef değişecekse beklenen SHA-256 belirtilir. Hedef işleme süresince koordinatörün münhasır yönetiminde olmalıdır.
- `filesystem-backup`: `{"source_directory":"source","target_directory":"backup","manifest":[{"path":"a.txt","sha256":"…"}]}` → `{"copied":["a.txt"],"unchanged":[]}`.

Başarı CLI yanıtı `{"ok":true,"result":…}` ve çıkış kodu 0. Hatalı istek/işlem `{"ok":false,"error":"…"}` ve çıkış kodu 2. İşlem dosya/dizin oluşturabilir, ancak dosya bazında atomik yazım ve özet bağları kullanır. Birden fazla dosyanın kopyalanması tek işlem değildir; tamamlanan kayıtlar aynı planla yeniden denenebilir. Hedef ağaçları kaynaktan ayrı olmalıdır. Kaynak/başka hedef değişiklikleri özet kontrolüyle reddedilir.

Kabul koşusu `python -m pytest -q chain/tests/test_category02_localfiles.py`. Tüm yazma ve okuma testleri geçici pytest çalışma alanındadır. İzole Runner ile beş gerçek dosya zinciri kabulü `python chain/tests/category02_file_chains.py` komutuyla Linux CI içinde çalışır.

## Mevcut SkillPack kabul kanıtı (27 Aralık 2026)

`7c2cdf9eea59ea29df696a267c5b9c3b939026f1` temelindeki Kategori 02'ye bağlı 28 tekil işlev paketi denetlendi. Mevcut 28 arşiv için standart kalite kapısında engelleyici bulgu yok. `uret.py --denetle --offline` ile 28 arşiv bayt düzeyinde aynı. [GitHub Actions gerçek Linux Runner koşusunda](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52080384692) 8 parçanın tümü başarılı, 804/804 kabul vektörü ve 8×19 izolasyon denetimi başarılı. Ortam işlevleri ayrı katmanda geliştirilir; yalnız paket kabul koşusuna dayanarak kategori tamamlanmış sayılmaz.

## Şifreleme ve disk görüntüsü işlemleri

Bu ortam katmanı gerçek dosya işlemlerini açık çalışma alanında gerçekleştirir. Anahtar ve nonce üretimi `skillchain.localcrypto` içinde, doğrulanmış şifreleme ve çözme işlevleri `file-encrypt` ve `file-decrypt` paketlerindedir. `secret-key-provider` dosyası yalnız sahibi tarafından okunabilir, 32 baytlık rastgele anahtar içerir. CLI yanıtlarına anahtar veya açık dosya içeriği yazılmaz.

```sh
python -m skillchain.localcrypto --root /path/to/workspace secret-key-provider <<'JSON'
{"path":"file.key"}
JSON
python -m skillchain.localcrypto --root /path/to/workspace encrypt-file <<'JSON'
{"source":"input.txt","target":"encrypted.json","key_path":"file.key"}
JSON
python -m skillchain.localcrypto --root /path/to/workspace decrypt-file <<'JSON'
{"source":"encrypted.json","target":"restored.txt","key_path":"file.key"}
JSON
```

1 MiB üst sınırına kadar dosya, en çok 8192 baytlık parçalara ayrılır. Her parça aynı dosya için benzersiz XChaCha20-Poly1305 nonce ve dosyanın boyutunu, biçimini, parça sırasını ve toplamını doğrulayan ek veriyle çalıştırılır. Çözümde tüm doğrulamalar tamamlandıktan sonra yeni hedef görünür hale gelir. Var olan hedef veya anahtar değiştirilmez. Kaynak ve hedeflerin erişim kapsamı `--root` ile belirlenir. Anahtarın kaybında şifreli verinin bu yöntemle çözülmesi mümkün değildir.

`skillchain.localdisk` 512 bayt sektörlü düzenli dosya biçiminde disk görüntüsü kullanır. Dört birincil MBR bölümüne kadar bölüm oluşturma ve okuma, sınırlı bayt aralığı okuma ve bağımsız `archive-recover` paketine veri sağlama desteklenir. GPT, genişletilmiş bölümler ve fiziksel blok cihazı yönetimi bu uygulamanın kapsamında değildir. `disk-partition-create` yeni seyrek disk görüntüsü oluşturur; mevcut dosyanın üzerini yazmaz. Bölüm başlangıcı 0 olamaz ve bölümler çakışamaz.

```sh
python -m skillchain.localdisk --root /path/to/workspace disk-partition-create <<'JSON'
{"image":"fixture.img","disk_sectors":100,"partitions":[{"type":131,"start":1,"length":50,"bootable":false}]}
JSON
python -m skillchain.localdisk --root /path/to/workspace disk-partition-inspect <<'JSON'
{"image":"fixture.img"}
JSON
python -m skillchain.localdisk --root /path/to/workspace disk-block-read <<'JSON'
{"image":"fixture.img","offset":0,"length":512}
JSON
```

`disk-recover-zip` işlemi `image`, `offset`, `length`, `target_directory` alanları alır; 4096 bayta kadar açık disk görüntüsü aralığını deterministik `archive-recover` işlevine verir ve CRC doğrulaması geçmiş sıkıştırılmamış ZIP yerel kayıtlarını hedefe yeni dosyalar olarak yazar. Var olan dosyaları değiştirmez. Tamamlanmamış bir dosya kaydı kurtarma sonucu sayılmaz. ZIP dışında veya sıkıştırılmış ZIP kayıtları için ayrıca bir kurtarma işlevi gerekir.

Geçici test verileri üzerinde `python -m pytest -q chain/tests/test_category02_disk_crypto.py` çalıştırılır. Gerçek Runner zincir testi `python chain/tests/category02_disk_crypto_chains.py`; şifreli veri/anahtar değiştirme, boş dosya, çok parçalı dosya, MBR ve eksik ZIP merkezi dizini sınamalarını içerir.

İlk beş dosya zinciri [#52083470846](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52083470846) ile gerçek Linux Runner ortamında başarıyla tamamlanmıştır. Bu koşu `890c2f6e824750c80e8f1d50300d0b74d88d93af` çalışma dalı sürümünü doğrular.

Şifreleme ve disk görüntüsü zincirleri [#52086938576](https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52086938576) ile gerçek Linux Runner ortamında başarıyla doğrulanmıştır (`5e517e32`).

## Sistem kaynakları, donanım ve çevre birimleri

`skillchain.localsystem` Linux procfs/sysfs bilgilerini açık köklerden okur. Gerçek kullanımda varsayılan kökler `/proc` ve `/sys` olup, testlerde aynı biçimlerin sentetik karşılıkları kullanılır. Sabit öznitelik yolları dışındaki veriler okunmaz; sembolik bağlantılar kök içinde çözülmelidir.

| Görev | Ortam işlemi | Beceri paketi ve veri aktarımı |
| --- | --- | --- |
| 2.11 | `disk-inventory` | `/sys/block` sektör, kapasite, çıkarılabilirlik ve salt okunur durumunu, `/proc/mounts` bağlama noktalarını raporlar. Görüntü bölümleme ve yerleşim doğrulaması ayrı disk işlemleriyle yapılır. |
| 2.12 | `system-metrics-read` | `/proc/stat` ardışık toplam CPU sayacı farkları ve `/proc/meminfo` kullanılan bellek baytlarını `system-metrics-summarize` girdisi olarak üretir. |
| 2.15 | `hardware-probe` | CPU/NUMA çevrimiçi aralıkları, DMI ürün/üretici modeli, PCI aygıt ve sınıf kimlikleri, USB kimlikleri ve `hardware-report-parse` için anahtar=değer raporu. |
| 2.16 | `peripheral-inventory` ve `peripheral-configure` | USB VID/PID ve uygun seri numarasıyla `peripheral-descriptor-parse` girdisi oluşturur. Ayrı açık yetkiyle verilen Linux seri/TTY cihazının baud, veri biti, parite ve durdurma biti yapılandırması termios üzerinden yapılır. |

```sh
python -m skillchain.localsystem system-metrics-read <<'JSON'
{"count":3,"interval_ms":1000}
JSON
python -m skillchain.localsystem hardware-probe <<'JSON'
{}
JSON
python -m skillchain.localsystem disk-inventory <<'JSON'
{}
JSON
python -m skillchain.localsystem peripheral-inventory <<'JSON'
{}
JSON
```

Seri cihaz yapılandırması açık `--device` seçimi gerektirir. Örneğin, yalnız kullanıcının bu iş için seçtiği ve erişimine izin verdiği seri cihazda `python -m skillchain.localsystem --device /dev/ttyUSB0 peripheral-configure` ve `{"baud":9600,"data_bits":8,"parity":"none","stop_bits":1}`. Cihazın kabul ettiği ayar geri okunur; uyuşmazlıkta önceki ayar geri yüklenir. Bu işlem USB aygıtının donanım sürücüsü değiştirme veya yazıcı yapılandırma aracı değildir. Testler gerçek cihaz yerine geçici pseudo-terminal kullanır.

Kaynak ölçümü 1–100 örnek, 50–5000 ms aralık destekler. CPU hesapta guest sayaçları ikinci kez toplanmaz. Bellek kullanımı `MemTotal − MemAvailable` şeklinde ölçülür. Donanım test fixture'ı ve gerçek Runner zinciri sırasıyla `chain/tests/test_category02_system.py` ve `chain/tests/category02_system_chains.py` yollarında bulunur.

Sistem kaynakları, disk envanteri, donanım ve çevre birimi zincirleri [çalışma dalı kabul kaydı](https://github.com/saydamonur2002-tech/skillpack-factory/commit/c44a14e68a2d0e85f947aeb977bc5d0ed018e591/checks) ile gerçek Linux Runner ortamında başarıyla doğrulandı (`c44a14e6`).

## Dosya sınıflandırma, arşiv ve dönüştürme

`skillchain.localformats` açık çalışma alanındaki dosyaları sabit özetli SkillPack işlevlerine aktarır ve yeni hedefler oluşturur. `--root` ve dosya yolları `localfiles` ile aynı kapsam kurallarına tabidir.

| Görev | Ortam komutu | Uygulanan kapsam |
| --- | --- | --- |
| 2.3 | `classify` | İlk 64 bayttan PNG/JPEG/PDF/ZIP/GIF/gzip imzaları, geri kalanında `unknown`; tüm dosyanın SHA-256 ile eş kopya grupları. |
| 2.4 | `archive-create`, `archive-extract`, `compress`, `archive-split`, `archive-join` | ZIP ve TAR oluştur/aç, gzip/bzip2/xz sıkıştır/aç, ham arşiv parçalama ve birleştirme. |
| 2.5 | `convert-text`, `convert-rgb`, `convert-docx` | UTF-8, UTF-16 LE/BE, Latin-1 ve CP1252 karakter kodlaması ve satır sonu dönüştürme; ham RGB'den PPM/PGM; DOCX paragraf metninden HTML. |

```sh
python -m skillchain.localformats --root /path/to/workspace convert-text <<'JSON'
{"source":"input.txt","target":"output.txt","source_encoding":"cp1252","target_encoding":"utf-8","newline":"lf"}
JSON
python -m skillchain.localformats --root /path/to/workspace archive-create <<'JSON'
{"directory":"source","paths":["a.txt","nested/b.txt"],"target":"archive.zip","format":"zip"}
JSON
python -m skillchain.localformats --root /path/to/workspace archive-extract <<'JSON'
{"source":"archive.zip","target_directory":"restored","format":"zip"}
JSON
```

`classify` isteği `{"directory":"source"}`. `compress` isteği `{"source":"input.txt","target":"input.gz","format":"gz","mode":"compress"}` (`format` `gz`, `bz2`, `xz`; `mode` `compress`, `decompress`). `archive-split` isteği `{"source":"archive.zip","target_directory":"parts","part_size":1024}`; `archive-join` isteği `{"paths":["parts/part-0001","parts/part-0002"],"target":"joined.zip"}`. `convert-rgb` isteği `{"source":"raw.rgb","target":"image.pgm","width":2,"height":1,"format":"pgm"}` ve `convert-docx` isteği `{"source":"input.docx","target":"output.html"}`.

Metin dönüşümü girdisi en çok 4096 bayt, arşiv oluşturma toplam dosya içeriği en çok 32 KiB, arşiv açma girdisi ve DOCX arşivi en çok 48 KiB (ayrıca standart JSON girdi sınırı). RGB ham piksel dizisi 1–32 piksel genişlik/yükseklik; DOCX dönüşümü yalnız `word/document.xml` paragraf metni. Mevcut hedefler korunur. Arşiv çıkarma dosya bazlı atomik yazımdır, bütün arşivin tek işlem halinde aktarımı değildir. Bu paketlerin alan sözleşmeleri ve desteklenen biçimleri arşiv içi `SKILL.md` ve `schema/` altında tanımlıdır.

Yeni `text-encoding-convert` paketi KUDÜS ve BABİL bağımsız rol çıktılarıyla fabrikanın mevcut hattında üretilmiştir. 99/99 kabul vektörü ve pytest geçti, paket iki üretimde bayt düzeyinde eşit (`c778524574bb27e82719095f98d54345ae6f817d9d1f67405a52225c83de46e1`). Üçüncü taraf gömülü bağımlılık yoktur; Python standart kitaplığı kodlayıcıları kullanılır. Paket için gerçek Runner ve Usta incelemesi ayrı kapılardır.

## Uygulama kurma, kaldırma ve güncelleme

`skillchain.localpackages` açıkça seçilen sahibi tarafından yönetilen ayrı bir çalışma ortamına, ayrı bir wheelhouse'taki SHA-256 ile sabitlenmiş yerel Python wheel uygulamalarını `uv pip install --offline --no-deps --no-build` ile kurar. Sistem Python'una veya işletim sistemi paket yönetimine değişiklik yapmaz. `package-dependency-resolve` paketinin sıralaması kurulum isteğine, `package-update-plan` çıktısı yeni sabit sürümlü wheel seçimine bağlanır. Wheel metadata'sındaki geçişli gereksinimler doğrulanır. Başarısız kurulum veya eksik bağımlılık aktif ortamı değiştirmez.

```sh
python -m skillchain.localpackages --environment /path/to/managed-env --wheelhouse /path/to/wheels package-install <<'JSON'
{"packages":[{"name":"example-app","version":"1.0.0","wheel":"example_app-1.0.0-py3-none-any.whl","sha256":"<wheel SHA-256>"}]}
JSON
python -m skillchain.localpackages --environment /path/to/managed-env --wheelhouse /path/to/wheels package-list <<'JSON'
{}
JSON
python -m skillchain.localpackages --environment /path/to/managed-env --wheelhouse /path/to/wheels package-remove <<'JSON'
{"names":["example-app"]}
JSON
```

Güncelleme aynı kurulum komutuna doğrulanmış yeni `version`, `wheel` ve `sha256` kaydının verilmesidir. Her işlem benzersiz paket kümesinin `generations/<sha256>/site` altındaki kurulu dosyalarını envanterle bağlar ve `state.json` dosyasını atomik etkinleştirir. Eski nesiller geri dönme olanağı için tutulur; kaldırma paketi etkin ortamdan çıkarır. Etkin nesil dosyaları doğrudan düzenlenmemelidir. Python uygulamalarını kullanırken bytecode önbelleği oluşturmayı önlemek için `python -B` kullanılır. Yalnız x.y.z sürüm kimlikli yerel wheel'ler ve açık bağımlılık kümesi desteklenir. İnternet deposu, sistem çapında kurulum ve Debian/FreeBSD paket biçimleri kapsam dışındadır.

Sentetik wheel kurulum, güncelleme, kaldırma, eksik bağımlılık, değişmiş paket/nesil özeti ve CLI kontrolleri `chain/tests/test_category02_packages.py`. Sınıflandırma, arşiv, dönüşüm, paket bağımlılığı, güncelleme ve kaldırmanın gerçek Runner zinciri `chain/tests/category02_package_format_chains.py`.

## Güncel ana dalın otomasyon reçeteleriyle uyum

Ana dala sonradan birleştirilen `90cf66d6` sürümü Kategori 02'nin 16 deterministik plan reçetesini `chain/fabrika/otomasyon/recipes.json` altında içerir. Mevcut reçeteler ve diğer kategorilerin değişiklikleri korunmuştur. Yeni `text-encoding-convert` Kategori 2.5'in ek atomik işlevi olarak katalogda yer alır; mevcut görüntü dönüştürme reçetesi değiştirilmemiştir. Açık ortam adaptörleri reçetelerin işçi kafesi dışında kalan dosya, cihaz ve paket işlemlerini sağlar.

Bu kategoriye özel gerçek Runner reçete kabulü `chain/` dizininden `python -m fabrika.otomasyon.kabul --report /tmp/category02-recipes.json --only 2.{1..16}` ile tekrar üretilebilir; SP03 workflow shard 0 bu raporu da saklar.
