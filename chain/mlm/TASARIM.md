# Mantıksal model (MLM) — tasarım

Dayanak yalnız ustanın iki metnidir (`claude/adoring-babbage-t5q5z7` dalı, `chain/skillchain/dil_adim/`):
`isleyis.SKILL.md` (aşağıda **İ**, sayfa numarasıyla) ve `eğitim.SKILL.md` (aşağıda **E**).
`[?]` işaretli hiçbir söze dayanılmadı. Arayüz (`dil_kopru.py`, `leibniz.py`, `kod_dil.py`, `yurutucu.py`) ve
`dil_adim/` metinleri okunmadı sayılır: bu model onlardan kod, tablo ya da kural almaz ve onlara dokunmaz.

Durum: tasarım ve çalışan başvuru kodu. Standart v3.0.0 paketi (künye, şema, vektör, ZIP) **üretilmedi**;
usta onayı, imza, anahtar yok. Örnek arşiv (`ornek/arsiv.json`) usta onaylı kayıt değildir.

## 1. Bir bakışta

```
Komut ──► x mlm-parcala ──► y mlm-iliskilendir ──┐
                                                  ├─► c mlm-esle ─► adımlar ─► mlm-topla ─► mlm-sina ─► Çıktı
Data, araçlar ──► z mlm-gereklilik ──────────────┘                (aktar / araç)
                                                         her "bilmiyorum"da zincir durur        mlm-puanla
```

- Model = sabit **arşiv** (dil kümesi, bağıntılar, yöntemler) + yedi **beceri** + onları sırayla çağıran **zincir**.
- Ağırlık, parametre, vektör, sıklık, olasılık, rastgelelik yok. Aynı komut + aynı data + aynı arşiv = aynı çıktı.
- Bilmediğinde çıktı `bilmiyorum` ve nedenidir; en yakın olana düşmez.

| Dosya | İş (tek) |
| --- | --- |
| `beceriler/mlm-parcala` | x: komutu sıralı parçalara böler, her parçayı dildeki tanımına bağlar |
| `beceriler/mlm-iliskilendir` | y: sembol dizisini sabit bağıntıyla anlama bağlar |
| `beceriler/mlm-gereklilik` | z: her yöntemin gerekliliği eldeki data ve araçla tam karşılanıyor mu |
| `beceriler/mlm-esle` | c: anlama en mantıklı yöntemi eşler (ustanın ölçüsü) |
| `beceriler/mlm-topla` | ana işlem: doldurulan yerleri kalıpta birleştirir |
| `beceriler/mlm-sina` | yapılandırıcı: çıktıyı sınar |
| `beceriler/mlm-puanla` | yapılan işi sayar: iş, hata, bilmiyorum |
| `zincir.py` | becerileri sırayla çağırır, adımları yürütür; karar vermez |
| `egitim.py` | öğretilmiş arşivi sentetik olgularla sınar |

## 2. Her parçanın dayandığı tümce

### Modelin türü

| Tasarım kararı | Ustanın tümcesi |
| --- | --- |
| Vektör, parametre, ağırlık yok | İ1 "(Vektör mimarisi değil)"; İ3 "~~Parametre ⇒ X~~"; İ3 "Linguistik vektör ⇒ Deterministik olarak işlevsizdir." |
| Sıklık ve istatistik yok | İ1 "Sıklık yasak X." |
| Harita (arşiv) sabit, hesap serbest | İ7 "O hâlde haritanı sabitleyip hesabı (vektör) serbest bırakırsın." |
| Yerel çalışır, sağlayıcı yok | İ5 "Sağlayıcı gerekli midir? → Değildir (çünkü local)." |
| Aktör yok; model seçer | E1 "Aktör ⇒ yoktur. Model en mantıklı seçeneği seçer." |
| Az parça, düz akış | İ9 "Karmaşıklık kusurdur. Basitlik işin doğru ve düzgün aktarımıdır."; İ8 "Abartma, gerektiği kadar hesapla." |
| Akışın biçimi | E2 "Komut → Mimari işlem → Çıktı"; İ9 "Girdi ⇒ Komuttur. → Anlam ⇒ Çıktıdır." |

### Arşiv

