# Open Document Skills: ilk beceri (Markdown'dan ODT), 25 Aralık 2026

Kaynak: https://github.com/leiverkus/open-document-skills, commit `5c9986b360e1e318fd8eff5d3538509dfad62a3b` (sürüm 1.15.0, MIT, Python).
Ana fabrikayla (`chain/fabrika/`) üretildi; fabrika, ana dal ve Runner değişmedi. İmza ve usta onayı yok.

## Sonuç

| Deneme | Ne yapıldı | Fabrikanın hakemi | Runner |
| --- | --- | --- | --- |
| 1.0.0, olduğu gibi | Kaynak değişmeden, betiğin `main()` işlevi çağrıldı | **FAIL**: ODT üretildi (çıkış 0) ama baytlar beklenenle aynı değil | koşulmadı |
| ara deneme | Yalnız saati yazan iki satır çıkarıldı | paketlenmedi; iki koşuda üye içerikleri aynı, dosya baytları hâlâ farklı (arşiv tarihleri) | - |
| **1.1.0** | Saat çıktıdan çıkarıldı (aşağıdaki iki değişiklik) | **PASS 4/4**, paket pytest'i 4 geçti | **iki koşu 5/5, bayt bayt aynı** |

1.0.0'ın ham kaydı: `denemeler/1.0.0-oldugu-gibi/` (hüküm, kilit, tanım, bağlama, arşiv). 1.1.0: `chain/catalog/opendocument-create-from-markdown-1.1.0.zip`
(225 KB), tanımlar `chain/fabrika/beceriler/opendocument-create-from-markdown/`, kanıt `kanit/`.

## Kaynağa göre değişiklik (kullanıcı kararı: "saati yazan kısmı çıkar")

Kaynak dosyalar paketin `references/upstream/` dizininde değişmeden durur ve oradan çalışır. İki tanımın uyarlanmış kopyası
`tool/main.py` içindedir ve yüklenen modüllerde özgününün yerine bağlanır:

1. `build_meta` (`skills/odt/scripts/create_minimal_odt.py` satır 185-196): `meta:creation-date` öğesine `datetime.now()` yazan
   194-195. satırlar çıkarıldı. Öteki satırlar aynen kopyadır.
2. `pack_dir_as_odf` (`odf_lib/odf_common.py` satır 119-143): iki `archive.write` çağrısı (134 ve 138-142), dosyanın yazılma anı
   yerine sabit 1980-01-01 tarihini taşıyan `archive.writestr` ile değiştirildi. Bu bir çıkarma değil, değişikliktir; arşiv
   tarihleri saatten geldiği için gerekliydi.

Doğrulama: değiştirilmemiş kaynağın çıktısından yalnız oluşturma zamanı ve arşiv tarihleri alındığında elde edilen dosya,
paketin ürettiği dosyayla bayt bayt aynıdır (`references/upstream-oracle.py`; kıyas iki ayrı koşuda aynı çıktıyı verdi).
Üretilen belge (`kanit/sample-md.odt`) kaynağın kendi testinin baktığı öğeleri taşıyor: başlık düzeyleri 1 ve 2, Strong/Emphasis/Code
biçemleri, bağlantı, bir dipnot, bir tablo. Örnek, kaynağın testindeki `SAMPLE_MD` metnidir.

## Standarda ve konulan sınırlara uymayan yerler

- **Ortak kod ayrı bağımlılık klasöründe değil, paketin içinde.** Betikler `odf_lib`'i kendi üst dizinlerinde arıyor ve Runner'ın
  kafesinde yalnız Python ortamı ile paket görünüyor; kaynağı değiştirmeden başka yol bulamadım. Paket bu yüzden 225 KB
  (220 KB'ı değişmemiş kaynak).
- **Bağlama kısa değil.** `perform` geçici dosya yazar, `sys.argv` ayarlar, standart çıktıyı susturur ve iki uyarlanmış tanımı
  `exec` ile kaynak modüllerin içine bağlar. Bu, "giriş dosyasındaki bağlama" sınırını zorlayan yeni koddur.
- **Çalışan kod kanıt dizininden yükleniyor** (`references/upstream/`); standart §4.3 uyarlamada kanıt ile çalışan kopyanın ayrı
  yollarda durmasını ister. Fabrikanın ürettiği dosya kümesi başka bir yere kaynak dosyası koymaya izin vermiyor.
- `build_meta` kopyasının belge satırı hâlâ "current UTC creation-date" diyor (satır aynen kopyalandığı için).
- Paket içindeki `odf_lib/odf_common.py`, bu iş kullanmasa da ağ (`urllib`) ve dış süreç (`subprocess`) çağıran işlevler taşıyor.
- Tek örnek var (kaynağın uçtan uca testi tek metin kullanıyor); `--title` ve `--theme` seçenekleri pakete alınmadı.
- Rol ayrımı yapılmadı: tanım ve bağlama aynı oturumda yazıldı. Standardın §8 bağımsız doğrulayıcısı çalıştırılmadı.

## Öteki ODT işleri

Henüz başlanmadı. ODT yazan her iş aynı paketleyiciyi kullandığı için aynı iki değişikliği gerektirir; düzenleme işleri ayrıca
`update_meta_for_edit` içinde saati yazar (`odf_common.py` satır 317).
