---
name: ilke-skillpack
description: Nöronsuz, ağırlıksız 0/1 öğrenme sistemi (8 bit). Kayıtlardan cevap verir, kayıtta yoksa kayıtlara uyan en basit parçanın yönüne gider, yer değiştirebilen girdileri kümeler, ret aldığında doğru çıktıyı kayda geçirir, önceden öğrenilmiş benzer kuralı kendisi seçip taşır. Model ve sinir ağı yok; yalnızca işlemcide çalışan C programı, belirlenimli. İlke sistemi, 0/1 öğrenme, küme ve permütasyon, kaos-düzen dengesi, yanlışa giden yön iptal, PMLB mantık testi (corral, parity5, mux6), nöronsuz kural öğrenme sorulduğunda kullan.
---

# İlke skillpack

Sinir ağı, ağırlık, ondalık sayı ve eğitim içermeyen bir 0/1 öğrenme sistemi. Tek dosyalık bir C
programıdır (`bayt.c`). Aynı kayıtlar ve aynı soru her zaman aynı cevabı verir.

## Ne zaman kullanılır

- 8 bite kadar 0/1 girdili, 0/1 çıktılı bir görevde kayıtlardan kural çıkarmak istendiğinde.
- "Bu sistem nasıl öğreniyor", "nöron olmadan öğrenme" ya da ilkelerin kendisi sorulduğunda.
- PMLB mantık görevlerinde (corral, parity5, mux6) ölçüm tekrarlanmak istendiğinde.

Kapsam dışı: 8 bitten geniş girdiler, çok sınıflı çıktılar, çelişkili (gürültülü) kayıtlar.
Bu durumlarda sistemi zorlamayın; kapsam dışı olduğunu söyleyin.

## İlkeler

1. **0 ve 1 netlik.** Bir parça kayıtlara ya uyar ya uymaz. Puan, olasılık, "kısmen doğru" yoktur.
2. **Aynı anda.** Bütün parçalar birlikte ele alınır; her biri diğerlerinden bağımsız yargılanır.
3. **Yanlışa giden yön iptal.** Tek bir kayıtla çelişen parça ya da yer değiştirme bir daha kullanılmaz.
4. **Şema değil çıktı.** Parça şemasıyla değil, 256 girdideki 0/1 çıktısıyla tanınır. Aynı çıktıyı
   veren bütün şemalar tek parçadır.
5. **Basitlik.** Kayıtlara uyan parçalardan en az hücreli olanın dediği yöne gidilir.
6. **Susmak yok.** Sistem net 0 ya da 1 üretir. Onay da ret de doğru çıktıyı belli eder ve kayda geçer.

## Kurallar (programın yaptığı)

| Kural | Ne yapar |
|---|---|
| Kayıt | Sorulan girdi (küme değeriyle) kayıtta varsa cevap oradan yazılır. Hesap yok. |
| Küme | Yer değiştirmesi iki kaydı çelişkiye düşürmeyen girdi konumları bir kümedir. Küme yalnızca "kaç tane 1 var" değerini taşır (sıralı bitler ve ikili sayı). |
| Küme iptali | Doğrudan çelişki kesin iptaldir. Dolaylı çelişkide yalnızca olası suçlu yer değiştirmeler askıya alınır. |
| Parça | İki girişli 0/1 tablolardan kurulan, en fazla 3 hücreli her şey. |
| Bölme | Hiçbir parça bütün kayıtlara uymuyorsa kayıtlar bir (gerekirse iki) girdinin değerine göre kümelere ayrılır ve her kümede ayrı parça aranır. |
| Denge | İsteğe bağlı. Her tablonun yayılması tam 1,0 olmalıdır; FARKLI/EŞİT tabloları dışarıda kalır. |
| Yönelme | Ret gelince doğru çıktı (verilenin tersi) kayda geçer; yanlış kümeler bu kayıtla iptal olur. |
| Taşıma | Tam öğrenilmiş 3 bitlik bir görevin kuralı yeni görevde tek parça olarak kullanılabilir. Sistem, kayıtları en az hücreyle açıklayan adayı kendisi seçer; eşitlikte hiçbir şey taşımaz. |

## Kullanım

Derleme (yalnızca standart C derleyicisi gerekir):

```bash
gcc -O2 -o bayt bayt.c
```

Çağrı biçimi:

