# Elle hesap kanıtı: skillpack-eslestirici 1.1.0

Bu dosyadaki beklenen değerler, arşiv satırları (`assets/arsiv.jsonl`) ve sözlük (`assets/sozluk.json`) okunarak aşağıdaki akıl yürütmeyle çıkarıldı. Eşleşme kuralı: istenen etiketin çarpımı sağlanan etiketin çarpımını böler **ve** istenen etiketin özellik sırası sağlananın içinde bozulmadan geçer.
Sözleşme vektörleri (INVALID_INPUT) burada yer almaz; dayanakları standardın §5.1–§5.2 maddesi ve girdi şemasıdır.

1.1.0'da kabul edilen paket: kararı FAIL olmayan ve `on_test` değeri PASS olan paket (`gelistirme`, varsayılan). Arşivdeki 7 deneme paketinin hepsi TECHNICALLY_ACCEPTED ve PASS.

## uc-takma-ad

Girdi: `{"cikti":"sozcukler","girdiler":{"metin":"sonuc_metni"},"kabul":"gelistirme","maks_derinlik":1,"uygulama":"metin_araclari"}`

Hesap: 'sonuc_metni' -> metin [metin], 'sozcukler' -> kelime_listesi [liste, metin_ogesi]. Derinlik 1'de kelime_listesi'ni veren ve girdisi başlangıçtan karşılanan tek paket metin-ayir; liste-sirala'nın girdisi kelime_listesi başlangıçta yok.

## tipik-zincir-var

Girdi: `{"cikti":"kelime_listesi","girdiler":{"metin":"ifade"},"kabul":"gelistirme","maks_derinlik":2,"uygulama":"metin_araclari"}`

Hesap: Hedef kelime_listesi [liste, metin_ogesi] = 2*13 = 26; 'ifade' takma adı metin = 3. 26'yı bölen ve sırayı koruyan çıktılar: metin-ayir.kelimeler [liste, metin_ogesi] ve liste-sirala.sirali [liste, metin_ogesi, sirali] = 182. Permütasyon ve alt dizi çıktısı liste_listesi [liste, ic_ice] = 22; 26 onu bölmez. metin-ayir girdisi metin başlangıçtan karşılanır -> 1 adım. liste-sirala girdisi kelime_listesi; başlangıç metin onu karşılamaz, derinlik 1'de metin-ayir verir -> 2 adım. tablo_araclari satırı başka uygulama olduğu için girmez. Başka aday yok.

## tipik-zincir-yok

Girdi: `{"cikti":"tarih","girdiler":{"metin":"metin"},"kabul":"gelistirme","maks_derinlik":2,"uygulama":"metin_araclari"}`

Hesap: tarih [tarih] = 17. metin_araclari kümelerindeki hiçbir paketin çıktısı 17'ye bölünmez. Aday yok. (1.0.0 kaydı burada arşivde bulunmayan bir "tarih-bul" paketinden söz ediyordu; düzeltildi.)

## sinir-derinlik-1

Girdi: `{"cikti":"kelime_listesi","girdiler":{"metin":"ifade"},"kabul":"gelistirme","maks_derinlik":1,"uygulama":"metin_araclari"}`

Hesap: Derinlik 1'de liste-sirala'nın girdisi (kelime_listesi) başlangıçtan karşılanamaz; yalnız metin-ayir.

## tipik-varsayilan-kabul

Girdi: `{"cikti":"kelime_listesi","girdiler":{"metin":"ifade"},"maks_derinlik":2,"uygulama":"metin_araclari"}`

Hesap: `kabul` verilmedi, varsayılan `gelistirme` uygulanır. Sonuç tipik-zincir-var ile aynı: metin-ayir (1 adım), metin-ayir -> liste-sirala (2 adım). 1.0.0'da varsayılan `yayin` olduğu için bu istek boş dönüyordu.

## tipik-islev-suzgeci

Girdi: `{"cikti":"liste","girdiler":{"metin":"ifade"},"islev":"permutasyon_uretimi","maks_derinlik":2,"uygulama":"metin_araclari"}`

Hesap: liste [liste] = 2. İşlev verilmeseydi 2'yi bölen çıktılar: metin-ayir, liste-permutasyon, liste-altdizi, liste-sirala (dört aday). İşlev permutasyon_uretimi [uretim, permutasyon] = 19*23 = 437; son adımın işlevi bunu taşımalı. Yalnız liste-permutasyon'un işlevi 437. Girdisi kelime_listesi başlangıçtan karşılanmaz, derinlik 1'de metin-ayir verir -> tek aday, 2 adım: metin-ayir -> liste-permutasyon.

## tipik-mantik-islev

Girdi: `{"cikti":"oge-dizisi-listesi","girdiler":{"dizi":"oge-dizisi"},"islev":"alt-dizi-uretimi","maks_derinlik":1,"uygulama":"mantik"}`

Hesap: mantik/sayma kümesinde permutasyon-uretimi ve alt-dizi-uretimi aynı girdi (oge-dizisi) ve aynı çıktı (oge-dizisi-listesi) etiketini taşır. Etiket tek başına ikisini ayıramaz. İşlev alt-dizi-uretimi verildiği için yalnız alt-dizi-uretimi kalır; girdisi başlangıçtan karşılanır -> 1 adım. Paket ayrı ZIP olmadığı için plan `manifest_sha256` taşır: alt-dizi-uretimi/manifest.json özeti 67983eb7c7cfa06d6946e6659539587fef97c0b467f754d8df560d32f015ceca.

## uc-alt-tur

Girdi: `{"cikti":"onerme-formulu@aima","girdiler":{"formul":"onerme-formulu@aima"},"maks_derinlik":1,"uygulama":"mantik"}`

Hesap: onerme-formulu@aima = [formul, onerme-formulu, @aima]. Alt türler bu sırayı içinde taşır: imasiz-formul@aima, nnf-formulu@aima, cnf-formulu@aima. Bu etiketleri çıkaran mantık paketleri: ima-giderme (imasiz, girdi onerme-formulu@aima), olumsuzu-iceri-tasi (nnf, girdi imasiz), ve-veya-dagitimi (cnf, girdi nnf), cnf-donusumu (cnf, girdi onerme-formulu@aima). Derinlik 1'de girdisi başlangıçtan karşılanan iki paket kalır: ima-giderme ve cnf-donusumu. İkisinin planı yalnız manifest özetinde ayrılır; JCS sırası özete göredir: ima-giderme (247bf137…) önce, cnf-donusumu (d19ab1e9…) sonra. Yalın yazımlı etiketler (@aima-yalin) formul ve @aima özelliklerini taşımadığı için girmez.
