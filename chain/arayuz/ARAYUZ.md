# Arayüz — yeni modele aktarıldı

Usta (23 Aralık 2026): "modele aktar". Başta konan sınır ("arayüze dokunma, arayüzü bu modele aktarma") bu
sözle kalktı. Eski arayüzün dalına (`claude/adoring-babbage-t5q5z7`) **dokunulmadı**; aktarım bu dalda,
`chain/arayuz/` altında yeni dosyalarla yapıldı. Paket, usta onayı, imza üretilmedi.

## Kullanım

`chain/` içinden:

```
python3 arayuz/kopru.py "Bugün günlerden ne?" gun=Çarşamba
python3 -m unittest arayuz.test_arayuz -v
```

```
Bugün günlerden ne?
kök ve ek: Bugün = bugün (ek belirsiz); günlerden = gün + ler + den (gün; pl, abl); ne = ne (ek belirsiz)
kararlı kök: bug + gün + ne
bütün: 1 (3 parça)
model: Bugün Çarşamba günüdür
bilge: görevi anladı; tanımladı; bildiği iş, uygular
```

```
Konuşmasında sınıflandırma yapabilme
…
model: bilmiyorum (araç yok: kon, sın, yap)
bilge: görevi anladı; tanımladı; bildiği iş, gereklilik karşılanmadı, uygulamaz
```

## Eski yerinde (usta: "arayüzü eski yere aktar")

Arayüz, eskiden durduğu yola ve sunucu adresine de kondu (bu dalda; eski arayüzün dalına itilmedi):

- `chain/skillchain/dil_kopru.py`: eski yol ve eski imza (`yuvalar(katalog, mesaj, python, hafiza)`, `goster(tur)`,
  `IletiCokBuyuk`). İçeriği bu klasördeki arayüzdür; `katalog`, `python`, `hafiza` artık kullanılmaz.
- `chain/skillchain/sunucu.py`: eski arayüzün `POST /v1/dil` yolu geri kondu (eski dalındaki değişikliğin aynısı;
  `kosu:baslat` kapsamı ister, gövde `{"mesaj": "…"}`). `--dil-katmani` verilirse yol açılır; değeri artık yalnız
  aç/kapa işaretidir.

```
python -m skillchain.sunucu calistir --kimlikler K --isler sunucu/isler.json --veri V --worker-python PY --dil-katmani yeni-model
curl -X POST http://127.0.0.1:8765/v1/dil -H "Authorization: Bearer <anahtar>" -H "Content-Type: application/json" -d '{"mesaj":"Konuşmasında sınıflandırma yapabilme"}'
```

Denendi (23 Aralık 2026): sunucu açıldı, yalıtım ölçümü geçti (19 denetim), üç ileti doğru cevaplandı, anahtarsız
istek 401 aldı. Sunucu yolu data almaz; bu yüzden gün sorusu sunucudan "data yok: gun" döner (eski arayüz günü
kendi data dosyasından ve saatten alıyordu; o bölüm aktarılmadı).

## Eski arayüzden korunan

Sözleşme: `yuvalar(mesaj, …)` → tur, `goster(tur)` → `{"baslik", "metin", "satirlar", "tumce", "yuvalar"}`.
Başlık ("Eşleştir"), ileti sınırı (4096 bayt) ve satır sınırı (500) eski `dil-aktarma.json` değerleridir.

Gösterim kuralları (eski `goster` açıklamasından):

- İlk satır iletidir.
- Her yuva bir satırdır: `<yuva adı>: <değer>`.
- Boş kalan yere "bilmiyorum" yazılır.
- Hiçbir yuva bir şey vermediyse iletiden sonra yalnız "bilmiyorum" yazılır ve cevap biter.
- Uzun satır sınırda bölünür, kısaltılmaz. Sınırı aşan ileti kesilmez; tur başlamaz.
- Sabit tümce yoktur; arayüz karar vermez, işi yapmaz, becerilerin sonucunu yazar.

## Değişen: dört yuva

| Eski yuva | Yeni yuva | Beceri |
| --- | --- | --- |
| oyun (Wittgenstein) | kök ve ek | `leibniz-ayir` + seçim ölçüsü (en az ekli; eşitlikte seçim yok) |
| anlam (Weisgerber) | kararlı kök | `kokses-ayir` |
| nesne (Heidegger) | bütün | `rar-butunle` (her parça 1, bağ artı, bütün 1) |
| öznel (Ponty) | model | MLM zinciri: komut → yöntem → çıktı (arşiv ve data ile) |

