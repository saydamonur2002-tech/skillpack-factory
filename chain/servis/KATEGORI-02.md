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
