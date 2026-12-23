# Eğitim (ANTİ-JEPA) — başlangıç

Dayanak: ustanın `eğitim.SKILL.md` metni ve 23 Aralık 2026 iletileri: "egitimi bilyorsun ANTİ-JEPA başla. =>
git pedagolojik dili bul. githubdan al. anaokuldan -üniye kadar. adım aıdm … basit çok ve farklı", "Meb den
al => özellikle eski olanları => ve günümüze kadar gel. bulamazsın normal => sadece uygun olanları repodan al",
"Al o arşivi".

Usta onayı, imza, paket **üretilmedi**. Bu adım arşive ya da veriye hiçbir şey yazmaz; yalnız sınar ve sayar.

## Bulunan kaynaklar (GitHub)

| Depo | Lisans | İçerik | Karar |
| --- | --- | --- | --- |
| `cetin9/tymm` | Apache-2.0 | MEB Maarif Modeli öğrenme çıktıları, 5-6-7. sınıf, MEB sayfasından birebir | **Alındı** (Türkçe yazılmış 5 ders; İngilizce dersi alınmadı). `kaynak/tymm/` |
| `yaso09/MEB-Arsiv` | GPL-3.0 | 287 çoktan seçmeli soru; kademe ve ders bilgisi yok, yazısı bozuk | **Alındı** (ustanın isteğiyle), kullanılmıyor. `kaynak/meb-arsiv/` |
| `furkanotuk/meb-mufredat-curl-bot` | lisans yok | yalnız bir indirme betiği, veri yok | Alınmadı |
| `baris636/maarif1` | lisans yok | 1. sınıf hece-kelime-cümle sayfası | Alınmadı (lisans yok) |

**Eski MEB programları bulunamadı.** GitHub'da eski müfredat, eski ders kitabı ya da Tebliğler Dergisi içeren,
lisansı belli bir depo çıkmadı. Bulunan tek kademeli MEB verisi günümüze (2026-2027 programı) aittir ve yalnız
ortaokul 5-6-7'yi kapsar. Anaokulu, ilkokul 1-4, 8. sınıf, lise ve üniversite için kaynak yok.

## Adım 1: kademe kademe söz sınaması

`python3 egitim/adim.py` (`chain/` içinden, ~5 dakika). Kademeler küçükten büyüğe işlenir. Her kademede
öğrenme çıktısı tümcelerinin sözleri çıkarılır; önceki kademede görülmemiş her söz `leibniz-ayir`'a verilir.
Söz kök ve eke ayrılıyorsa "ayrılan", ayrılamıyorsa "bilmiyorum" sayılır. Her söz küçük bir iştir
(basit, çok, farklı). Hiçbir söz düzeltilmez ya da tahmin edilmez.

Sonuç (23 Aralık 2026):

| Kademe | Tümce | Söz | Yeni söz | Ayrılan | Tek köklü | Bilmiyorum |
| --- | --- | --- | --- | --- | --- | --- |
| 5. sınıf | 565 | 1250 | 1250 | 1234 | 813 | 16 |
| 6. sınıf | 600 | 1321 | 659 | 650 | 471 | 9 |
| 7. sınıf | 616 | 1337 | 538 | 529 | 373 | 9 |
| Toplam | 1781 | — | 2447 | 2413 | 1657 | 34 |

"Tek köklü": bütün ayrışımları aynı kökü veren söz. Kalan ayrılan sözlerde birden çok kök adayı vardır
(ör. `öğretmenler`: `öğret` ya da `öğretme`); biri seçilmez.

Bilinmeyen 34 söz (`sonuc/kademe-*.json` içinde tam liste):

