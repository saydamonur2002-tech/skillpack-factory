---
name: kok-skillpack
description: Kök beceri (X şeması). Türkçe suali kuralla, İngilizce suali dilbilgisiyle okur, cevabı onaylı kayıttan ya da doğrulanmış kuraldan türetir, emin değilse "bilmiyorum" der. Model ve sinir ağı yok; yalnızca işlemcide çalışan C programı, belirlenimli. Kök beceri, X şeması, sual-ara, kesin/zannî bilgi, işlemcide deterministik test sorulduğunda kullan.
---

# Kök beceri (X)

Verdiği her kesin cevabın doğru olmasını sağlayan beceri. Sinir ağı, model, ağırlık, eğitim,
olasılık ve kayan nokta yoktur. Tek bir C programıdır; yalnızca karşılaştırma, kaydırma, toplama,
çıkarma ve çarpma kullanır. Aynı girdi her zaman aynı çıktıyı verir.

## X şeması

Her sual sırayla şu adımlardan geçer; ilk tutan adım cevabı verir.

| Adım | Soru | Tutarsa | Fıkıh usulündeki karşılığı |
|---|---|---|---|
| 1. Sual | Ne soruldu, doğru anlaşıldı mı? | devam | — |
| 2. Kayıt | Onaylı bilgi var mı? | **Kesin** (`K kayit`) | Nas, nakil |
| 3. Kural | Kural tam tutuyor ve doğrulanıyor mu? | **Kesin** (`K kural`) | Mantıksal kıyas |
| 4. Benzerlik | Sual bilinen bir suale benziyor mu? | **Zannî** (`Z`) | Fıkhî kıyas, illet |
| 5. — | Hiçbiri tutmadı | **Bilmiyorum** (`B`) | Tevakkuf |

İlkeler: sıra bozulmaz; derece gizlenmez (zannî cevap kesin gibi sunulmaz); susmak meşrudur.
Düzeltme yukarıdan aşağıya işler: usta hafızaya kayıt ya da engel eklediğinde zannî cevap düşer.
Kayıt da denetlenir: doğrulayıcıdan geçmeyen ya da kuralla çelişen kayıt `B antinomi` verir.

## Parçalar

| Dosya | İş |
|---|---|
| `src/sual.h` | **sual-ara**: Türkçe metinden işi ve sayıları bulur. Kapalı sözlük: bilinmeyen sözcük varsa cevap kesin olamaz. |
| `src/kok_beceri.h` | **üret → doğrula → kapı**: bölme (64 bit), EBOB (32 bit), asal çarpanlara ayırma (32 bit); her işin bağımsız doğrulayıcısı var. |
| `src/sor.c` | Akış: sual → kayıt → kural → benzerlik → bilmiyorum. |
| `hafiza/hafiza.txt` | Ustanın eklediği bilgi: `kayit`, `engel`, `soz`, `anahtar` satırları. Program kendisi ekleyemez. |

Zannî yol şu durumlarda devreye girer: sualde sözlükte olmayan sözcük var; bölen, sayıdan
sonraki sözcüğün ekinden anlaşıldı ("12 kişiye"); sayı binlik ayraçla yazıldı ("1.250").
Başka bir işleme işaret eden sözcük (topla, çıkar, çarp, değil…) varsa benzerlik kurulmaz.

## Dil mimarisi: İngilizce (`src/dil_en.h`, `src/sor_en.c`)

Türkçe okuyucu sözcük eşleştirir; İngilizce okuyucu **dilbilgisi** okur. Anahtar sözcük, engel ve
sözlük listesi yoktur: cümle dilbilgisine tam uyuyorsa okunur, uymuyorsa `B not-understood` olur.
Cümleden bir ifade ağacı kurulur (ara biçim), ağacın her düğümünü kök beceri hesaplar ve doğrular.

```
echo "What is half of the product of 496 and 84?" | cikti/sor_en
K half(mul(496,84)) = 20832
```

- İşler: toplama, çıkarma, çarpma, bölme, bölüm, kalan, EBOB, EKOK, asal çarpanlar, en büyük /
  en küçük asal çarpan, yarı, iki katı, asal mı. Her birinin bağımsız doğrulayıcısı var.
- Yapılar: iç içe ifade ("the gcd of (the product of 12 and 18) and the lcm of 8 and 20"), zincir
  ("add 84 and 12, then divide by 3"), olumsuzlama ("do not divide 84 by 12, multiply them"),
  düzeltme ("divide 84 not by 12 but by 7"), önceki sonuca gönderme ("multiply the remainder by 5").
- Gerçekten belirsiz cümle cevaplanmaz: "2 plus 3 times 4" → `B ambiguous`; parantezle cevaplanır.
- Dilbilgisinin tamamı `src/dil_en.h` dosyasının başında 16 satırdır.