Eşleme sıradır, anlam eşlemesi değildir: eski yuvanın yaptığı iş yenisinde yoktur. Dört yuva sayısı korundu
(işleyiş metni: "Katmanda 4 beceri").

## Bilge (usta: "bilge personasını getir sadece")

Yuva satırlarından sonra bir Bilge satırı gelir. Dayanak ustanın metni (`dil_adim/bilge.SKILL.md`, olduğu gibi):

> Bilge eşittir görevi anlamak tanımlamak ve dogru ise uygulamaktır.
> Dogruluk eşit değildir.yanlıs komutu uygulamak.
> Dogruluk bildiğin işi yapmak ve ögrenmektir.

| Metindeki söz | Yeni modelde (okuma benimdir) |
| --- | --- |
| anlamak | komut parçalandı ve bir anlama bağlandı |
| tanımlamak | o anlam için arşivde yöntem var |
| doğru ise uygulamak; bildiğin işi yapmak | gereklilik tam karşılandıysa model çıktıyı verir: "bildiği iş, uygular"; karşılanmadıysa "bildiği iş, gereklilik karşılanmadı, uygulamaz" |
| yanlış komutu uygulamak (doğruluk değildir) | anlam ya da yöntem yoksa: "bilmediği iş, uygulamaz" |
| öğrenmek | **yok.** Bilge arşive yazmaz; arşiv `egitim/arsivle.py` ile kurulur. |

Bilge işi kendisi yapmaz; satır modelin durumunun yazısıdır.

## Loki ve Erdem (usta: "joker ve erdemi getir" → "loki diyecektim")

Bilge'den sonra iki satır daha gelir.

**Loki.** Dayanak ustanın metni (`dil_adim/loki.SKILL.md`, olduğu gibi):

> Her zaman en zor ve en basit çözümü önerir
> Basitligi sever.ayrıntılı kavramları sevmez.
> …modeli kullanan kullanıcıyı eksik bıraktıgı güvenilir secenegi aktarmaktır.eylem yapmaz.secenek sunar.
> Ögrenene kadar bekler. / Ögrendiginde görevini yapar

| Metindeki söz | Yeni modelde (okuma benimdir) |
| --- | --- |
| seçenek | komutun anlamı için arşivdeki yöntemler (gerekliliği karşılansın ya da karşılanmasın) |
| en basit / en zor | en az adımlı / en çok adımlı yöntem; adım sayısı eşitse hepsi yazılır |
| kullanıcının eksik bıraktığı | her seçenek için verilmemiş data ve bulunmayan araç |
| eylem yapmaz, seçenek sunar | Loki seçmez, uygulamaz, arşive yazmaz |
| öğrenene kadar bekler | anlam ya da yöntem yoksa: "bekliyor" |

Metindeki "hilebaz bir yalancıdır", "kullanıcısı ile oyun oynar", "insanı roller ile algılar" sözleri için bir şey
kurulmadı: Loki satırı yalan söylemez ve oyun oynamaz; yalnız seçenekleri ve eksikleri yazar.

**Erdem.** Dayanak ustanın metni (`dil_adim/erdem.SKILL.md`, olduğu gibi) ve ustanın ölçüsü:

> İş yapar ve ayırt eder.en temel refleks
> Ve en turarlı seçeneği uygular

| Metindeki söz | Yeni modelde (okuma benimdir) |
| --- | --- |
| ayırt eder | modelin seçimi: gerekliliği tam karşılanan yöntem; birden çoksa en az adımlısı |
| uygular | seçilen yöntemin adımları yürüdü ve çıktı sınamayı geçti: "en mantıklı seçenek: …; uyguladı" |
| (ölçü) hiçbiri karşılamıyorsa | "gereklilik karşılanmadı, iş yok" |
| (ölçü eşitlikte susar) | "eşit adımlı seçenekler, seçim yok: … \| …" |

Erdem ayrıca bir şey seçmez ya da çalıştırmaz; satır modelin yaptığının yazısıdır.