- Tireli birleşikler: `neden-sonuç`, `kök-yaprak`, `Hücre-doku-organ-sistem-organizma`, `Kâğıt-kalemle`, `Kur’an-ı`
- Sayı sözleri (sayı kuralları aktarılmadı): `üç`, `dört`, `altıdan`, `birinci`, `VII-XIII`, `XI-XIII`
- Kaynak metinde bölünmüş söz parçaları: `larından`, `nın`, `ceği`, `lumsal`, `şığın`, `ç`
- Sözlükte olmayan sözler: `ikizkenar`, `çeşitkenar`, `Biyoçeşitliliği`, `Biyoçeşitliliğin`, `analojik`,
  `desimetreküp`, `Tahiyyat`, `Kunut`, `Kâfirun`, `Nâs`, `naklî`, `fıkhi`, `itikadi`
- Kısaltma ve harf: `TYMM`, `PDF'i`, `cc`, `N`

Bu koşu sırasında ayırıcıda iki eksik bulundu ve giderildi: kaynak sözlükteki vurgu imi (1.532 kökte, ör.
`tablo`, `siyah`, `nitelik`) siliniyor; kıvrık kesme imi (’) kabul ediliyor.

## Adım 2: tümceden yöntem (kök dizisi + ek ilişkileri)

`python3 egitim/adim2.py` (~5 dakika). Dayanak: Eratalay 2019, s. 37 — "Sözcükler, değişmeyen sözcük kökleri ile
sınırları belirli eklerin birleşiminden oluşmaktadır." Ustanın onayladığı okuma: kök = adım (ne), ek = ilişki,
köklerin sırası = adımların sırası. Seçim ustanın ölçüsüyle: birden çok ayrışım varsa en az eklisi; en az
eklide eşitlik varsa seçim yapılmaz.

Örnek (T.K.5.11, "Konuşmasında sınıflandırma yapabilme"):
`konuşma` (iyelik, bulunma) → `sınıf` (lan, ettirgen, ad-eylem) → `yap` (yeterlik, ad-eylem).

Sonuç (23 Aralık 2026), tümce düzeyi:

| Kademe | Tümce | Tam | Kök dizisi | Bilmiyorum |
| --- | --- | --- | --- | --- |
| 5. sınıf | 565 | 5 | 319 | 241 |
| 6. sınıf | 600 | 13 | 331 | 256 |
| 7. sınıf | 616 | 12 | 381 | 223 |
| Toplam | 1781 | 30 | 1031 | 720 |

- **Tam:** her sözde tek ayrışım; kökler, sıra ve bütün ek ilişkileri belli.
- **Kök dizisi:** adımların sırası belli; en az bir sözde ek ilişkisi belirsiz (aynı kök, eşit ekli birden çok
  ayrışım; ör. `içeriğine`: senin / onun).
- **Bilmiyorum:** en az bir sözde kök belirsiz ya da söz ayrılamadı.

Söz düzeyi (15.109 söz): 8.799 tek, 5.438 kök belli, 770 kök belirsiz, 102 ayrılamadı.

Bilmiyorum kalan 720 tümcenin nedeni:

