# LLM standardına ek: Linear beceri kataloğu (PDF siteleri ve arşiv uygulamaları)

- Tarih: 2026-12-19
- Dal: llm-standart (main'e birleştirilmedi)
- Kaynak belge: Linear, "Beceri kataloğu — açık küçük LLM'ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", proje "Yerel LLM ile Uygulamasız Linux — Beceri Kataloğu ve Deney".
- Belgedeki işlev tablosu 50 satır; ayrıca 25 açık küçük LLM listesi.

## Eşleme

- 300 paketlik katalogda (main) PDF ya da arşiv işlevi yok: örtüşme 0.
- LLM standardının 17 kategorisiyle örtüşen: 31 Yapay zekâ özeti (kategori 12), 32 PDF çevir (kategori 11), 30 PDF karşılaştır (pdf-metin-cikar + kategori 3 text-diff-lines zinciri), 33 PDF'den Markdown (yalnız metin, pdf-metin-cikar ile aynı iş).
- Açık küçük LLM'ler: belgeye göre function profiline uymuyor (model ağırlığı Python işlevi değil); paketlenmedi.

## Bu dalda paketlenenler (kurulum gerektirmeyen, lisansı uygun işlevler)

| Belge # | İşlev | Beceri | Vektör | Hakem (gerçek CLI) |
|---|---|---|---|---|
| 35 | ZIP oluştur | zip-arsivi-olustur | 43 | PASS |
| 36 | ZIP aç | zip-arsivi-ac | 45 | PASS |
| 37 | Arşiv denetle | zip-butunluk-denetimi | 35 | PASS |
| 38 | TAR oluştur | tar-arsivi-olustur | 40 | PASS (kismi) |
| 38 | TAR aç | tar-arsivi-ac | 41 | PASS (kismi) |
| 10 | JPEG'den PDF | jpeg-pdf-donustur | 39 | PASS |
| 49 | UUE kodla | uue-kodla | 32 | PASS |
| 49 | UUE çöz | uue-coz | 36 | PASS |
| 50 | Arşiv yorumu oku | zip-yorumu-oku | 27 | PASS |
| 50 | Arşiv yorumu yaz | zip-yorumu-yaz | 26 | PASS |
| 41 | Çok parçalı arşiv: böl | arsiv-parcala | 33 | PASS |
| 41 | Çok parçalı arşiv: birleştir | arsiv-parca-birlestir | 24 | PASS |

Hepsi ilk koşuda PASS; `uret.py --denetle` ayni; kapı GECTI. pytest koşmadı: ortamda pytest yok (onaylı 8 paket arasında değil).

Tasarım kararları (belge karar vermediği için yürütücü verdi, usta onayına açık):
- ZIP yalnız sıkıştırmasız (stored) yazılır; deflate çıktısı zlib sürümüne göre değişebildiği için bayt bayt aynılık bozulurdu. Açarken deflate okunur.
- Kodla/çöz, oku/yaz, böl/birleştir ikişer ayrı paket (standart §3 tek iş). Belge TAR için zaten iki paket diyordu.
- Ad kuralları (zip-slip) üye adına uygulanır.

## Paketlenmeyenler

- pypdf 6.17.0 (BSD-3-Clause) isteyen PDF işlevleri: 1, 2, 3/4/5 (sayfa seç, eş anlamlı), 7 (kısmen), 8, 20, 21, 22, 23, 25, 33 (kısmen), 34. pypdf kurulumu ayrı onay ister ve fabrikanın tek runtime profili (sales-csv-read künyesi) pypdf içermediği için yeni bir runtime profili gerekir.
- 39 GZ/BZ2/XZ: belge "algoritma parametre mi ayrı paket mi kararı senin" diyor; ayrıca sıkıştırma çıktısı kütüphane sürümüne bağlı olabilir. Usta kararı bekliyor.
- 42 kurtarma kaydı (özgün Reed-Solomon, "büyük iş"): sıraya alınmadı.
- 40 şifreli ZIP: belgede "inceleme" (pycryptodomex lisansı okunmadı).
- Belgede "dışarıda" olan 21 işlev ve "mimari katmanı" olan 2 işlev.

## Ajanların raporladığı yorumlar (sözleşmeye kural eklenmedi)

- Çıktı sınırı 524.288 bayt; perform bunu denetlemez, sarmalayıcı/runner sınırıdır. 1000 üyeli TAR ve 1 MiB'lık ZIP açma sınırına bu yüzden tam ulaşılamıyor (tar-arsivi-* kismi).
- tar-arsivi-olustur ad bölmede en soldaki uygun `/` (Python tarfile en sağdakini seçer; bayt farkı olabilir); devmajor/devminor `0000000\0` (tarfile NUL yazar).
- tar-arsivi-ac: GNU `ustar ` magic v7 gibi okunur; rakamsız sayı alanı geçersiz (tarfile 0 sayar).
- zip-yorumu-oku/yaz: yorumun içinde sona oturan sahte EOCD varsa "son kayıt" kuralı onu seçer.
- uue-coz: uzunluğu aşan grup kuyruğu atılır (binascii reddeder).
- kalite/kapi.py e-posta deseni uzun Base64 metinlerde yavaş (5–10 sn).

## PDF işlevleri (pypdf 6.17.0 çalışma profili), 2026-12-19

- Kullanıcı "İkisini de kur" dedi: pytest 8.4.2 (+ iniconfig, packaging, pluggy, pygments; künyedeki test kilidinden hash'li) ve pypdf 6.17.0 (wheel SHA-256 5bd82726…, chain/requirements-pdf.txt) /home/py312'ye kuruldu.
- 25 becerinin hakemi pytest ile yeniden koşuldu: hepsi geçti.
- Üreticiye ek çalışma profili eklendi: tanim.py içindeki isteğe bağlı `EK_BAGIMLILIK`, bağımlılığı künyenin runtime.dependencies alanına (scope runtime) ve license.components alanına (scope skill, tam lisans metni licenses/) yazar; NOTICE ve LICENSE buna göre değişir. EK_BAGIMLILIK olmayan paketlerin baytları değişmedi (uret --denetle ayni). URETICI_SURUMU 0.2.0'da bırakıldı (artırılsaydı 325 arşivin hepsi değişirdi); usta kararı.
- pdf-metin-cikar (işlev 34): 35 vektör, gerçek CLI PASS, pytest 35 geçti, denetle ayni, kapı GECTI. DOGRULUK kismi (pypdf'in boşluk sezgileri basit durumların ötesinde elle türetilemiyor).
- pdf-metin-cikar yorumları: boş kullanıcı parolalı RC4 belgeyi pypdf kendisi çözüyor ama is_encrypted doğru olduğu için sözleşmeye göre geçersiz; ` %PDF` ve `%pdf-` başlığını pypdf açıyor, sözleşme reddediyor; strict=False ile onarılabilen bozuk xref geçerli sayılıyor.
- Kalan PDF işlevleri PDF yazıyor (birleştir, sayfa seç, döndür, sayfa no, filigran, kırp, form, sıkıştır, onar, böl). Çıktı baytları pypdf'in yazıcısına bağlı; elle bağımsız beklenti kurmak pypdf yazıcısını yeniden yazmak demek. Doğrulama yöntemi usta kararı bekliyor.
- Kapı GECTI ama yeni açık bulgular var (istisna eklenmedi, usta kararı): orta 4 = pypdf LICENSE metnindeki telif sahibi e-posta adresleri (depo kopyası ve pdf-metin-cikar ZIP'i; xlsxwriter için aynı türde istisna kayıtlı, lisans metni değiştirilemez); düşük 1 = K-BAGIMLI, pypdf requirements-runtime.txt'de değil (ayrı requirements-pdf.txt'de). Önceki taban: orta 4 açık (benford-first-digit, titration-calc telefon deseni).

## PDF yazan işlevler, ilk dört (kaynak kıyası, usta kararı 2026-12-19 "pypdf ile kıyas")

- Üreticiye kaynak kıyası eklendi: tanim.py'de `UPSTREAM` (depo, commit, giriş, sembol, kanıt dosyaları) ve `ORACLE_BETIK` varsa künyede implementation `upstream_adapted`, source kaydı (https://github.com/py-pdf/pypdf, commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598 = etiket 6.17.0; kurulu wheel ile bayt bayt aynı), references/upstream/ altında pypdf/_writer.py, _page.py, _reader.py, references/upstream-oracle.py ve oracle türü `upstream`. Bu becerilerde §7.2.3 gereği bağımsız başarı vektörü aranmaz; kaynak kıyası aranır. Kanıt kopyaları chain/fabrika/kaynaklar/ altında.
- Beklenenler KUDÜS'ün oracle betiğiyle, pypdf ayrı süreçte doğrudan çağrılarak, beceri koşusundan önce alındı; üç koşuda (iki farklı PYTHONHASHSEED/TZ) bayt bayt aynı.

| İşlev | Beceri | Vektör | Hakem (gerçek CLI + pytest) |
|---|---|---|---|
| 1 PDF birleştir | pdf-birlestir | 28 | PASS ilk koşu |
| 4 (3, 5) sayfa seç | pdf-sayfa-sec | 31 | ilk koşu FAIL 1, düzeltme sonrası PASS |
| 20 döndür | pdf-dondur | 33 | ilk koşu FAIL 1, düzeltme sonrası PASS |
| 23 kırp | pdf-kirp | 41 | ilk koşu FAIL 1, düzeltme sonrası PASS |

- FAIL nedeni test tarafı: `page-float` ([1.0]) ve `angle-float` (90.0) vektörleri. JCS 1.0'ı 1 yazdığı için CLI'ye geçerli girdi gidiyor; vektör temsil edilemez. Üç vektör çıkarıldı, yeni kilit; eski hükümler hukum-1-FAIL.json.
- Doğruluk düzeyi `sozlesme`. ZIP'ler büyük (725–970 KB), çünkü 1000 sayfalık sınır vektörlerinin beklenen PDF'leri vectors.json içinde.
- Ajan yorumları (usta kararı): pdf-kirp MediaBox karşılaştırması pypdf float'ından (kod en kısa ondalık yazımıyla, oracle tam ikili değerle; vektörlerde yalnız tam gösterilebilen değerler var, ayrışma sınanmadı); pypdf FloatObject 8 anlamlı basamak yazar (CropBox 0.0001'e kadar sapabilir); pdf-dondur toplamı 360'a indirgemez (450 gibi); MediaBox'ı olmayan sayfayı pypdf hatasız yazar; strict=False ile kesik belge kurtarılabiliyor.
- Kalan PDF işlevleri: 2 böl (çok çıktı), 7 sıkıştır (zlib sürümüne bağlı, bayt aynılığı riski), 8 onar, 21 sayfa numarası, 22 filigran, 25 form doldur, 33 PDF'den Markdown (yalnız metin).

## PDF işlevleri, kalan altı (kaynak kıyası; kullanıcı "İstisnasız devam", 2026-12-19)

| İşlev | Beceri | Vektör | Hakem (gerçek CLI + pytest) |
|---|---|---|---|
| 2 böl | pdf-bol | 30 | PASS ilk koşu |
| 8 onar | pdf-onar | 30 | PASS ilk koşu |
| 7 sıkıştır (yalnız yinelenen/başvurulmayan nesne silme) | pdf-sikistir | 28 | PASS ilk koşu |
| 22 filigran | pdf-filigran | 29 | PASS ilk koşu |
| 21 sayfa numarası | pdf-sayfa-numarasi | 30 | PASS ilk koşu |
| 25 form doldur | pdf-form-doldur | 27 | PASS ilk koşu |

- Kapı istisnası eklenmedi (kullanıcı kararı); pypdf kaynaklı açık bulgular büyüdü.
- 33 PDF'den Markdown için ayrı paket yapılmadı: belgede "tarif (yalnız metin)", yani pdf-metin-cikar ile aynı iş.
- pdf-sikistir: akış sıkıştırma (zlib) kapsam dışı bırakıldı, çünkü zlib sürümüne göre bayt değişebilir; çıktı girdiden büyük olabilir.
- **Belirlenimlilik açığı, pdf-form-doldur:** pypdf'in görünüm üreticisi (generic/_appearance_stream.py) WinAnsi dışı metin için kodlamayı bir Python kümesinden seçiyor; seçim PYTHONHASHSEED'e bağlı. Örnek: "ş" ya da "Ayşe" değeri tohuma göre cp1250 ya da cp1254 ile yazılıyor, çıktı baytı değişiyor. "ğ", "ı" (yalnız cp1254'e sığar) ve ASCII değerler belirlenimli. Vektörlerde belirlenimsiz değer yok. Runner işçiyi PYTHONHASHSEED=0 ile koşturduğu için runner içinde sonuç sabit, ama standart §7.2.4 farklı tohumla aynılık istiyor. Usta kararı gerekiyor (değer karakter kümesini daraltmak, auto_regenerate ya da başka tarif, ya da paketi geri çekmek).
- Ajan yorumları: filigranda damga kullanıcı uzayında (0,0)'a basılır (MediaBox kökü 0 olmayan sayfada sayfa köşesiyle çakışmaz) ve damganın CropBox'ına kırpılır; sayfa numarası katmanı create_blank_page kutusuna kırpılır, kökü 0 olmayan sayfada numara görünmeyebilir; pypdf içerik akışını yeniden yazar (sözleşmedeki baytlar çıktıda satır sonlarıyla); form doldurmada pypdf /NeedAppearances false yazar, başlık %PDF-1.3 olur; pdf-bol aralık dışındaki bozuk sayfayı denetlemez.

## İşlev 39: GZ, BZ2, XZ (usta kararı 2026-12-19: üç ayrı paket)

| Paket | Vektör | Doğruluk | Hakem (gerçek CLI + pytest) |
|---|---|---|---|
| gz-sikistir-ac | 62 | bagimsiz (compress gövdesi GNU gzip 1.12 ile aynı; açma vektörleri elle kurulmuş akışlar ve GNU gzip) | PASS ilk koşu |
| bz2-sikistir-ac | 59 | kismi (boş olmayan compress beklenenleri libbzip2 1.0.8 çıktısı) | PASS ilk koşu |
| xz-sikistir-ac | 62 | kismi (boş olmayan compress beklenenleri liblzma 5.4.5 çıktısı) | PASS ilk koşu |

- Her paket `compress` ve `decompress` kipli; veri en çok 32.768 bayt; son akıştan sonra hiçbir bayt kabul edilmez (Python'un hazır işlevleri bunu yutar, uygulama ayrıca denetler); açma sınırı aşıldığı anda durur. pdf-form-doldur kararı: olduğu gibi kalıyor.
- Belirlenimlilik notu: `decompress` her ortamda aynı. `compress` baytları sıkıştırma kitaplığına bağlı (gz başlığı sabit, OS baytı 255; gövde zlib 1.3; bzip2 1.0.8; liblzma 5.4.5). Başka bir zlib (ör. zlib-ng) ya da liblzma sürümünde compress baytları değişebilir; macOS/Windows'ta denenmedi.
- Ajanların belirsiz bulduğu yerler: gz başlığındaki FHCRC (BABİL denetliyor, sözleşme "atlanır" diyor; vektörde yanlış FHCRC yok); xz sağlamasız akış ve LZMA2 dışı süzgeç; bzip2 "randomised" bloğu; xz bellek sınırı yok.
