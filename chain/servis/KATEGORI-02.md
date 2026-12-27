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