| Tümce | Neden |
| --- | --- |
| 418 | Yalnız büyük harf: tümce başındaki söz, sözlükteki özel adla aynı yazılıyor (`Bir` / `bir`, `Yazısında`: `Yazı` özel adı / `yazı`). 105 farklı söz. |
| 164 | Yalnız gerçek kök belirsizliği: `açıklar` (`açık`+lar / `açıkla`+r), `toplar`, `planlar`, `ortaya`. 54 farklı söz. |
| 48 | Yalnız ayrılamayan söz (adım 1'deki 34 söz). |
| 90 | Bunların birleşimi. |

"Kök belli" ama ilişkisi belirsiz kalan sözlerin başında bağlaç ve edatlar var: `ve` (693 kez), `yönelik` (290),
`ile` (187), `ilgili`, `ilişkin`, `için`. Bunlarda kök tek, tür birden çok (ör. `yönelik`: sıfat / edat).

Tam liste: `sonuc/yontemler.jsonl` (her tümce için adımlar), özet: `sonuc/yontem-ozet.json`.

## Adım 3: tümceden kararlı kök dizisi

`python3 egitim/adim3.py` (~5 dakika). Dayanak: Göktaş, *Kökses Teorisi* (`leibniz/kaynak/kokses.md`): kararlı kök
= değinge + kökses, tek hece; "isimlere, fiillere, kavramlara, bağlaçlara ne varsa hepsine kararlı kökler
üzerinden geçilir" (s. 31). Adım 2'deki en az ekli ayrışımların kökleri `kokses-ayir` ile kararlı köküne indirilir;
adayların kararlı kökü aynıysa söz tektir.

Örnek (FB.6.3.9.c, "Denetleyici ve düzenleyici sağlığı konusunda bulduğu bilgileri doğrular."):
`den` → `ve` → `düz` → `sağ` → `kon` → `bul` → `bil` → `doğ`.

Sonuç (23 Aralık 2026):

| Kademe | Tümce | Tam | Bilmiyorum |
| --- | --- | --- | --- |
| 5. sınıf | 565 | 511 | 54 |
| 6. sınıf | 600 | 565 | 35 |
| 7. sınıf | 616 | 594 | 22 |
| Toplam | 1781 | 1670 | 111 |

Adım 2 ile karşılaştırma: orada 30 tümce tam, 1031 kök dizisi, 720 bilmiyorum idi.

Neden bu kadar değişti:

- Adım 2'de kök belirsiz kalan sözlerin adayları aynı kararlı köke iniyor: `açıklar` (`açık` / `açıkla`) → `aç`;
  `toplar` → `top`; `Bir` / `bir` → `bir`; `Yazısında` (`Yazı` / `yazı`) → `yaz`. Tümce başı büyük harf sorunu bu
  düzeyde kalmıyor, çünkü büyük harf ses ayrımı değil.
- Kalıplaşmış biçimler de aynı köke iniyor: `ol` dizisindeki 23 yazılışın 23'ü `ol` (adım 2 ölçüsüyle 14'ü).

