# Open Document Skills: ODT işleri

Kaynak: https://github.com/leiverkus/open-document-skills, commit `5c9986b360e1e318fd8eff5d3538509dfad62a3b` (sürüm 1.15.0, MIT, Python).
Ana fabrikayla üretildi; fabrikanın kodu, ana dal ve Runner değişmedi. İmza ve usta onayı yok.

## Düzen

- **Kaynak ayrı bağımlılık klasöründe:** `bagimlilik/` (596 KB). İçinde kaynağın `odf_lib` kitaplığı ve ODT betikleri
  (`kaynak/`), bunlardan kurulan tek dosya (`open_document_skills_odt-1.15.0-py3-none-any.whl`, 117 KB, özeti kilitli) var.
- **Kaynakta tek değişiklik:** saati yazan beş satır çıkarıldı (`bagimlilik/saat-cikarildi.diff`):
  `create_minimal_odt.py` 194-195 (oluşturma zamanı) ve `odf_lib/odf_common.py` 315-317 (değiştirme zamanı). Başka satır değişmedi.
- **Paketler ince:** her paket yalnız kaynağın betiğini çağıran kısa bir bağlama taşır (`chain/fabrika/beceriler/opendocument-*/perform.py`).
  Kaynak kod paketlerin içinde değildir. Paketler 66–324 KB; büyük olanlar örnek belgeleri taşıyanlardır.

Kurulum: `cd bagimlilik && uv pip install --python $PY --offline --no-index --no-deps --require-hashes --find-links . -r requirements.txt`

## Sonuç

44 ODT betiğinden 21'i paketlendi. Hakem 21/21 PASS (120 vektör, 57'si kaynağın kendi testlerinden); iki ortamda yeniden kurma
42/42 aynı özet. Runner ve kapı sonuçları `kanit/` içinde.

| Paket | Kaynak betik | Kaynak örneği |
| --- | --- | --- |
| opendocument-create-from-markdown 1.3.0 | create_from_markdown | 1 |
| opendocument-create-minimal-odt | create_minimal_odt | 1 |
| opendocument-extract-text | extract_text `--json` | 5 |
| opendocument-replace-text | replace_text | 1 |
| opendocument-add-footnote | add_footnote | 5 |
| opendocument-list-notes | list_notes `--json` | 1 |
| opendocument-insert-blocks | insert_blocks | 4 |
| opendocument-delete-block | delete_block | 3 |
| opendocument-edit-table | edit_table `--add-row` | 2 |
| opendocument-restyle | restyle `--headings` | 2 |
| opendocument-list-citations | list_citations `--json` | 1 |
| opendocument-add-bookmark | add_bookmark | 7 |
| opendocument-add-reference | add_reference `--ref-to` | 3 |
| opendocument-add-sequence | add_sequence | 4 |
| opendocument-list-refs | list_refs `--json` | 1 |
| opendocument-add-toc | add_toc | 5 |
| opendocument-add-alphabetical-index | add_alphabetical_index | 1 |
| opendocument-add-index-mark | add_index_mark | 3 |
| opendocument-add-illustration-index | add_illustration_index | 2 |
| opendocument-add-bibliography | add_bibliography | 1 |
| opendocument-add-math | add_math `--mathml` | 4 |

Öteki paketlerin sürümü 1.1.0'dır.

## Paketlenmeyen 23 betik

| Betik | Neden |
| --- | --- |
| add_comment, track_change | Tarih verilmezse o anki saati yazar; kaynağın testleri hiç tarih vermez. |
| list_comments, list_changes, resolve_changes | Örnek belgeleri yukarıdaki iki betikle, tarihsiz üretiliyor. |
| inspect_package | Çıktısına geçici dosya yolunu yazar; iki koşu farklı çıkar. |
| pack_fodt, unpack_fodt | Düz XML dosyası; bu turda bağlaması yazılmadı. |
| convert, render, update_indexes, extract_template, apply_template | Dış program (LibreOffice). |
| add_citation, fill_citations | Dış kitaplık (`bibtexparser`). |
| validate_refs, add_image | Bu turda ele alınmadı. |
| list_styles, pack_odt, inspect_template | Kaynağın testlerinde örneği yok ya da girdisi dizin. |
| _block_position, md_parser, odt_common | Yardımcı modül. |

## Bilinmesi gerekenler

- **Bağlamada saatle ilgili bir adım kaldı:** kaynak, arşive dosya eklerken o anın tarihini damgalıyor ve bu satır silinerek
  giderilemiyor. Bağlama, üretilen ODT dosyasını aynı içerikle sabit 1980-01-01 tarihiyle yeniden yazar (beş satır).
- **Girdi belgelerinin çoğu türetilmiş:** kaynağın testleri belgeyi çalışırken üretir; paket örneklerinde aynı tarif ve adımlarla
  üretildi. Beş korpus belgesi kaynaktaki haliyledir.
- **Rol ayrımı yok:** tanımların 16'sını yardımcı ajanlar yazdı; test ile bağlama ayrı ellerden çıkmadı.
- `opendocument-edit-table` şemasında kaynakta olmayan bir kısıt var: hücre değeri `-` ile başlayamaz.
- Bazı şemalar testlerde denenmemiş seçenek değerlerini de kabul eder.
- Standardın §8 bağımsız doğrulayıcısı çalıştırılmadı.

## Önceki denemeler (silinmedi)

`denemeler/` altında: kaynak olduğu gibi (hakem FAIL, saat), `exec` kullanan bağlama (kapı KALDI) ve kaynağı paketin içinde
taşıyan 21 paket ile ortak bağlama dosyası (`1.0.0-gomulu/`).
