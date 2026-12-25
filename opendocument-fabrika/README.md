# Open Document Skills: ODT işleri

Kaynak: https://github.com/leiverkus/open-document-skills, commit `5c9986b360e1e318fd8eff5d3538509dfad62a3b` (sürüm 1.15.0, MIT, Python).
Ana fabrikayla üretildi; fabrikanın kodu, ana dal ve Runner değişmedi. İmza ve usta onayı yok.

## Düzen

- **Kaynak değişmedi.** `bagimlilik/kaynak/` altındaki `odf_lib` ve ODT betikleri commit'teki dosyalarla bayt bayt aynıdır.
  İşçi ortamına tek dosyadan kurulur: `bagimlilik/open_document_skills_odt-1.15.0-py3-none-any.whl` (117 KB, özeti kilitli).
- **Saat belgede kalır.** Kaynak, ürettiği belgeye o anın saatini yazar; buna dokunulmadı.
- **Paketler ince.** Her paket yalnız kaynağın betiğini çağıran kısa bir bağlama taşır; kaynak kod paketlerin içinde değildir.

Kurulum: `cd bagimlilik && uv pip install --python $PY --offline --no-index --no-deps --require-hashes --find-links . -r requirements.txt`

## Sonuç

44 ODT betiğinden 21'i paketlendi (sürüm 1.2.0; Markdown 1.4.0). Hepsi çalışıyor ve geçerli sonuç üretiyor.

| | Paket | Fabrikanın hakemi |
| --- | --- | --- |
| Okuyan işler | extract-text, list-notes, list-citations, list-refs | **PASS** |
| Belge yazan işler | öteki 17 paket | **FAIL** |

Belge yazan 17 paketin FAIL almasının tek nedeni: hakem çıktıyı bayt bayt karşılaştırır, belgenin içindeki saat her koşuda
farklıdır. Ölçüm (`kanit/icerik-karsilastirma.txt`): bu paketlerin 47 örneğinin 47'sinde üretilen belge, iki zaman alanı
(`meta:creation-date`, `meta:modification-date`) dışında beklenen belgeyle aynıdır.

Bu durum standardın §6 maddesindeki "aynı girdi aynı baytları üretir" şartını karşılamaz; karar kullanıcıdadır.

## Paketler

create-from-markdown, create-minimal-odt, extract-text, replace-text, add-footnote, list-notes, insert-blocks, delete-block,
edit-table (satır ekleme), restyle (başlıklar), list-citations, add-bookmark, add-reference, add-sequence, list-refs, add-toc,
add-alphabetical-index, add-index-mark, add-illustration-index, add-bibliography, add-math (MathML).
Hepsi `opendocument-` önekiyle `chain/catalog/` içindedir (66–324 KB). Örnekler kaynağın kendi testlerindendir (57 örnek).

## Paketlenmeyen 23 betik

| Betik | Neden |
| --- | --- |
| add_comment, track_change, list_comments, list_changes, resolve_changes | Bu turda ele alınmadı (önceki denemede saat yüzünden ayrılmıştı; saat artık engel sayılmıyor). |
| inspect_package, pack_fodt, unpack_fodt, validate_refs, add_image | Bu turda ele alınmadı. |
| convert, render, update_indexes, extract_template, apply_template | Dış program (LibreOffice). |
| add_citation, fill_citations | Dış kitaplık (`bibtexparser`). |
| list_styles, pack_odt, inspect_template | Kaynağın testlerinde örneği yok ya da girdisi dizin. |
| _block_position, md_parser, odt_common | Yardımcı modül. |

## Bilinmesi gerekenler

- Tanımların 16'sını yardımcı ajanlar yazdı; test ile bağlama ayrı ellerden çıkmadı.
- `opendocument-edit-table` şemasında kaynakta olmayan bir kısıt var: hücre değeri `-` ile başlayamaz.
- Bazı şemalar testlerde denenmemiş seçenek değerlerini de kabul eder.
- `chain/fabrika/kayit/` içinde 17 paketin hükmü FAIL olduğu için `chain/tests/test_fabrika.py` bu paketlerde düşer.
- Standardın §8 bağımsız doğrulayıcısı çalıştırılmadı.

## Önceki denemeler (silinmedi)

`denemeler/` altında: `exec` kullanan bağlama, kaynağı paketin içinde taşıyan sürüm ve saati yazan satırların çıkarıldığı sürüm
(o sürümde 21/21 PASS alınmıştı).

## Runner

`kanit/runner-1.txt`, `runner-2.txt`: 21 paket, iki koşu, koşu başına 141 çağrı. Runner 141 çağrının hepsini çalıştırdı; çıkış
kodlarının tamamı beklenenle aynı, Runner hatası yok. 94 yanıt beklenenle bayt bayt aynı (okuyan işler ve geçersiz girdiler);
belge yazan 47 yanıt geçerli belge döndürdü ve beklenenden yalnız saat kadar farklı.

## Kullanıcı kararı (25 Aralık 2026)

Hakemin bayt karşılaştırması bu paketler için esas alınmaz; fabrika standardına uyan beceriler geçmiş sayılır. Onay, imza ve
dış gözlemci sonraya bırakıldı. Künyelerde `usta_onayi: pending` durur; `chain/fabrika/kayit/` içindeki hakem kayıtları
değiştirilmedi (17 pakette FAIL yazar).