Kalan 111 tümce: 102 kez söz hiç ayrılamadı (adım 1'deki sözler), 30 kez adaylar farklı kararlı köke indi
(`dua` / `duâ`, `plan` / `plân`: sözlükte düzeltme imli ikinci kayıt; `bunlar`: `bu` / `bun`).

**Bu düzeyin bedeli.** Kararlı kök kaba bir kimliktir:

- Farklı kökler birleşiyor: 814 kök 374 kararlı köke indi. `kara`, `karar`, `kare`, `kart`, `karış`, `karşı` → `kar`;
  `ayet`, `ayna`, `aynı`, `ayır` → `ay`; `algoritma`, `altın`, `algı` → `al`.
- Kural alıntı sözlere de uygulanıyor: `mükemmel` → `mük`, `evren` → `ev`. Kitap kararlı kökü Türkçenin yapısı
  sayar ama hangi sözün Türkçe kökenli olduğunu söyleyen bir liste vermez.
- Yapıya uymayan 31 kök olduğu gibi kaldı (`ve` 693 kez, `problem`, `strateji`, `bu`, `grup`).
- Ek ilişkileri bu dizide yok; yalnız adımların sırası var.

Yani adım 2 ayrıntılı ama çoğu tümcede kararsız; adım 3 kararlı ama kaba. İkisi birlikte okunmalı.

Tam liste: `sonuc/kararli-kok-dizileri.jsonl`, özet: `sonuc/kararli-kok-ozet.json`.

## Adım 4: tümceyi RAR ilkesiyle bütüne eşitleme

`python3 egitim/adim4.py`. Dayanak ve sonuç: `rar/RAR.md`. Adım 3'te tam çıkan 1.670 tümcenin her biri 1 değerinde
bir bütündür (her parça 1, bağ artı, 1+1=1). 1.255 farklı tümce 1.238 farklı bütüne iniyor; aynı bütüne eşitlenen
16 küme yalnız eki farklı tümcelerdir. "değil" sözü veride hiç geçmiyor.

## Büyük harf kuralı (usta: "başlangıc büyük harf gerisi küçük")

Tümcenin ilk sözündeki büyük harf yalnız tümce başıdır: söz ilk harfi küçültülerek okunur. Sonraki sözler
yazıldığı gibi okunur. İlk söz küçük harfle hiç ayrılamıyorsa yazıldığı gibi okunur (`Türkiye’nin`, `Atatürk’ün`);
bu son kural benim eklememdir. Bedeli: küçük harfli karşılığı olan özel ad tümce başında küçük okunur
(`Güneş` → `güneş`, `Allah’ın` → `allah`).

Kuraldan sonra adım 2 (yukarıdaki tablo kuraldan önceki koşudur):

| | Tam | Kök dizisi | Bilmiyorum |
| --- | --- | --- | --- |
| Kuraldan önce | 30 | 1031 | 720 |
| Kuraldan sonra | 58 | 1404 | 319 |

Adım 3 ve 4 değişmedi (1670 tam; kararlı kök düzeyinde büyük harf zaten sorun değildi).

## Arşive aktarma (usta: "eğitim adımlarını arşive aktar. gerekirse tekrar ögret.")

`python3 egitim/arsivle.py` (~80 saniye). Adım 3'ün kararlı kök dizileri MLM arşivine yazılır:
`egitim/arsiv/arsiv.json`.

| Arşive yazılan | Sayı | Nereden |
| --- | --- | --- |
| dil: söz → kararlı kök | 2.403 | tümcelerde geçen ve tek kararlı köke inen her söz |
| bağıntı: kararlı kök dizisi → anlam | 1.239 | tam çıkan her tümcenin dizisi; anlam dizinin kendisidir (`kon+sın+yap`) |
| yöntem | 1.239 | dizideki her kararlı kök sırasıyla bir araç adımı (kök = adım); her adım bir öncekinin sonucunu alır |

Yeniden öğretilen: örnek gün sorusu aynı kuralla (söz → kararlı kök: `bug + gün + ne`) yeniden yazıldı; yöntemi
eskisi gibi datayı yere aktarıyor.

Sınama (aynı betik): 1.781 tümcenin her biri komut olarak modele verildi.

| Modelin durduğu yer | Tümce |
| --- | --- |
| Yöntemi tanıdı, araçları yok (`gereklilik-karsilanmadi`) | 1.670 |
| Tanımsız söz (adım 3'te tam çıkmayan tümceler) | 111 |
| Gün sorusu, data ile | geçti: "Bugün Çarşamba günüdür" |

1.670 tümcenin hepsinde modelin "eksik araç" diye saydığı dizi, tümcenin kararlı kök dizisiyle aynı.

**Bu arşiv ne yapar, ne yapmaz.** Model artık öğrenme çıktısını *tanır* ve yöntemini (adım sırasını) söyler; ama
*uygulayamaz*: `kon`, `sın`, `yap` adında araçlar (Skillpack) yok. Araç verilirse adımlar sırayla yürür (testte
gösterildi; test araçları yalnız sırayı gösterir, iş yapmaz). Hangi kararlı kökün hangi gerçek beceri olacağı
yazılmadı. Model yalnız eğitimde geçen söz biçimlerini tanır: `problemin` eğitimde yoksa "tanımsız söz" der.
Komut modele eğitimdeki söz sınırıyla verilir (noktalama atılır); MLM becerileri değişmedi.
Arşiv usta onaylı kayıt değildir.

## Becerilerin eklenmesi (usta: "önce o becerilerin hepsini ekle.")

`python3 egitim/araclar.py` (~40 saniye). Öneri listesindeki (`arsiv/ONERI.md`) bütün aday beceriler modele araç
olarak eklendi: **26 eylem, 38 beceri, 68 yöntem**. Kayıt: `arsiv/araclar.json` (her becerinin sürümü, arşiv özeti,
zorunlu alanları).

- Komut eylemin yalın sözüdür (`say`, `karşılaştır`, `kaydet`). Data, becerinin zorunlu alanlarının adıyla verilir.
- Bir eylemin birden çok becerisi varsa seçim ustanın ölçüsüyledir: zorunlu alanlarının hepsi datada olan beceri;
  birden çoğu karşılanıyorsa seçim yapılmaz.
- Beceri, Evrensel Beceri Çalıştırıcısı ile gerçekten çalıştırılır (ad + sürüm + arşiv özeti, şema denetimi,
  yalıtılmış işçi). İşçi ortamı yoksa model "araç yok" der.

Sınama: 68 (eylem, beceri) çiftinin her biri becerinin kendi test vektörüyle modelden geçirildi
(`arsiv/sinama-araclar.json`).

| Sonuç | Çift |
| --- | --- |
| Geçti; çıktı paketin beklenen sonucuna eşit | 56 |
| Seçim yok: aynı datayla birden çok beceri karşılanıyor | 12 |
| Hata | 0 |

Seçim çıkmayan 12 çift: `belirle` (altı beceriden dördü yalnız `text` ister), `çıkar` (iki beceri yalnız `text`),
`sun` ve `göster` (çubuk ve çizgi grafik aynı alanları ister). Bunlarda hangisinin seçileceğine dair ölçü yok.

Sınırlar: (1) Beceriler eylemin yalın sözüne bağlı; öğrenme çıktısı tümcelerinin adımlarına **bağlanmadı**, çünkü o
adımlar hâlâ kararlı kök (`kar`), eylem kökü (`karşılaştır`) değil. (2) Yalnız zorunlu alanlar verilir; isteğe bağlı
alanlar becerinin varsayılanıyla çalışır. (3) Çıktı becerinin sonucunun JSON yazımıdır; tümceye çevrilmez.

## Felsefe ve mantık: liseden üniversite 4'e (usta: "şimdi felsefeye ve mantık alanına git", "üni 1-4 arası")

Betikler: `egitim/web.py` (toplama), `egitim/adimweb.py` (adım 1-4), `egitim/arsivle.py` (arşive ekleme).
Kaynak listesi: `kaynak/web/kaynaklar.json` (225 kaynak; adres, kademe, ders, metin özeti, tümce sayısı).
**Sayfaların metni depoda yok**; yalnız türetilmiş kayıt var (söz → kararlı kök, kararlı kök dizileri, sayılar).

| Kaynak | Kademe | Kaynak sayısı |
| --- | --- | --- |
| tahtaapp.com konu anlatımları | 9, 10, 11 (felsefe; mantık konuları) | 14 |
| rehberpanda.com ders notları | TYT, AYT (felsefe; mantık) | 36 |
| Ankara Üniversitesi Açık Ders Malzemeleri, Felsefe Bölümü ve İlahiyat mantık dersi | üniversite 1-4 | 175 |

Alınmayanlar: `sinavtime.com` (robots dosyası Claude botlarını ve yapay zekâ eğitimini yasaklıyor); İngilizce yürütülen
PHI dersleri (yabancı dil); psikoloji ve sosyoloji notları (felsefe ve mantık değil). 12. sınıfta felsefe sayfası yok.
**Yüksek lisans ve doktora metni alınamadı**: denenen açık erişimli tez adresi PDF yerine sayfa döndürdü; usta
"yeterli" dediği için başka kaynak aranmadı. OGM Materyal ve MEB siteleri buradan erişilemiyor.

Sonuç (23 Aralık 2026), 16158 tümce:

| Kademe | Tümce | Yeni söz | Ayrılan | Bilmiyorum | Adım 2 tam | Adım 2 kök dizisi | Adım 3 tam = bütün |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | 233 | 652 | 624 | 28 | 7 | 88 | 119 |
| 10 | 1986 | 3675 | 3533 | 142 | 82 | 1004 | 1539 |
| 11 | 848 | 1208 | 1164 | 44 | 22 | 435 | 626 |
| tyt | 1011 | 463 | 400 | 63 | 58 | 373 | 733 |
| ayt | 407 | 376 | 245 | 131 | 13 | 145 | 258 |
| uni1 | 6018 | 10467 | 8559 | 1908 | 189 | 2381 | 3447 |
| uni2 | 3328 | 6922 | 5683 | 1239 | 59 | 1402 | 1803 |
| uni3 | 1369 | 2403 | 2125 | 278 | 28 | 643 | 868 |
| uni4 | 958 | 1708 | 1470 | 238 | 16 | 399 | 531 |
| Toplam | 16158 | 27874 | 23803 | 4071 | 474 | 6870 | 9924 |

"Yeni söz", önceki kademelerde (5-7 dahil) görülmemiş sözdür. Farklı bütün sayısı: 8373.
Bilinmeyen sözler (`sonuc/web-bilmiyorum.json`): filozof adları (Hobbes, Leibniz, Husserl), tireli birleşikler
(`Kuhn-paradigma`), yabancı terimler (`cogito`, `ataraxia`), mantık simgeleri (`S-P`, `P'dir`) ve PDF'ten bozuk
çıkan sözler. Üniversite metinlerinde bilinmeyen oranı yüksek (1. sınıfta 10.467 yeni sözün 1.908'i); bunun bir
bölümü PDF çıkarımının bozduğu sözlerdir, ayıklanmadı.

**Arşive yükleme** (usta: "arşive yükle"). Arşiv şimdi: 26.054 söz, 9.638 bağıntı, 1.307 yöntem.
Bu tümceler bilgi tümcesidir (ders notu), görev değil; bu yüzden **yöntem yazılmadı**, yalnız söz ve bağıntı eklendi.
Model böyle bir tümceyi tanır ve "yöntem yok" der. Örneklem sınaması (her 25. tümce, 647 tümce):
399 tanındı (yöntem yok), 248 tanımsız söz.
MEB öğrenme çıktılarının sınaması değişmedi (1.670 / 111).

## Bu adım neyi öğretmedi

- **Yöntem arşive yazılmadı.** Adım 2 yöntemi tümceden çıkarır ve sayar; MLM arşivine söz, bağıntı ya da
  yöntem yazmaz. Çıkan kök dizilerinin MLM'in yöntem kaydına (adım = `aktar` / `arac`) nasıl çevrileceği
  yazılmadı; uydurmadım.
- **Anlam yok.** Kök ve ek ayrılıyor; kökün ne demek olduğu veride yok.
- **Kademe 5-7 dışında adım yok**, çünkü kaynak yok.

## Ustanın kararı gerekenler

1. Eski MEB programları için bir depo ya da dosya gösterilirse aynı adım onlarla da koşar.
2. Anaokulu-4. sınıf, 8. sınıf, lise ve üniversite için kaynak.
3. **Tümce başı büyük harf.** Karar verildi: ilk söz küçük okunur (yukarıda).
4. **Eşit ekli ayrışımlar.** Kök aynı, ilişki farklı olduğunda (1031 tümce) hangisinin alınacağına dair ölçü yok.
5. **Kalıplaşmış biçim kökü gizliyor.** Sözlükte `olamaz`, `oldu`, `olsun`, `olur` ayrıca eksiz söz olarak da
   kayıtlı; "en az ekli" ölçüsü bunları `ol` + ek ayrışımına yeğliyor (`leibniz/kaynak/ol-dizisi.md`: 23 yazılışın
   9'unda kök `ol` çıkmıyor). Ölçü böyle mi kalsın, yoksa kökü en kısa olan ayrışım mı alınsın?
5a. **Kararlı kök hangi köklere uygulansın.** Alıntı sözlerde (`mükemmel` → `mük`) ve ilgisiz köklerin birleşmesinde
   (`kara` / `karar` / `kart` → `kar`) kural anlamsız sonuç veriyor. Türkçe kökenli köklerin listesi gerekiyor.
5b. **Kararlı kökten gerçek araca.** Arşivde her kararlı kök bir araç adı; hangi Skillpack'in o araç olacağı yazılmadı.
6. `kaynak/meb-arsiv/` (GPL-3.0, MEB soruları, yazısı bozuk) depoda kalsın mı. Standart pakete giremez.
7. `kaynak/tymm/` içindeki MEB metni: depo Apache-2.0 ama kendi bildirimi telifin MEB'de olduğunu söylüyor.
