# Open Document Skills: ODT işleri (25 Aralık 2026)

Kaynak: https://github.com/leiverkus/open-document-skills, commit `5c9986b360e1e318fd8eff5d3538509dfad62a3b` (sürüm 1.15.0, MIT, Python).
Ana fabrikayla (`chain/fabrika/`) üretildi; fabrikanın kodu, ana dal ve Runner değişmedi. İmza ve usta onayı yok.

## Sonuç

44 ODT betiğinden **21'i paketlendi**; hepsi fabrikanın hakeminden PASS aldı (120 vektör; 57'si kaynağın kendi testlerinden).
Paketler 181–438 KB. Runner ve kapı sonuçları: `kanit/` (bu dosyanın sonundaki bölüm).

| Paket | Kaynak betik | Kaynak örneği | Sonuç türü |
| --- | --- | --- | --- |
| opendocument-create-from-markdown 1.2.0 | create_from_markdown | 1 | ODT |
| opendocument-create-minimal-odt | create_minimal_odt | 1 | ODT |
| opendocument-extract-text | extract_text `--json` | 5 | JSON |
| opendocument-replace-text | replace_text | 1 | ODT |
| opendocument-add-footnote | add_footnote | 5 | ODT |
| opendocument-list-notes | list_notes `--json` | 1 | JSON |
| opendocument-insert-blocks | insert_blocks | 4 | ODT |
| opendocument-delete-block | delete_block | 3 | ODT |
| opendocument-edit-table | edit_table `--add-row` | 2 | ODT |
| opendocument-restyle | restyle `--headings` | 2 | ODT |
| opendocument-list-citations | list_citations `--json` | 1 | JSON |
| opendocument-add-bookmark | add_bookmark | 7 | ODT |
| opendocument-add-reference | add_reference `--ref-to` | 3 | ODT |
| opendocument-add-sequence | add_sequence | 4 | ODT |
| opendocument-list-refs | list_refs `--json` | 1 | JSON |
| opendocument-add-toc | add_toc | 5 | ODT |
| opendocument-add-alphabetical-index | add_alphabetical_index | 1 | ODT |
| opendocument-add-index-mark | add_index_mark | 3 | ODT |
| opendocument-add-illustration-index | add_illustration_index | 2 | ODT |
| opendocument-add-bibliography | add_bibliography | 1 | ODT |
| opendocument-add-math | add_math `--mathml` | 4 | ODT |

Kaynağın testlerindeki doğrulamalar kıyas çıktıları üzerinde yeniden çalıştırıldı ve tuttu (`kanit/yazim/kontrol-g2.py`, `kontrol-g3.py`;
ilk altı paket için elle bakıldı).

## Paketlenmeyen 23 betik