Sonuç (23.100 soru, 20.962 farklı cümle, 0,03 saniye; hakem beklenen değeri cümleyi üreten
ağaçtan hesaplar):

| Küme | Soru | Doğru | Yanlış | Bilmiyorum |
|---|---|---|---|---|
| Yalın sualler | 4.200 | 4.200 | 0 | 0 |
| Yapılı sualler (zincir, olumsuzlama, düzeltme) | 5.400 | 5.394 | 0 | 6 (sonuç negatif) |
| Rastgele iç içe ağaçlar, derinlik 1–4 | 2.495 | 2.492 | 0 | 3 (300 karakterden uzun) |
| Sonucu kapsam dışı ağaçlar | 1.105 | — | 0 | 1.105 |
| Gerçekten belirsiz | 1.800 | — | 0 | 1.800 |
| Kapsam dışı girdi | 2.700 | — | 0 | 2.700 |
| Dilbilgisine uymayan / başka şey soran | 3.300 | — | 0 | 3.300 |
| Geçerli ama dilbilgisinde olmayan ifade | 2.100 | 0 | 0 | 2.100 |

Sınırlar: dilbilgisinde olmayan ifade ("84 over 12", "split 84 into 12 equal parts", "84 + 12",
yazıyla sayı) okunmaz. Cümle 300 karakteri geçemez. Dilbilgisini ve testi aynı kişi yazdı.
5 farklı derleme aynı çıktıyı verdi.

## Kullanım

```bash
sh calistir.sh                                   # derler, bütün testleri çalıştırır
echo "84'ü 12'ye böl" | cikti/sor hafiza/hafiza.txt
```

Hafızaya bilgi eklemek için `hafiza/hafiza.txt` dosyasına satır eklenir:

```
kayit carpan 4294967297 641 6700417     # onaylı bilgi (kuralın kapsamı dışında)
engel yarısı                            # bu sözcük geçen sualde benzerlik kurulmaz
soz bolme var                           # bu sözcük bölme sualinde bilinen sayılır
anahtar bolme sirali içinde kaç tane    # bu ifade bölme sualidir; sirali: ilk sayı bölünen, ikinci bölen
anahtar ebob serbest ortak bölen en büyük
```

## Tutulan sonuç

Intel Xeon, tek çekirdek. 29.200 Türkçe soru (73 kalıp × 400), 0,03 saniye.

| Hafıza | Kesin doğru | Kesin yanlış | Zannî doğru | Zannî yanlış | Bilmiyorum |
|---|---|---|---|---|---|
| Boş | 7.652 | 0 | 748 | 2.400 | 18.400 |
| Sürüm 2 (6 engel, 1 kayıt) | 8.052 | 0 | 748 | 0 | 20.400 |
| Sürüm 3 (+5 anahtar ifade, 4 sözcük) | 10.052 | 0 | 748 | 0 | 18.400 |

- Kesin cevaplarda yanlış yok. Zannî yol düzeltmeden önce dört cevabın üçünde yanıldı.
- Sürüm 3'te cevabı olan 10.800 sorunun hepsi cevaplandı; kalan 18.400 "bilmiyorum"un hepsi
  cevap verilmemesi gereken sorulardır (tuzak, kapsam dışı, alakasız).
- Engeller ve anahtar ifadeler bu testte görülen kalıplara göre yazıldı; sonuç yalnızca bu test
  için geçerlidir. Görülmemiş bir ifade yine "bilmiyorum" ya da yanlış zannî cevap alabilir.
- Çekirdek: 36.024 iş bağımsız hakemle 0 fark; 6 milyon işte 0 antinomi; kasıtlı bozulan
  üreticinin bütün sonuçları kapıda yakalandı.
- Belirlenimlilik: gcc ve clang, optimizasyonlu ve optimizasyonsuz 5 derleme aynı çıktıyı verdi.

## Sınırlar

- Kuralları, sözlüğü ve test sorularını aynı kişi yazdı. Başkasının soruları açık bulabilir.
- Usta onayı: standart İngilizce okuyucu ve çekirdek 2026-12-10'da onaylandı ve mühürlendi (`ONAY.md`,
  `sh muhur.sh`). Türkçe okuyucu ve hafıza dosyaları hâlâ `onay bekliyor`.
- Ustanın kuralı: şimdilik standart İngilizce.
- Hafıza özeti 64 bitlik basit bir özettir, kriptografik değildir.
- Kapsam üç işle sınırlıdır. Tanımadığı geçerli suallere "bilmiyorum" der.
- Tek makinede denendi; başka işlemci ailesinde ölçülmedi.
- Hakem (soru üretme ve puanlama) Python'dadır; çalışan sistemde Python yoktur.