```
say                       (data: text = "bir iki üç")
model: {"blank_lines":0,…,"words":3}
bilge: görevi anladı; tanımladı; bildiği iş, uygular
loki: en basit: text-stats; en zor: text-stats; eksik: yok
erdem: en mantıklı seçenek: text-stats; uyguladı
```

Model yuvası eğitim adımlarından kurulan arşivi kullanır (`egitim/arsiv/arsiv.json`): öğrenme çıktısı tümcelerini
tanır, adımlarının araçları olmadığı için "araç yok: …" der.

## Aktarılmayan

| Eski arayüzde | Durum |
| --- | --- |
| Sembolik dil (C) çevirisi, `kod_dil.py`, `kod-bag.json` | Aktarılmadı. Yeni modelde C ayrıştırıcı yok. |
| Persona sözü; okutma | Aktarılmadı. |
| Yürütücü, paket kataloğu, işçi kafesi (S1-S9) | Kullanılmıyor. Yeni becerilerin standart paketi yok; arayüz onları doğrudan çağırıyor. |
| Sunucudaki `POST /v1/dil` yolu | **Bağlandı** (yukarıda). |
| Hafıza klasörü, öğrenme kaydı, adaptif kural yazıcı | Aktarılmadı. |
| 29 cevap kuralı | Yazılı kurallar alınmadı; yukarıdaki altı gösterim kuralı uygulanıyor. |
| İngilizce dil kümesi | Aktarılmadı (usta: "sadece türkçe"). |

## Bilinmesi gerekenler

- **Model yuvası yalnız eğitimde geçen söz biçimlerini tanır.** Arşivde 1.239 yöntem var ama adımlarının araçları
  yok; gün sorusu dışında hiçbir komut uygulanmıyor.
- **Data.** Model yuvası datayı çağırandan alır (`gun=Çarşamba`). Arayüz saati, ağı okumaz.
- **Söz sınırı farkı.** İlk üç yuva sözü noktalamasız görür (`ne`); model yuvası iletiyi olduğu gibi görür (`ne?`),
  çünkü MLM'de söz yazıldığı gibi aranır.
- **Tümce başı büyük harf.** İlk söz küçük harfle okunur (usta kararı; EGITIM.md).
- **Hız.** İlk ileti ~1 sn (veri yüklemesi), sonrakiler söz başına 0,05-0,5 sn.

## Kurulan satırı ve Ulak (23 Aralık 2026)

Usta: "Modele bağla"; "yeni persona yaz=>bu persona hepsinden öncelikli=>ulak=>görevi komuta uygun cevap
vermek.metin veya çıktı".

- **kurulan**: iletinin sözleri ayrıldıktan sonra parçalarından yeniden kurulur (`tr-soz-kur` paketi, gerçek
  çalıştırıcı) ve RAR ile tümceye bütünlenir (`rar/zincir.py`). Seçim yapılmaz: ek belirsizse eşit adayların hepsi
  kurulur, yalnız hepsi aynı sözü verirse söz belli sayılır. Kökü belirsiz söz, bilinmeyen söz ya da iki yazılış
  veren söz tümceyi durdurur (`secim-yok`, `cok-bicim`, `kok-yok`, `ek-dizisi-yok`).
- **ulak**: persona satırlarının ilki; arayüzün cevabı (`tumce`) Ulak'ın taşıdığı cevaptır. Metni
  `arayuz/persona/ulak.md`. Modelin sonucu düz yazıysa `metin`, bir becerinin yapılı sonucuysa `çıktı`; sonuç yoksa
  `bilmiyorum` ve modelin nedeni. `goster` sonucuna `ulak` ve `cevap_turu` alanları eklendi.

```
Bugün günlerden ne?
…
kurulan: Bugün günlerden ne?
model: Bugün Çarşamba günüdür
ulak: metin: Bugün Çarşamba günüdür
bilge: görevi anladı; tanımladı; bildiği iş, uygular
```

Bağlanmayan: model, cevabını bu zincirle kendisi kurmuyor. Modelin cevabı hâlâ arşivdeki sabit metin ya da bir
becerinin sonucudur; "kurulan" yalnız iletiyi geri kurar. Modelin yeni tümce kurması için hangi parçaların
seçileceğini söyleyen bir kural gerekir; 9 sayfada yok.