| Tasarım kararı | Ustanın tümcesi |
| --- | --- |
| `dil`: söz → sembol tablosu | İ1 "Sembolik yapılar = Dilde tanımlar."; İ5 "Dil (Language) = Kod sembolüdür. Dil kümesi = Kod arşividir."; İ7 "Dil = Parça = Sembol" |
| `bagintilar`: sıralı sembol dizisi → anlam, sabit | İ1 "Temel parçada → sabit bağıntı → Kurallandırma → yani mantıksal episteme çıkarımı"; İ1 "Ters görme ⇒ Bağıntı mimarisi → ilişkilendirme (örüntüleştirme)" |
| `yontemler`: çözüm değil, adım dizisi tutulur | E1 "Her olgunun olası çözümleri sunulmak yerine yöntem verilir."; E1 "Sınama öncesi yöntem ↳ Araçlar, kullanımı ve çalışma mimarisi öğretilir." |
| Arşiv datadır, model onu değiştirmez | E1 "Data ⇒ ARŞİVDİR" |

### Dört iş: x, y, z, c

| Tasarım kararı | Ustanın tümcesi |
| --- | --- |
| Dört ayrı iş, her biri yalnız kendi tanımıyla | İ9 "4 farklı iş (görev) ⇒ 4 farklı tanımlama (sadece o iş içindir)"; İ6 "İş ⇒ kural tanımı, katmansal olarak (4 adet) kur."; İ6 "Her parça kendi işini yapar." |
| Dört işin adları | E2 "x = Girdi / y = İlişki / z ⇒ Gereklilik bağı / c = Eşleme (işlem)" |
| **x** `mlm-parcala`: komut → sıralı parçalar | İ1 "TERS-CBOW  X (girdi) ⇒ { Parça 1, 2, ... x }"; İ6 "Sıralı ve yeri belli olan (kelime) linguistik kümede." |
| **y** `mlm-iliskilendir`: dizi → anlam; sıra anlamı değiştirir | İ7 "Sembol1 + Sembol2 = Anlam1 / Sembol2 + Sembol1 = Anlam2"; İ7 "Her parça alınan komuttan anlamını çözer" |
| **z** `mlm-gereklilik`: başlangıçta eldeki data ve araç yöntemin gereğini karşılıyor mu | E2 "Uyum → Başlangıç durumunda oluşacak koşulları belirleyip…"; İ4 "Bilmiyorum = Konu hakkında olmayan datada iş yapılmaz."; İ8 "İşi tek başına hiç kimse yapamaz. Uygun alet olmadığı sürece süreç uzar ve enerji israfıdır." |
| **c** `mlm-esle`: komutun anlamından yöntemi belirler | E2 "…uygun eşleme-işlemi kullanıcı komutlarından tanımlayarak belirlemektir."; E2 "Anti-JEPA eğitimi → Kod parçaları ile çeşitli kombinasyonlar arasında en uygun eşleştirmeyi yaptırmak için yapılır." |
| Seçim ölçüsü: z tam karşılanan; birden çoksa en az adımlı; yoksa `bilmiyorum` | E1 "En mantıklı seçenek = gerekliliği (z) tam karşılanan yöntem. Birden çoksa en az adımlısı. Hiçbiri karşılamıyorsa "bilmiyorum"." |
| Eşleştirici data ile dört işi birleştirir | İ9 "Eşleştirici → Data + 4 bakışı kural mimarisi ile eşleştirir."; İ6 "eşleştirici = tanımlar. En son sentezleyerek." |
| x→y komuta, z yalnız dataya bakar; birbirini beklemez | İ2 "Multi + Data + CODER → Görevi eş zamanlı işleyebilir."; İ3 "Aynı anda, ama veri sırası yapılır" |

### Adımlar, birleştirme, sınama, puan

