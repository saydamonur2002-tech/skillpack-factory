# Leibniz mimarisi — Türkçe, kök ve ek ayrı

Ayrı bir mimaridir: `chain/mlm/` modeline bağlanmadı, arayüze ve `dil_adim` metinlerine dokunulmadı.
Standart v3.0.0 paketi, usta onayı, imza, anahtar **üretilmedi**.

## Dayanak

Ustanın 23 Aralık 2026 iletileri, olduğu gibi:

- "liebnez mimarsini kur. ayrı olarak"
- "6=>github liebnez=>dil şimdilik türkçe kök ve ek ayrı."
- "bütün kelimeler olmalı"
- "sadece türkçe"

İkinci iletiyi şöyle okudum (okuma benimdir): MLM tasarımındaki açık karar 6 (datanın kaynağı) = GitHub; Leibniz
için dil şimdilik Türkçe, kök ve ek ayrı tutulur.

Leibniz kuralı, `claude/adoring-babbage-t5q5z7` dalındaki `leibniz.py` başlığında yazılı olan kuraldır:
"her öğenin sayısı özelliklerinin asallarının çarpımıdır; istenen sayı sağlanan sayıyı tam bölüyorsa VE istenenin
sırası sağlananın içinde korunuyorsa bağlanır." O dosyadan kod ya da sayı alınmadı; yalnız bu kural alındı.

## Parçalar

| Dosya | İş (tek) |
| --- | --- |
| `beceriler/leibniz-ayir` | Türkçe sözü kök ve eklerine ayırır; bütün ayrışımları verir, seçmez |
| `beceriler/leibniz-sayi` | özellik dizisinden Leibniz sayısını (asalların çarpımı) verir |
| `beceriler/leibniz-karsilar` | istenen sağlanana bağlanır mı: tam bölme VE sıra |
| `beceriler/kokses-ayir` | kökü değinge + köksese ayırır, kararlı kökünü verir (`kaynak/kokses.md`) |
| `beceriler/kokses-okuma` | değinge ve köksesin Kökses Teorisi kitabındaki okumasını verir (kitabın sözü, sayfası) |
| `beceriler/ses-turu` | ünlünün kitaptaki türünü verir: sabit ya da uyumlu |
| `zincir.py` | üçünü sırayla çağırır; asal tablosunu veriden kurar; karar vermez |
| `kur.py` | (üretimde) GitHub kaynağından `veri/` dosyalarını üretir |
| `olc.py` | ayırıcıyı kaynağın kendi test dosyalarıyla ölçer |
| `veri/` | kökler, ekler, kaynak kaydı, lisans |

Bir sözün özellikleri: kökün kendisi (`kok:ev`), kökün türü (`<N>`) ve sırasıyla her ek (`<pl>`, `<loc>`).

```
evlerde  ->  ev + ler + de   ->  [kok:ev, <N>, <pl>, <loc>]  ->  sayı = asal(kok:ev) × asal(<N>) × asal(<pl>) × asal(<loc>)
kalıp [<N>, <pl>, <loc>]  evlerde'ye bağlanır      (böler, sıra korunur)
kalıp [<N>, <loc>, <pl>]  bağlanmaz                (böler, sıra bozuk)
kalıp [<N>, <pl>, <abl>]  bağlanmaz                (bölmez)
```

## Veri: GitHub'dan

Kaynak TRmorph'tur (https://github.com/coltekin/TRmorph, MIT, commit `fbceb113…`; ayrıntı `veri/KAYNAK.md`).
Alınan: 76.071 kök kaydı, 520 ek sözlüğü, 1.405 ek kaydı. Kök sözlüğü ve ek sırası **veridir**, kaynaktan mekanik
alındı; hiçbir kök ya da ek elle yazılmadı. Kaynağın ses kuralları (ünlü uyumu, yumuşama, tampon ses, ünlü
düşmesi, zamir çekimi…) sonlu durum biçimindeydi; dış bağımlılık yasak olduğu için `leibniz-ayir` içinde elle
Python'a aktarıldı. Bu bölüm uyarlamadır ve aşağıdaki ölçümle sınandı.

GitHub'da bakılan öteki adaylar: `google-research/turkish-morphology` (Apache-2.0), `obulat/zeyrek` (MIT),
`erayyildiz/LookupAnalyzerDisambiguator` (MIT; kök listesi derlemden toplanmış, ekler ayrı değil bitişik),
`ahmetaa/zemberek-nlp` (GitHub lisans alanı belirsiz). TRmorph seçildi: lisansı izinli listede, kök sözlüğü ve
ek sırası ayrı ve açık dosyalarda.

## Ölçüm (23 Aralık 2026)

`python3 olc.py <TRmorph klonu>`: kaynağın `test/*.test` dosyalarındaki 739 çözümleme satırı. Beklenenleri
TRmorph'un yazarı yazmıştır.

| | Tutan | Toplam |
| --- | --- | --- |
| Kabul satırları (çözümleme çıkmalı) | 458 | 587 |
| Ret satırları (çıkmamalı) | 148 | 152 |
| **Toplam** | **606** | **739** |