Ölçüm (23 Aralık 2026; MEB tümcelerinden her dokuzuncusu, 198 tümce, arayüzün `kurulan` yuvasıyla): 63 tümce
kuruldu, 61'i iletiyle harfi harfine aynı. 109 tümce `cok-bicim` ile durdu (bir söz için birden çok yazılış çıktı,
seçilmedi), 26 tümce `secim-yok` ile durdu (kökü belirsiz ya da bilinmeyen söz). Aynı çıkmayan iki tümce:
"Ay’ın" → "ayın" (özel ad yerine cins ad kuruldu) ve "Hristiyanlık" → "Hristiyan'lık" (özel ada gelen yapım eki
kesme imiyle ayrıldı; yazım kuralı çekim eki ile yapım ekini ayırmıyor).

**Ulak cevabı kendi kurar** (usta: "ulak metni yazar"; "ulak cevabı kendi kursun."): modelin düz yazı sonucu
parçalarından yeniden kurulur ve arayüzün cevabı (`tumce`) bu kurulan tümcedir. Kurulamayan cevapta `tumce` boştur
ve Ulak "bilmiyorum" ile nedenini yazar; `model` satırı modelin kendi yazısını göstermeyi sürdürür. Kurma kuralı
genişledi: kökü belirsiz sözde de bütün adaylar kurulur, hepsi aynı sözü verirse söz bellidir ("açıklar").