| Tasarım kararı | Ustanın tümcesi |
| --- | --- |
| Yöntem sıralı adımdır; adım yalnız datayı ve önceki adımı kullanır | İ2 "Kural dizilimi tanımlanır [Neden-sonuç]."; İ2 "Sıralı mantıkla yapılır."; İ6 "Arasında adımlar tanımlanır (eşlenir)." |
| Adımlar arasında öncelik yok, yalnız yazılış sırası | İ3 "Öncelik mekanizması → Öncelik yoktur."; İ3 "Adım 1 = Adım 2 = Adım 3" |
| `aktar` adımı: data olduğu gibi yere konur | İ2 ""Bugün günlerden ne?" → Data = Bugün X günüdür"; İ2 "⇒ Data aktarılır." |
| `arac` adımı: iş araçla (Skillpack) yapılır; model araç kodu taşımaz | İ8 "Mantıksal LM + Skillpack ⇒ Hızlı adımlar ve yeterli çıktı"; E2 "Araç - Skills" |
| Yöntem girdiye bağlı değildir; aynı anlam aynı adımla işlenir | E1 "Yapılan işin nasıl yapılacağı basit parçalar ile ayrıştırılıp ADIMA dönüştürülür. Bu sayede model o işi yaptığında benzer durumlarda aynı işi yapar. Girdi farklı olsa bile çıktı o adımla işler." |
| `mlm-topla`: yerler kalıpta birleştirilir, çıktı metindir | İ2 "Ana işlemde (toparlama) ⇒ Birleştirilir."; İ1 "Dağıtık kuralların sentezlenmesi sonucunda oluşan mantıksal çıktı oluşturma."; İ8 "Minimum iş ⇒ Maksimum verim + Metin çıktısı?" |
| `mlm-sina`: çıktı ayrı bir işle sınanır | E1 "Yapılandırıcı → Çıktıyı sınayan mimaridir." |
| `mlm-puanla`: dil değil iş puanlanır; sayılan hata ve iş | İ3 "Dil yerine yapılan işi puanla?"; İ3 "Hesaplanan şey: hata / iş"; İ3 "Çıktının doğruluğudur." |
| Data modele dışarıdan, o an verilir; `iz` turun hafızasıdır | İ4 "Data ⇒ Anlık çekilir ⇒ Hafızada kullanılır."; İ3 "Vektör → Adımları hafızada + dille tanımlar." |
| Soru–anahtar–değer karşılığı: Q = x,y,z,c; K = seçilen yöntem; V = adım sırası ve birleştirme | İ8 "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri / K ⇒ Ne yapmalıyım? ⇒ Leibniz + Q / V ⇒ Nasıl sıralanacak? ⇒ Q + K = Çıktı" |

### Eğitim

| Tasarım kararı | Ustanın tümcesi |
| --- | --- |
| Eğitim = arşive yöntem yazmak; ağırlık üretilmez | E1 "Her olgunun olası çözümleri sunulmak yerine yöntem verilir." |
| Önce yöntem öğretilir, sonra sınanır | E1 "Sınama öncesi yöntem ↳ Araçlar, kullanımı ve çalışma mimarisi öğretilir." |
| Sınama sentetik, basit olgularla yapılır (`egitim.py`, `ornek/olgular.json`) | E1 "Temsil ⇒ Soyuttan somutlaşan sentetik durumsal olgulardır."; E1 "Basit + … + kolay görevler uygulanır." |

## 3. Standart v3.0.0 ile ilişki

| Sınır | Modelde |
| --- | --- |
| Bir iş bir beceri (§3) | Yedi beceri, her biri tek `perform(istek)`; `action`/`mode` alanı yok; beceri başka beceri çağırmaz, çağıran zincirdir (§10). |
| Dış bağımlılık yok | Becerilerde yalnız standart kütüphane (`re`); testte denetlenir. |
| Tahmin ve sıklık yok | Eşleşme yalnız tam eşitliktir; sayı, puan, yakınlık, sıklık hiçbir kararda yok. |
| Bilinmeyende "bilmiyorum" | Beş neden: `tanimsiz-soz`, `bagintisiz-dizi`, `yontem-yok`, `gereklilik-karsilanmadi`, `esit-adimli-yontemler`. |
| Belirlenimcilik (§6) | Saat, ağ, dosya, ortam değişkeni okunmaz; data açık girdidir. Kayan nokta yok. |

## 4. Tasarımın söylemediği kararlar

Aşağıdakiler iki metinde yazmıyor. Uydurulmadı; her birinde en dar davranış seçildi ve burada yazıldı.
Usta başka türlü derse ilgili beceri değişir.