```
./bayt <veri.txt> <kayit_yuzdesi> [kosu] [denge 0|1] [A_yuzdesi] [sec] [tasinan_gorev.txt ...]
```

- `veri.txt`: her satırda bir girdi ve çıktısı, örnek `010110 1`. En fazla 8 bit.
- `kayit_yuzdesi`: girdilerin yüzde kaçı sisteme kayıt olarak verilir; kalanı sorulur.
- `kosu`: rastgele ayırma sayısı (varsayılan 20).
- `A_yuzdesi`: 0 değilse tekrarlı test. A grubu sorulur, onay/retleri kayda geçer, aynı A yeniden
  sorulur. B grubu hiç geri bildirim almaz.
- `sec`: ardından gelen aday görevlerden benzer olanı sistem kendisi seçer. `sec` yazılmazsa
  verilen görevlerin hepsi taşınır.

Örnekler:

```bash
./bayt veri/corral.txt 75 20 1
```

```bash
./bayt veri/mux6.txt 50 20 1 25
```

```bash
./bayt veri/mux6.txt 50 20 1 0 sec veri/secici3.txt veri/cogunluk3.txt
```

## Çıktıyı okuma

- `DOGRU %`: sorulan girdilerde doğru cevap oranı. Yanındaki "hep çoğunluk sınıfı" tek kıyastır.
- `kayittan / parcadan / tek bolmeyle / cift bolmeyle / cevap cikmadi`: cevabın hangi yoldan geldiği.
- `deger araligi`: kümeler sayesinde hesabın yapıldığı girdi sayısı (2^bit yerine).
- `esit kalan`: 0 ve 1 yönünün aynı basitlikte çıktığı sorular; bunlarda cevap 0 verilir.
- `sistemin secimi`: `sec` kipinde hangi adayın kaç koşuda seçildiği.

Sonucu aktarırken ölçülen sayıyı olduğu gibi verin. Program "cevap çıkmadı" diyorsa bunu gizlemeyin;
o sorularda verilen 0 bir tahmin değil, varsayılandır.

## Ölçülmüş sonuçlar (20 koşu, denge açık)

Standart test: kayıtların bir bölümü verilir, kalan girdiler sorulur, test sırasında onay/ret yoktur.

| Görev | Kayıt %75 | Kayıt %50 | Kayıt %25 |
|---|---|---|---|
| corral (6 bit) | %100 | %95,5 | %74,1 |
| parity5 (5 bit) | %100 | %100 | %99,0 |
| mux6 (6 bit) | %100 | %75,0 | %57,5 |

Tekrarlı test (mux6, 32 kayıtla başlar): A grubu %75,3 → %100; hiç sorulmamış B grubu %74,7 → %97,5.

Taşıma (mux6, kayıt %50): taşıma yok %75,0; sistem seçiciyi kendisi seçti %82,5 (20 koşunun 20'sinde).

## Bilinen sınırlar

- **Az kayıtta yanlış küme.** Kayıt azken yanlış bir yer değiştirmeyi çürütecek çift bulunmayabilir;
  sistem olmayan bir küme kurar ve ondan yanlış cevap türetir. Ret alınca düzelir, standart testte düzelmez.
- **Parçalar 3 hücreyle sınırlı.** Bölmeyle birlikte en fazla dört kümede 3'er hücrelik kurallara ulaşır.
- **Kümeler simetrik görevlerde çok yardımcı olur.** Çoğunluk ve paritede cevap küme değerinden doğrudan
  okunur; bu, kuralın keşfi değil, uygun yazımın verilmesidir.
- **Taşıma** yalnızca 3 girişli, tam öğrenilmiş (8 kaydı da olan) kurallar için yazılmıştır.
- **Karşılaştırma yok.** Aynı verilerde bir sinir ağı ya da karar ağacıyla yan yana ölçüm yapılmadı.
- Ölçümler küçük ve gürültüsüz üç göreve dayanır (en fazla 64 tekil girdi).

## Dosyalar

- `bayt.c`: sistemin tamamı.
- `veri/corral.txt`, `veri/parity5.txt`, `veri/mux6.txt`: PMLB deposundan (EpistasisLab/pmlb) alınan
  görevlerin tekil girdileri.
- `veri/secici3.txt`, `veri/cogunluk3.txt`: taşıma için üretilmiş 3 bitlik basit görevler (PMLB'den değil).