**Ulak datadan tümce üretir** (usta: "tümce üretir"; "data ile veri ver."; "sadece verdigim dosyaya göre ulagı
düzelt"). Model sonuç vermediyse ve komutla birlikte `kaynak` datası verildiyse Ulak, konuyu taşıyan tümceleri
parçalarından kurup datadaki sırayla yazar. Kuralların her biri ustanın dosyasındaki bir tümceye dayanır; tablo
`arayuz/persona/ulak.md` içindedir. Dosyada olmayan sınır (söz sayısı, arşivden okuma) eklenmedi.

```
python3 arayuz/kopru.py "Kant'ı anlat" "kaynak=Kant bir filozoftur. Ali kitabı okudu. Kantçı etik ödevi savunur."
…
ulak: metin: Kant bir filozoftur. Kantçı etik ödevi savunur. (data: 2 tümce konuyu taşıyor, 2 kuruldu)
```

Söz kurma burada `tr-soz-kur` paketinin kodu süreç içinde çağrılarak yapılır (`egitim/kaynakca.py`); çalıştırıcıyı
her söz için başlatmak uzun kaynakta dakikalar sürer. "kurulan" yuvası çalıştırıcıyı kullanmayı sürdürür.

**Hafıza, net ve sıra** (usta: "kural ekleme hafıza da arşivi baglasana"; "şimdi s4 nete bagla."; "neti bitir sayfa
7 yi düzelt"; "Bunu da düzelt").

- Hafıza = o an verilen `kaynak` datası + arşivdeki eğitim tümceleri (`egitim/arsiv/kaynakca.json`: MEB, 1.781
  tümce, 701'i kurulabiliyor). Yerelde `egitim/arsiv/yerel/kaynakca-web.json` varsa (felsefe ve mantık sayfaları;
  depoya konmaz) o da hafızaya girer. Yeniden kurma: `python3 egitim/kaynakca.py meb` / `web <tumceler.jsonl>`.
- Net: `python3 arayuz/kopru.py "Kant'ı anlat" --net` ya da `yuvalar(mesaj, net=True)`. Kapalıyken hiçbir istek
  yapılmaz; sunucu yolu (`POST /v1/dil`) neti açmaz. Data verildiyse net sorulmaz. Kaynak Türkçe Vikipedi'nin ham
  sayfasıdır; çekilen metin saklanmaz. Site istek sınırı (429) verirse söylediği süre kadar beklenip iki kez
  yeniden denenir.
- Sıra (S7): konu sözleri tümcede komuttaki sırayla geçmelidir.
- Adımlar (S2): `ulak adımları` satırı beş adımı neden ⇒ sonuç dizisi olarak yazar.

Denendi (23 Aralık 2026, net açık): "Kant'ı anlat" → Vikipedi sayfası çekildi, 66 tümce konuyu taşıyor, 21'i
kuruldu; "Mantığı anlat" → 87 tümce, 31'i kuruldu. Olmayan başlıkta "bilmiyorum".

**"anlat" modelin öğretilmiş yöntemi** (usta: ANTİ-JEPA sayfaları, "buda eğitim mimarisi"). Ulak'ın tümce üretimi
arayüzdeki yan yoldan çıkarıldı; arşive `eylem:anlat:hafiza` yöntemi olarak öğretildi (`egitim/araclar.py`
`YEREL_EYLEMLER`; araçlar `arayuz/kopru.py` `hafiza_bagla`, `tumce_butunle`). Model komutun bütününü bir anlama
bağlayamazsa komut işe ve konuya ayrılır; iş komut, konu ve kaynak data olur. Çıktı `mlm-sina`dan geçer.
Arşivi yeniden kurma: `python3 egitim/araclar.py` (eylem yöntemlerini yeniden ekler).

**Dört vektör-beceri** (usta: "eski arayüzde 4 beceri var=>4 vektorle eş güdümlü çalısan=>filozof isimleri ila
tanımladıgım=>al onları"). Eski arayüzün dört becerisi eski dalından değiştirilmeden alındı (`chain/dil/katalog/`;
özetleri `arayuz/dort.py` içinde sabit ve sınanır): Wittgenstein (yapı, dil oyunu) `skillpack-dil-oyun` 0.4.3,
Weisgerber (anlam, yön) `skillpack-dil-anlam` 0.4.1, Heidegger (istenen nesne) `skillpack-dil-nesne` 0.4.2, Ponty
(öznel durum, öneri) `skillpack-dil-oznel` 0.4.2. Her ileti dördüne aynı anda verilir; satırları Ulak'tan sonra,
Bilge'den önce yazılır. Kuralları ustanın kendi sözleridir (paketlerin SKILL.md dosyaları).

Bağlanmayan: eski arayüzde bu dört beceriyi eşleştirici ve yürütücü (S1–S9, küme hafızası) çağırıyordu ve
sonuçlarından paragraf kuruluyordu. Burada dördü doğrudan çağrılır ve sonuçları gösterilir; modelin iş ve konu
ayrımı henüz bu dört vektörden beslenmiyor. Becerilerin kendi sözlükleri küçük: "Kant'ı", "tasarımını" bilinmeyen.

**Dört vektör dil kümesine ve modele bağlandı** (usta: "Dört vektöre bağla=>dil kümesinede bsğla=>eskiyi boşver.
devam"). `arayuz/dort.py` `dil_kumesi_vektorleri`: kurallar ve tablolar paketlerden değiştirilmeden okunur (tümce
türü sırası ve soru sözcükleri, tümce türü x kavram türü → işlev tablosu, belirtme ekli ad = istenen nesne, olumsuz
emir = karşıt, sözcük → alanlar ve yön, durak sözcükler). Sözcük bilgisi artık paketlerin 72 kavramlık eski kümesinden
değil, bu dalın dil kümesinden gelir (kök sözlüğü ve ek çözümlemesi). Ponty paketi kendi ifade tablosuyla olduğu
gibi çağrılır. Seçim yapılmaz: adayları farklı kavram türü veren söz "türü belirsiz" yazılır.

Modelin iş ve konu ayrımı bu vektörlerden çıkar (`dort.is_ve_konu`): iş = Wittgenstein'ın "…-is" işlevi verdiği
sözler, konu = "…-konu" ve "…-nitelik" verdiği sözler. Bilinmeyen ya da türü belirsiz söz varsa ayrım yapılmaz.
Örnek: "Kendi tasarımını anlat" → "Kendi" türü belirsiz → Ulak "bilmiyorum" (önceden konu dışı bir tümce yazıyordu).
Durak sözcükler (ve, ile, bir, için, hakkında …) konuya girmez.

**Dört vektörden kurallar kaldırıldı** (usta: "Şimdi=>4 beceride ki bütün kural /varsayımları kaldır."). Dört
becerideki algoritmalar ve tablolar Claude yazımıydı ve "onay bekliyor" işaretliydi; hepsi kaldırıldı (liste
`arayuz/dort.py` başında). Her vektörde yalnız ustanın kendi tümcesi durur ve vektör "bilmiyorum (kural-yok)" der.
Paket arşivleri bu daldan çıkarıldı (eski dalda ve bu dalın geçmişinde durur). Yukarıdaki iki bölüm ("Dört
vektör-beceri", "Dört vektör dil kümesine ve modele bağlandı") artık geçerli değildir.

Sonuç: modelin iş ve konu ayrımı dört vektörden gelmez; `kopru.is_ve_konu` ile dilbilgisinden yapılır (eylem = iş,
öteki sözler = konu; S2 "Soru ⇒ Gramer", Claude'un okuması). Türü belirsiz sözü durduran denetim de vektörlerle
birlikte gitti: "Kendi tasarımını anlat" yine konu dışı bir tümce yazar.

**Dört vektörün kuralı ustanın tümcesidir** (usta: "Cümlemi oldugu gibi kural yap.faxlası deil."). Her vektör yalnız
ustanın 19 Aralık tümcesinde açıkça yazanı uygular; bilgi yalnız bu dalın dil kümesindendir (kök, tür, ekler), tablo
ya da adlandırma yoktur, adaylar arasında seçim yapılmaz (`arayuz/dort.py`):

- Wittgenstein "kavram tümceye göre ayrı işleve yönelir": her kavramın bu tümcedeki işlevi = türü ve ekleri.
- Weisgerber "baglama (gramere) göre değişir", "evrensel bir orm yoktur": kavramın anlamı = tümcedeki bağlamı
  (öteki kavramlar, sırayla); sabit anlam tablosu yok.
- Heidegger "sual hangi nesneyi istiyorsa o verilier": dil kümesinin nesne (belirtme) hâli verdiği söz;
  "karsıt olarak aktarılan komut geri yansıtılır": olumsuz kurulan emir geri verilir.
- Ponty: hangi kavramın öznel, olumlu ya da olumsuz olduğu dil kümesinde yazmadığı için "bilmiyorum".

Tümcelerde yazıp uygulanamayan (nasıl yapılacağı tümcede yok): "terim basit örnekler ile aktarılır", "aktarılan işi
oyunlastırır", "diger dillere göre degişkenlik", "saglık önerisi sunulur", "karsıt öneri sunulur". Modelin iş ve
konu ayrımı dört vektörden beslenmez.

**Dört vektörün kurallarını usta yazdı** (23 Aralık 2026: "Tamam kuralı ben yazacam bekle"). Kurallar
`arayuz/dort.py` `YUVALAR` içinde harfi harfine durur ve bir sınama bunu denetler; 19 Aralık tümceleri ve onlardan
çıkarılanlar kaldırıldı. Bir önceki bölüm artık geçerli değildir.

| Vektör | Ustanın kuralı (aynen) |
| --- | --- |
| Wittgenstein | "Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir" / "Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır ." / "Kavram sadece istenen seyi yansıtır" |
| Weisgerber | "Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir." / "Nesnel bir durum bildirme en tutarlı olandır." / "Mantık işlevseldir" |
| Heidegger | "Tümcenşn hitap ettigi nesneyi bilirler." / "Özne-nesne ilişkisini belirtir" |
| Ponty | "Olumsuz öznel kavrama hitaben öneri sunar." / "Olumlu kavrama karşıt öneri sunar." |

Uygulanan (Claude'un okuması): Wittgenstein tümcenin kavramlarını (kökler) verir; Weisgerber gramer bağlamını (her
sözün türü ve ekleri); Heidegger nesneyi (dil kümesinin nesne hâli verdiği söz) ve özneyi (eylemin kişi eki); Ponty
"bilmiyorum" der (öznel kavram ve öneri bilgisi dil kümesinde yok). Öteki tümceler kuralda durur, uygulanmaz.

**Dört vektör cevaba bağlandı; vektör yönerge, seçim Ulak'ın** (usta: "dört vektörü cevaba bağla"; "Ekleme
yapma=>hafıza zaten küme"; "vektorlerin yönerge olduguny seçimin eşlestirici arayüze<ulaga> ait oldıgunu unutma.").

- Vektörler (`arayuz/dort.py`) yalnız okur ve bildirir; seçim işlevi taşımaz. Seçim `arayuz/kopru.py` içinde
  Ulak'ındır: `ulak_is_ve_konu` (Q) ve `ulak_secer` (K).
- Q: iş, Heidegger yönergesinin özne (kişi eki) verdiği eylemdir; konu, Wittgenstein yönergesinin öteki kavramları.
- K: hafıza kaydına bir şey eklenmez. Kurulan her tümce o anda dil kümesiyle okunur, dört vektör o tümceye
  uygulanır ve Ulak şu iki yönergeyle seçer: Heidegger (konu o tümcede nesne ya da özne olabilecek yalın ad mı) ve
  Weisgerber (tümce durum bildiriyor mu: soru, emir, istek değil). Wittgenstein ve Ponty yönergeleriyle tümce
  seçilemez (doğruluk ve öznel kavram bilgisi yok).
- Dönüt, Ulak'ın kaç tümceyi hangi yönergeyle almadığını yazar.

Denendi: "Kant'ı anlat" (yerel hafıza) 19 kurulan tümceden 6'sı seçildi; Heidegger yönergesiyle 13 tümce alınmadı
("Kant'a göre …", "Kant'ın …"). Süre 16 saniye (her tümce o anda okunduğu için); "Mantığı anlat" 54 saniye.

**Birincil kaynak ve data arşivi** (usta, 24 Aralık 2026: "Anti-JEPA eğitimi birincil kaynaktan yapılmalı. Ve
gündelik durumlar için açık kitaplar gerekli."; "Masal/efsane/hiakayw/mit/tiyatro/felsefe de/şiir/musiki ....";
"Benim repomda=>geniş data arşivi yap.=>oradan datayı alabilsin kayıtlarda"; "arşive iktisat/ekonomi kat.").

- Hafıza = MEB tümceleri + depodaki data arşivi (`egitim/arsiv/data/`, tür başına bir kayıt dosyası; kaynak ve
  lisans `egitim/arsiv/data/KAYNAK.md`). Üçüncül web sayfaları hafızadan çıkarıldı.
- Kaynak Türkçe Vikikaynak'tır (`egitim/birincil.py`). İlk tur: tür başına en çok 150 yapıt, 653 yapıt indirildi:
  felsefe 150 (3.223 tümce), masal 30 (1.327), efsane 8 (150), hikâye 150 (21.780), mit ve destan 11 (560),
  tiyatro 4 (113), musiki 150 (2.663), şiir 150. Listede bulunup henüz indirilmeyen: musiki 2.547, şiir 791,
  felsefe 55, hikâye 35 yapıt (`egitim/kaynak/birincil/kaynaklar.json`).
- Ustanın kendi tümceleri (`egitim/usta_data.py`, `00-usta-<bölüm>.json`): harfi harfine ve yalnız yazımı
  düzeltilmiş halde durur. Konu bir bölümün ana cümlesine bağlanıyorsa ana cümle bütün olarak, sırasıyla ve en başta
  verilir; Ulak'ın seçiminden geçirilmez. İktisat bölümünün kuralı ("çelişki durumu bakıs açısı ve zamansal
  koşullar ili değişmektedir.") kayıtta durur; çelişkiyi bulan ya da bakış açısına göre ayıran bir adım kurulmadı.
- Satır sonu tek başına tümce bitirmez (`kaynakca.tumcelere_bol`).

Bilinen durum: Vikikaynak'ın felsefe kategorisi büyük ölçüde tek bir kitaptır ("Sağduyu Tanrısızlığın İlmihali",
192 bölüm); Platon, Kant ya da nous üzerine metin yok. "Kant'ı anlat" bu yüzden "bilmiyorum (konu-hafizada-yok)"
döner. Hafıza büyüdüğü için yaygın bir kökü soran komut (ruh, akıl) bir dakikaya yakın sürer.

**Ulak soruyu cevaplar** (usta, 24 Aralık 2026: "Sor=>ulak cevaplayacak"). Tümcede eylem yoksa ama soru sözü varsa
("nedir", "kimdir", "ne": dil kümesinin soru türü verdiği söz) Ulak işi "anlat" olarak seçer; soru sözü konuya
girmez (`kopru.ulak_is_ve_konu`). Cevap yine hafızadan, Ulak'ın seçimiyle gelir. Ustanın Drive'daki felsefe ve
sosyoloji metni arşive öğretildi (`egitim/usta_data.py metin`, `01-usta-felsefe-sosyoloji.json`, 3.491 tümce).
