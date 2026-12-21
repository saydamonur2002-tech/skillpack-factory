# Leibniz MASSIVE kümeleri (20 Ara 2026)
Kaynak: Amazon MASSIVE 1.1, CC BY 4.0. Copyright Amazon.com Inc. or its affiliates. SLURP CC BY 4.0. Sözcük listeleri: pnp-dil/sozcukler-massive (tüm bölümler).
Usta kararı (20 Ara 15:39): her sözcük yeni bir asalla kendi kavramı; kavramlar arası bağ yok. Kod değişmedi.
Biçim: <dil>/<NNNN>.txt, her dosya ayrı Leibniz sözlüğü: ilk satır "onaylandi", 64 "ozellik" + 64 "soz" satırı (son küme daha az).
Asallar her kümede 2'den 311'e (ilk 64 asal), çünkü okuyucu en çok 64 özellik tutar (sor_leibniz.c satır 27, 194).
Özellik adı sözcüğün kendisi; 23 baytı aşan sözcükte "uzunNN" (okuyucu özellik adını en çok 23 bayt okur, satır 194).
160 baytı aşan 437 sözcük girmedi (okuyucu ifadeyi en çok 159 bayt tutar, satır 247-254): okunamayan.tsv.

## 21 Ara 2026 10:20: kök tablosu olmayan diller (usta "liebnez hafızasına dilleri ekleyelim")
18 dile UniMorph tablosu (lemma, biçim, etiket) bağlandı: af afr, am amh, ar ara, az aze, bn ben, el ell, fa fas, fi fin, he heb, hi hin, hy hye, is isl, ja jpn, kn kan, lv lav, mn khk, sq sqi, sw swc. Kaynak raw.githubusercontent.com/unimorph/<iso3>; lisans her dilin README'sinde: CC BY-SA 3.0 (jpn CC BY 4.0). Kaynak: Wiktionary ya da Wikipedia (README'ler).
README'sinde lisans yazmayan cym, kat, kor, slv, tel kullanılmadı. Tablosu bulunamayan: jv, km, ml, ms, my, ta, th, vi, zh-cn, zh-tw. Toplam 15 dilde kök bağı yok.
Birden çok lemması olan biçim bağlanmadı (belirsiz, BAGLAR-SAYIM.tsv). ja, zh, th, km, my MASSIVE'de sözcüklere bölünmemiş, çoğu "sözcük" bir tümce.

## 21 Ara 2026 10:35 düzeltme: dil ayrı kümede (usta "Basit küme mimarisini hatırladın mı?", 19 Ara kuralı)
Sabahki diller arası bağ öteki dillerin sözcüklerini tr kümelerine yazmıştı (37 dilden 2.636 soz satırı). Kaldırıldı: her dilin sözcükleri ve kök bağları yalnız kendi klasörünün kümelerinde; diller arası bağ hafızada yok, kümeler arası bağı eşleştirici kurar. Kimlik betiği (leibniz-kimlik.sh) yalnız sözcüğün kendi dilinin klasörüne bakar.
