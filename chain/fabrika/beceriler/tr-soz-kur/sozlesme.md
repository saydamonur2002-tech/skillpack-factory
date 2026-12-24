# tr-soz-kur 0.1.0 sözleşmesi

Görev: parçalarından bir Türkçe söz kurar. Parçalar: kökün değingesi, köksesi, kökün kalanı, kökün türü ve sırasıyla
ek etiketleri. Çıktı kurulan sözdür (yazılışı ve yazılıştaki parçaları).

Usta (23 Aralık 2026): "bensenoğ da ki kelime olusumu ve türkçede ki gramerden cümle kurma işini yapabiliren bir
skillpack … parcalardan-bütün olusturması … çıktı anlam … kurallar o 9 sayfalaık mantıksal lm"; "kelime işlemci bul
=> paketle => sonra RAR MİMARİSİNİ bagla"; "uygun olması için latince yazması ve o işlemi yapması yeterli";
"kural kalsın paketle". Bu paket kelime işlemcidir (söz kurar). Tümce, sözlerin RAR ile bütünlenmesidir ve bu
paketin dışındadır (bir iş bir beceri).

Girdi: `{"deginge", "kokses", "kalan", "tur", "ekler"}`; beşi de zorunlu, başka alan yok.

- Kök = değinge + kökses + kalan; kararlı kök = değinge + kökses (Kökses Teorisi: kökses ünlü + ünsüz, değinge
  köksesin önündeki tek ünsüz ya da yok). Harfler küçük Türkçe harf.
- Kararlı kök yapısına uymayan kök (`su`, `o`, `ve`, `bu`) `kokses` boş, `deginge` boş, kökün tamamı `kalan`da
  verilir. Yapıya uyan kök bu yolla verilemez (geçersiz girdi).
- `tur` ve `ekler` kaynak sözlüğün (TRmorph) etiketleridir, açılı ayraçsız: `N`, `V`, `Adj`, `N:prop`,
  `Prn:pers:1s`; `pl`, `p1s`…`p3p`, `acc`, `dat`, `loc`, `abl`, `gen`, `ins`, `past`, `evid`, `cont`, `fut`, `aor`,
  `neg`, `abil`, `1s`…`3p`, `vn:inf`, `caus`, `pass` ve diğerleri. Sıra girdideki sıradır; beceri ek eklemez,
  çıkarmaz, sırayı değiştirmez.

Kural: kök sözlükte aranır; kökün sözlük sınıfından başlanarak yalnız kaynağın izin verdiği ek sırasıyla ilerlenir;
etiket dizisi girdiye tam eşit olan yolda ses kuralları uygulanır (ünlü uyumu, tampon ses, yumuşama, ünlü düşmesi,
zamir çekimi). Yazım: özel ada (`N:prop`) gelen ek kesme imiyle ayrılır, cins ada gelen ek ayrılmaz.
Özel ada gelen yapım eki de ayrılmaz (TDK: `Ankaralı`, `Kantçı`): ilk ekten hemen sonra yeni bir tür etiketi
(`N`, `Adj`, `V`, `Adv`) geliyorsa ilk ek yapım ekidir; `0` eki (ek-eylem) yapım eki sayılmaz (`Ali'ydi`).

Sonuç:
- `{"durum": "tamam", "soz", "kok", "kararli_kok", "parcalar"}`; `parcalar` sözün yazılışındaki kök ve ek öbekleri
  (özel adda kesme imi ayrı parça). `kararli_kok` yapısız kökte boş dizgi.
- `{"durum": "bilmiyorum", "neden", "bicimler"}`; neden: `kok-yok` (kök sözlükte yok), `ek-dizisi-yok` (bu kök bu
  türle ya da bu ek sırasıyla kurulamıyor), `cok-bicim` (birden çok yazılış çıkıyor; `bicimler` hepsini taşır, biri
  seçilmez). Kök tahmin edilmez, ek uydurulmaz.

Kapsam dışı: sayı yazımı, m'li ikileme, isteğe bağlı konuşma dili biçimleri (`burda`), birleşik adlar
(`buzdolabı`), tümce kurma, anlam.
