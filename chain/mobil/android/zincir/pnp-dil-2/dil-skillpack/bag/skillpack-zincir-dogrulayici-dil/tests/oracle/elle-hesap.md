# Elle hesap kanıtı: skillpack-zincir-dogrulayici 6.2.0-b (sürüm-b)

Beklenen değerler paket kodu çalıştırılmadan, aşağıdaki kurallarla elle kuruldu. 6.2.0'da özet (anahtar) yoktur.

Koordinatlar `assets/kumeler.json` tablosundan elle okundu (karakter j = bit j; TASLAK özellikler):

- mantik/sayma = [alt-dizi-uretimi, denklik-siniflari, kombinasyon-uretimi, permutasyon-uretimi]. alt-dizi sıra 0 -> `0000`; permütasyon sıra 3 -> `1100`. Tek alanlı, alan sırası 0 -> `00`. Son adım -> `1`, başka kümeden girdi yok -> `0`. Sonuç: alt-dizi `00000010`, permütasyon `11000010`.
- mantik/normal-bicim = [cnf-donusumu, ...]. cnf sıra 0, alan `sonuc` sıra 0. İç adım: `00000000`; son adım: `00000010`.
- mantik/sat-opt = [asgari-vurucu-kumeler, bdd-kurma, cdcl-sat, ...]. cdcl sıra 2 -> `0100`; alanlar [model, tatmin], model sıra 0 -> `00`; son -> `1`; girdi normal-bicim'den -> `1`. Sonuç `01000011`.
- mantik/onerme-cikarimi = [dpll-sat, horn-ileri-zincir, onerme-rezolusyonu]. dpll sıra 0; model sıra 0; son; girdi normal-bicim'den. Sonuç `00000011`.

Puan birimi 0,00001: geçen zincirin adım koordinatlarına 11 eklenir; sürüm-b'de kalan zincir yazılmaz. İlkedeki adım atlanmaz, çalıştırılır. Tur sonunda dokunulan koordinat, yanlış puanı > 0 ve doğru puanı <= yanlış puanıysa ilkededir; değilse ilkeden çıkar. Ağırlıktan hiçbir şey silinmez.
Örnek değerleri elle sayıldı: [1,2] dizisinin alt dizileri [],[1],[2],[1,2]; permütasyonları [1,2],[2,1]. A | B için {A: doğru} her B'de doğru; {A: yanlış, B: yanlış} yanlış; {B: doğru} her A'da doğru.
Sıra (5.7.0, 10 vektör, orta yol; Onur önerimin 1-3. maddelerini kabul etti): k. vektör (k = 0..9) bekleyen adayları eşleştiricinin sırasının k kez kaydırılmış hâliyle görür ve tam bir sıra verir. Her yolun 10 sıradaki yeri (0'dan) toplanır; toplamı küçük olan önce, eşitse eşleştiricinin sırası. Örnek seçim gördüğü sırayı döndürür. İki adayda her yol 5 vektörde 0., 5 vektörde 1. yerdedir: toplamlar 5 ve 5, eşit, eşleştiricinin sırası kalır. Üç adayda k mod 3 = 0 dört, 1 ve 2 üçer kez olur.
Akış (6.2.0-b, sıfır toplam): sıra çağrısının çıktısı yalnız `sira`dır; zincir çağrısının girdisi tek zincir, sonucu, örnek ve hafızadır. Hiçbir çıktı sonraki çağrıya geri verilmez; işlem sürecinde kayıt tutulmaz.


## tipik-sira

Hafıza boş. Örnek seçim gördüğü sırayı döndürür. Çift numaralı 5 vektör [0,1], tek numaralı 5 vektör [1,0] görür; yer toplamları 5 ve 5, eşit: eşleştiricinin sırası [0,1]. Çıktı yalnız sıradır, aday listesi geri gelmez.

## tipik-en-basit-yol

Alt dizi ilkede ama atlanmaz; kodda ölçü yok, puan sırayı değiştirmez: [0,1].

## tipik-uc-aday

Üç aday, 10 vektör. k mod 3 = 0 dört kez, 1 ve 2 üçer kez. Yer toplamları: 0: 4·0+3·2+3·1 = 9; 1: 4·1+3·0+3·2 = 10; 2: 4·2+3·1+3·0 = 11. Sıra [0,1,2].

## tipik-zincir-yok

Aday yok: boş sıra.

## tipik-secim-vektorde

Seçim gördüğü sıranın tersini verir: çift vektörler [1,0], tek vektörler [0,1]. Toplamlar 5 ve 5: eşleştiricinin sırası.

## uc-tekrar-siraya-girer

cnf(cnf(x)) artık elenmez (eleme benim seçimimdi); sıraya girer.

## tipik-karar

Alt diziler başka sırada ama dördü de birer kez var: vektör sağlandı, geçti. Yalnız dokunulan küme döner.

## tipik-ilkeden-silinir

Alt dizi ilkedeydi, geçti: [0,10] -> [11,10], doğru önde, ilkeden silinir. Permütasyon dokunulmadı, ilkede kalır.

## uc-model-kismi

Kısmi model {A: doğru}: A | B doğru, geçti.

## uc-kaldi-yazmaz

Sürüm-b: sonuç değilse yazılmaz. Kalan zincir iz ve hafıza bırakmaz.

## uc-hepsi-kaldi

Permütasyon alt diziler değil: kaldı, yazılmaz; hafıza değişmez.

## uc-tekrar-calisir

cnf(cnf(A)) = A: CNF ve eşdeğer, geçti. İki adım iki ayrı koordinat.

## uc-calisma-hatasi

Çalışma hatası iz bırakmaz, hafıza değişmez.

## gecersiz-karisik-cagri

Sıra çağrısı ile zincir çağrısı aynı girdide olamaz.

## gecersiz-cagri-yok

Ne adaylar ne aday var.

## gecersiz-sonucsuz-aday

Zincir verilmiş, sonucu yok.

## gecersiz-sonuc-bicimi

cikti durumunda deger yok.

## gecersiz-aday-bicimi

Aday eşleştiricinin öğesi değil: adim_sayisi yok.

## gecersiz-baslangic

Plan 'dizi' alanından başlıyor, örnekte yok.

## gecersiz-vektor

Vektörde bilinmeyen işlem.

## gecersiz-vektor-alani

Vektör örnekte olmayan alanı okuyor.

## gecersiz-koordinat

Koordinat 7 karakter.

## gecersiz-eksik-ornek

ornek yok.

## gecersiz-secim-deger

Seçim sonucu okuyamaz.

## gecersiz-secim-permutasyon-degil

Seçim [0,0]: permütasyon değil.

## gecersiz-vektor-eski-bicim

Vektör {secim, yonerge} olmalı.

## gecersiz-yazilan

Sürüm-b: işlem sürecinde kayıt tutulmaz, yazilan alanı yok.