Tutmayan 133 satır:

| Sayı | Neden |
| --- | --- |
| 84 | Sayı yazımı (`numbers.test`): rakam ve sayı kuralları aktarılmadı. |
| 34 | Test, kaynağın bu commit'teki sözlüğünde bulunmayan bir etiket bekliyor (`<pass><V>`, `<caus><V>`, eksiz biçimde `<3p>`). `veri/ekler.json` içinde bu kayıtlar yok; kaynağın kendi derlemesiyle karşılaştırılamadı (foma kurulu değil). |
| 6 | Birleşik adlar (`buzdolabı`, `Eminönü`): iyelik ekinden sonraki kaynaştırma n'si kuralı tutmuyor. |
| 4 | Zamirler: isteğe bağlı ünlü düşmesi (`burda`, `nerden`, `orya`) aktarılmadı; `onlar` kök kaydı bulunamadı. |
| 5 | Diğer: olumsuz geniş zaman 1. tekil (`okumam`, `gülmem`) ayrılmıyor; `evlerleri`, `odalarları`, `babasıların` yanlış kabul ediliyor. |

Ayrıca 16 birim testi geçiyor: `python3 -m unittest leibniz.test_leibniz -v` (`chain/` içinden).

## Aktarılmayan kurallar

Sayı ve Roma rakamı yazımı; m'li ikileme (`kitap mitap`); isteğe bağlı kurallar (çift olumsuz, `güvey`e s,
`kendi`ye n, `koy→kon`, `bura→bur`); tümü büyük harfle yazım; `mi`den önce boşluk; kesme imi yalnız `'` ve `’`;
kaynaktaki 32 düzenli ifadeli sözlük kaydı (`veri/alinmayan.txt`). Bu kurallara dayanan söz ayrılmaz
(`bilmiyorum` ya da eksik ayrışım); yanlış kabul görülen yer yukarıdaki 4 ret satırıdır.

## Yazılan kararlar (uydurulmadı; ustanın bakması gerekenler)

1. **Asal atama düzeni.** Kural "özelliklerinin asalları" der, hangi özelliğe hangi asalın verileceğini demez.
   Tablo mekanik kurulur: önce etiketler ASCII sırasıyla, sonra kökler veri sırasıyla; i'inci özellik i'inci
   asalı alır (125.809 özellik). Bu düzen benim seçimimdir. Veri değişirse sayılar değişir.
2. **Çok ayrışım.** Bir sözün çoğu zaman birden çok ayrışımı vardır (`kitabı`: belirtme ya da iyelik; ayrıca
   kaynağın sıfır ekli türetmeleri). Hepsi verilir, sıralanmaz, biri seçilmez. Seçim için ölçü yazılmadı.
3. **"Sadece Türkçe".** Kaynak sözlükte yabancı kişi adları, `tinglish`, yaygın yazım yanlışları ve çocuk dili
   biçimleri de var ve olduğu gibi alındı. Hangi dosyaların çıkarılacağına ben karar vermedim.
4. **"Bütün kelimeler".** Kaynakta ne varsa o: 76.071 kök kaydı. Kaynakta olmayan söz bilinmez; kök tahmin
   edilmez (kaynağın tahminci bölümü alınmadı).
5. **Kökün özelliği.** Öğenin özellikleri olarak kökün kendisini, türünü ve ekleri saydım. Kökün başka
   özellikleri (anlam, kavram) veride yok; eklenmedi.
6. **Hız.** İlk çağrıda veri yüklemesi ~1 sn, söz başına 0,05–0,5 sn, asal tablosu ~4 sn. Standardın 10 sn
   sınırı içinde ama tek sözlük bir beceri için yüksek.

## Eğitim

Başladı: `chain/egitim/EGITIM.md`. Aşağıdaki bölüm ilk aramanın kaydıdır.

### İlk arama (MEB'den önce)

Usta: "git pedagolojik dili bul.githubdan al. anaokuldan -üniye kadar. adım aıdm … basit çok ve farklı."
GitHub'da arandı; bulunanlar:

| Bulunan | Durum |
| --- | --- |
| Türkçe müfredat, kazanım, kademeli kelime listesi | İzinli lisansla depo bulunamadı (aramalar boş ya da lisanssız). |
| Dolch görsel sözcük listeleri (`neenjaw/sight-word-game`, MIT) | İngilizce; yalnız okul öncesi–3. sınıf. Usta "sadece türkçe" dedi: alınmadı. |
| `mikigo/english-chinese-words` (Apache-2.0), `mtvtopcom/k12-question-bank` (MIT) | İngilizce–Çince; kademeli ama Türkçe değil: alınmadı. |

Kademe (anaokulu … üniversite) bilgisini taşıyan, lisansı izinli Türkçe bir kaynak olmadan eğitim adımları
yazılamaz: hangi sözün hangi kademeye ait olduğunu ben belirlersem bu uydurma olur. Gereken: ustanın göstereceği
bir depo ya da kademeleri kendisinin yazması.