1. **z neyi kapsar.** Usta ölçüyü verdi ama z'nin içeriğini saymadı. Modelde z = yöntemin adımlarında adı geçen
   her data ve her aracın elde olması. Komutun anlamıyla yöntemin eşleşmesi z'ye değil c'ye kondu
   (E2'deki "Uyum" tümcesinin iki yarısına göre). Bu ayrım benim okumamdır.
2. **Dördüncü bakış.** İ9 "x, y, z, **t**" der; E2 dördüncüyü "**c** = Eşleme" diye tanımlar. t'nin tanımı yok,
   t = c olduğu da yazmıyor. Model tanımı olan dördü (x, y, z, c) kurar; t için bir şey kurulmadı.
3. **"4 vektör-beceri" hangi dört.** İ6/İ8 dört beceriden söz eder; E1'de "Dilsel, Hafıza, Kalkülatif, Data"
   sayılır ama başlığı `[?]`. Model dört işi E2'nin harflerinden aldı; E1'deki dörtlüye ayrı beceri kurulmadı.
4. **Leibniz.** E1 "Dilsel ⇒ Leibniz" ve İ8 "K ⇒ Leibniz + Q" Leibniz'i anar ama kuralını iki metin de yazmaz.
   Modelde Leibniz kuralı yoktur; dil eşleşmesi sıralı dizinin tam eşitliğidir.
5. **Parça sınırı.** İ2 "Deterministik (gramer) sınırları" der, grameri vermez. Modelde sınır boşluktur; söz
   yazıldığı gibi aranır (`ne?` tek sözdür, `Bugün` ≠ `bugün`). Ek, kök, noktalama kuralı yok.
6. **Tanımsız söz.** Atlanır mı, komut mu düşer — yazmıyor. Model komutun tamamına `bilmiyorum` der.
7. **Kısmi bağıntı.** Komutun bir bölümü bağıntıya uyuyorsa ne olur — yazmıyor. Model yalnız bütün diziyi eşler.
8. **En az adımda eşitlik.** Ölçü eşit adımlı iki yöntem için bir şey demiyor. Model seçmez, `bilmiyorum` der.
9. **"Benzer durum".** E1 "benzer durumlarda aynı işi yapar" der; benzerliğin ölçüsü yok. Modelde aynı iş,
   aynı anlam demektir. Yapılan işten kendiliğinden yeni yöntem türetme kurulmadı.
10. **Yapılandırıcının ölçütü.** E1 sınar der, neyi sınadığını demez. `mlm-sina` yalnız çıktının seçilen
    yöntemden ve eldeki datadan çıktığını sınar; çıktının dünyaya göre doğru olup olmadığını sınamaz.
11. **98,9.** İ3 "hata / iş < 98,9" der; birimi (oran mı, yüzde mi) ve hangi yönde okunacağı yazmıyor.
    `mlm-puanla` hata ve iş sayısını verir, bölmez, eşik uygulamaz. "bilmiyorum"u işe saymaması benim okumamdır
    (İ4 "iş yapılmaz").
12. **Datanın kaynağı.** İ4 "Data = Anlık netten çekilir" der; standart beceride ağı yasaklar (§6). Model ağa
    çıkmaz; datayı çağıran verir. Datayı kimin, nereden çektiği bu tasarımın dışındadır.
13. **Eşzamanlılık.** İ2/İ3 "aynı anda" der. Tasarımda x→y ile z birbirinden bağımsızdır ve aynı anda
    koşabilir; başvuru kodu onları sırayla çağırır (sonuç aynıdır). Bir yöntemin bağımsız adımlarını aynı anda
    koşturma kurulmadı.
14. **Görsel ve ses.** İ4 "Görsel + Metin + Ses" der. Model yalnız metin çıktısı verir.
15. **Kalıcı hafıza.** `iz` turla birlikte döner; turlar arası saklama kurulmadı (standart çağrılar arası kalıcı
    durumu beceride yasaklar; kimin saklayacağı yazmıyor).

Dayanılmayan `[?]` satırlarından bazıları: İ1 "İlişki parçada → Sayısal …", İ1 "Kod dili → … "C"", İ3 öncelik
satırının devamı, İ4 "Kişi (kullanıcı) öz tanıtması", İ6 "Konum imzası", İ7 "Tek iş = Vektör = Yönerge",
E1 "Hafıza ⇒ komut zinciri", E2 "Kantçı" satırları.

## 5. Çalıştırma

`chain/` içinden, yalnız Python 3 standart kütüphanesiyle:

```
python3 -m unittest mlm.test_mlm -v                              # 22 test
python3 mlm/egitim.py mlm/ornek/arsiv.json mlm/ornek/olgular.json   # 5 olgu: iş 2, hata 0, bilmiyorum 3
```

Örnek (İ2'deki soru): komut `Bugün günlerden ne?`, data `{"gun": "Çarşamba"}` → `Bugün Çarşamba günüdür`.
Data yoksa, sözlerin sırası değişirse ya da tanımsız söz varsa → `bilmiyorum`.