| Betik | Neden |
| --- | --- |
| add_comment, track_change | Tarih verilmezse o anki saati yazar; kaynağın testleri hiç `--date` vermez. Tarih uydurmak gerekir. |
| list_comments, list_changes, resolve_changes | Örnek belgeleri yukarıdaki iki betikle, tarihsiz üretiliyor; saat örnek girdiye giriyor. |
| inspect_package | Çıktısına geçici dosya yolunu yazar; iki koşu farklı çıkar. |
| pack_fodt, unpack_fodt | Düz XML (.fodt) çıktısı/girdisi ortak bağlamanın üç sonuç türüne sığmıyor; `unpack_fodt` için tarihli belgelerde kıyas ile bağlama ayrışıyor. |
| convert, render, update_indexes, extract_template, apply_template | Dış program (LibreOffice `soffice`, `subprocess`). |
| add_citation, fill_citations | Dış kitaplık (`bibtexparser`); `add_citation` yalnız `list_citations` örnek belgesini kurmak için CSL-JSON yoluyla kullanıldı. |
| validate_refs, add_image | Bu turda ele alınmadı (engel bulunmadı; `validate_refs`'in `--strict` yolu `lxml` ister, `add_image` ikinci girdi olarak resim dosyası alır). `validate_refs` kıyas doğrulamalarında kaynak haliyle kullanıldı. |
| list_styles, pack_odt, inspect_template | Kaynağın testlerinde doğrudan örneği yok ya da girdisi dizin/şablon yolu. |
| _block_position, md_parser, odt_common | Komut satırı işi değil; yardımcı modüller (bağımlılık olarak paketlere girer). |

Paketlenen betiklerde alınmayan seçenekler her paketin `SKILL.md` sınırlar bölümünde yazılıdır (ör. `edit_table`'da yalnız satır
ekleme; `restyle`'da yalnız başlıklar; `add_reference`'da yalnız başvuru ekleme; `add_math`'te yalnız MathML).

## Kaynağa göre değişiklik (kullanıcı kararı: "saati yazan kısmı çıkar")

Kaynak dosyalar paketin `references/upstream/` dizininde değişmeden durur ve oradan çalışır. Ortak bağlama
`chain/fabrika/odt_baglama.py` her paketin `tool/main.py` dosyasının başına gömülür ve üç fark uygular:

1. `build_meta` (`create_minimal_odt.py` satır 185-196): belgeye `datetime.now()` yazan 194-195. satırlar çıkarılmış kopyası bağlanır.
2. `update_meta_for_edit` (`odf_lib/odf_common.py` satır 279-330): değiştirme zamanını yazan 315-317. satırlar çıkarılmış kopyası bağlanır.
3. Üretilen ODT arşivi, üyelerin sırası, içeriği ve sıkıştırma türü korunarak sabit 1980-01-01 tarihiyle yeniden yazılır.
   Bu bir çıkarma değil, eklenen bir adımdır; arşiv tarihleri saatten geldiği için gerekliydi.

Doğrulama: her paket için kıyas betiği değiştirilmemiş kaynağı çalıştırır, çıktısından yalnız saati alır (oluşturma/değiştirme
zamanı girdi belgesindeki değerine döner, arşiv sabit tarihle yeniden yazılır) ve iki ayrı koşuda aynı sonucu verir; hakem,
paketin çıktısının bununla bayt bayt aynı olduğunu doğrular.

## Denemeler (silinmedi)

- `denemeler/1.0.0-oldugu-gibi/`: Markdown becerisi kaynak olduğu gibi. Hakem **FAIL** (çıktı saate bağlı).
- `denemeler/1.1.0-exec/`: saat çıkarılmış, bağlama `exec` kullanıyordu. Hakem PASS, Runner iki koşu aynı, ama lisans ve güvenlik
  kapısı **KALDI** (`yasak çağrı: exec`). 1.2.0 aynı belgeyi `exec` kullanmadan üretir (çıktı bayt bayt aynı).

## Standarda ve konulan sınırlara uymayan yerler

- **Ortak kod ayrı bağımlılık klasöründe değil, her paketin içinde** (`references/upstream/`, paket başına yaklaşık 150–200 KB).
  Betikler `odf_lib`'i kendi üst dizinlerinde arıyor ve Runner'ın kafesinde yalnız Python ortamı ile paket görünüyor.
- **Çalışan kod kanıt dizininden yükleniyor**; standart §4.3 uyarlamada kanıt ile çalışan kopyanın ayrı yollarda durmasını ister.
- **Bağlama kısa değil ve fabrika dizinine bir dosya eklendi:** `chain/fabrika/odt_baglama.py` (ortak bağlama; fabrikanın gömme
  düzeniyle, `tablo.py` gibi kullanılır). Geçici dosya yazar, `sys.argv` ayarlar, çıktıyı yakalar, betiğin `SystemExit` reddini
  `INVALID_INPUT`'a çevirir, iki uyarlanmış tanımı kaynak modüllere bağlar ve arşivi yeniden yazar. Fabrikanın kodu değişmedi.
- **Rol ayrımı yok:** tanım ve bağlama aynı oturumda (üç yardımcı ajanla) yazıldı; test ile kod ayrı ellerden çıkmadı.
- **Girdi belgelerinin çoğu türetilmiş:** kaynağın testleri belgeyi çalışma anında (saatle) üretir. Paket örneklerinde aynı tarif ve
  aynı adımlar kullanıldı, belge saat çıkarılmış betiklerle üretildi. Korpus belgeleri (`tests/fixtures/corpus/`) olduğu gibidir.
- **Şemalar testlerden geniş:** bazı paketlerde seçeneklerin testte geçmeyen yasal değerleri de kabul edilir (ör. `add_toc` `at: end`,
  `add_reference` `display`); bunlar denenmedi. Konum seçiciler (anchor / paragraph / at) isteğe bağlı alanlardır; yanlış birleşimi
  şema değil betik reddeder ve bu ret vektörle sınanmadı.
- **Kaynakta olmayan bir kısıt eklendi:** `opendocument-edit-table` şemasında hücre değeri `-` ile başlayamaz (komut satırı seçeneği
  sanılmasın diye).
- `build_meta` kopyasının belge satırı hâlâ "current UTC creation-date" diyor (satır aynen kopyalandığı için).
- Paket içindeki `odf_lib/odf_common.py`, bu işler kullanmasa da ağ (`urllib`) ve dış süreç (`subprocess`) çağıran işlevler taşır.
- Standardın §8 bağımsız doğrulayıcısı ve Agent Skills doğrulayıcısı çalıştırılmadı.

## Kanıt

- `kanit/fabrika-hakem.txt`: 21 paketin hakem sonucu. `kanit/fabrika-denetle.txt`: iki ortamda yeniden kurma, 42/42 aynı özet.
- `kanit/yazim/`: iş tarifleri (`is*.py`), yazım aracı (`yaz.py`, `kur.sh`) ve kaynak testlerinin doğrulamalarını yeniden çalıştıran betikler.
  Bunlar fabrikanın parçası değildir; tanım dosyalarının nasıl yazıldığının kaydıdır.
- `kanit/sample-md.odt`: Markdown becerisinin ürettiği belge.

## Runner

`kanit/runner-1.txt`, `runner-2.txt`: 21 paketin her vektörü ve birer bozuk JSON, Runner'ın kendi komut satırıyla
(`python -m skillchain.runner run <ad> <sürüm> <sha256>`). İki koşuda da 141/141; her yanıt beklenen zarfla ve doğrudan
`tool/main.py` çağrısıyla aynı, çıkış kodları beklenenle aynı. İki koşunun çıktısı bayt bayt aynı.
