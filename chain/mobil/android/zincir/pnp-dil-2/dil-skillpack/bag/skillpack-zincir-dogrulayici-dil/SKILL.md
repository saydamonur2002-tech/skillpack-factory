---
name: skillpack-zincir-dogrulayici
description: "Eşleştiricinin aday zincirlerini kullanıcının örneğiyle sınar. Sıra çağrısında adayların denenme sırasını örnekteki vektörün seçim yönergesiyle (10 vektör, orta yol) verir; zincir çağrısında tek zincirin sonucunun vektörün (matematiksel yönerge) istediği özelliği taşıyıp taşımadığını o vektörü yürüterek bulur ve geçen zincirin dokunulan kümelerinde ağırlığı ve ilkeyi günceller (sürüm-b: yalnız sonuç yazılır). Çıktı sonraki çağrıya geri verilmez (sıfır toplam). Paket çağırmaz; bir zincirin gerçekten işi yapıp yapmadığı sorulduğunda seçilir."
---

# skillpack-zincir-dogrulayici

## Görev

skillpack-eslestirici 1.1.0'ın aday zincirlerini, kullanıcının verdiği bir örnekle (başlangıç girdisi ve vektör: sonucun taşıması gereken özelliği yazan matematiksel yönerge) doğrular.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

İki çağrı biçimi vardır (6.2.0). Hiçbir çağrının çıktısı sonraki çağrıya geri verilmez (Onur, 16 Ara 14:46: "Girdi=>çıktı döngümde sıfır toplam olması lazım").

- Sıra çağrısı: `adaylar`, `ornek`, `hafiza`. Çıktı yalnız `sira`dır: adayların eşleştirici listesindeki yerleri (0'dan), denenme sırasıyla.
- Zincir çağrısı: `aday`, `sonuc`, `ornek`, `hafiza`. Çıktı `durum` (`gecti`, `kaldi`, `hata`), `iz` ve dokunulan kümelerin yeni `hafiza`sıdır.

Sürüm-b (Onur, 16 Ara 14:53): "B de de 64 kb 0 toplam. Zincir/işlem sınırı yok. Sadece sonuç yazılır. işlem sürecinde kayıt tutulmaz". Yalnız geçen zincirin adımları yazılır; kalan zincir iz ve hafıza bırakmaz; `yazilan` alanı yoktur.

- `adaylar`: eşleştiricinin `result.adaylar` listesi, olduğu gibi (sürüm-b: üst sınır yok).
- `aday`: çalıştırılan zincir, eşleştiricinin listesindeki öğe olduğu gibi (`{adim_sayisi, plan}`).
- `sonuc`: zincirin sonucu: `{durum:"cikti", deger}` ya da `{durum:"hata"}`.
- `ornek`: `girdi` (başlangıç alanı -> değer) ve `vektor` (aşağıya bak).
- `hafiza`: küme adı -> `{agirlik: {koordinat: [dogru_puan, yanlis_puan]}, ilke: [koordinat]}`. Varsayılan boş.

Birimler: puan tamsayıdır, birimi 0,00001 (doğru 11 = 0,00011; yanlış 10 = 0,0001). Saat dilimi, yerel ayar ve ondalık sayı kullanılmaz.

## Önkoşullar

Linux x86_64 üzerinde Python 3.13. Çalışma zamanı bağımlılığı yoktur. Ağ kullanılmaz.

## Kullanım akışı

1. Eşleştiriciyi çağır, adayları al.
2. Doğrulayıcıyı sıra çağrısıyla çağır: `sira` denenme sırasını verir.
3. Yürütücü (Runner) sıradaki zinciri örneğin girdisiyle çalıştırır, doğrulayıcıyı zincir çağrısıyla (o zincir, sonucu, örnek, hafıza) çağırır ve dönen kümelerin `hafiza` değerini o kümenin kendi dosyasına yazar.
4. `durum` `gecti` ise durur. Değilse sıradaki zincirle 3. adımı tekrarlar. Sıra biterse geçen yoktur: bilmiyorum.

## Vektör: matematiksel yönerge

Onur: "Hakemi kaldır. kuralı sürece ekle. Yani vektörlere." Onur: "Vektörün asıl vasfının matematiksel bir yönerge olduğunu bil."

Doğrulayıcıda sabit kural türü ve sabit seçim sırası yoktur. Örneğin `vektor` alanı iki yönerge taşır: `{"secim": ..., "yonerge": ...}`.

- `yonerge`: sonucun taşıması gereken özellik, matematiksel işlemlerle. Doğrulayıcı her denenen zincirin sonucu için yalnız bunu yürütür; `True` verirse zincir geçer.
- `secim`: adayların hangi sırayla (hangi permütasyonla) deneneceği. Aşağıda "Seçim" bölümüne bak.

Yürütülemeyen yönerge ya da seçim için tahmin yapılmaz: INVALID_INPUT.

Aşağıdaki biçim, işlem adları ve sınırlar benim seçimimdir (TASLAK), Onur'un sözü değildir.

- Biçim: `[işlem, ...]` iç içe liste; liste olmayan değer sabittir; sabit liste `["liste", ...]`. Nesne yazılamaz.
- Okuma: `["deger"]` zincirin sonucu (yalnız yönergede), `["adaylar"]` bekleyen adaylar (yalnız seçimde), `["girdi", alan]` örneğin girdisi (alan örnekte olmalı), `["ad", x]` bağlı ad.
- Sayı: `["fark", a, b]` tamsayı farkı a − b.
- Permütasyon: `["permutasyonlar", liste]` listenin bütün permütasyonları (en çok 16 öğe; Onur: "16 aday olsun").
- Mantık: `esit` (JCS eşitliği), `ve`, `veya` (kısa devre), `degil`, `eger`, `dene a b` (a yürütülemezse b).
- Bağlama: `["olsun", ad, değer, gövde]`, `["hepsi"|"herhangi"|"esle", ad, liste, gövde]`.
- Yapı: `tur` (bos, bool, tamsayi, sayi, metin, liste, nesne), `uzunluk`, `us2`, `icinde`, `anahtarlar`, `degerler`, `al`, `nesne_kur`, `birlestir_nesne`, `birlesim`, `cikar`, `benzersiz`, `kume_esit`, `alt_diziler`.
- Önerme mantığı: `formul` (yazım `~ & | ==> => <== <=>`, parantez), `degiskenler`, `atamalar`, `hesapla`, `cnf_mi`.
- Sınır: sürüm-b'de işlem sınırı yok (Onur: "Zincir/işlem sınırı yok"); uzun bir değerlendirmeyi süre ve bellek sınırı durdurur.

`assets/vektorler.json`, 2.3.0'da koda gömülü olan altı kural türünün (tatmin-karari, gecerlilik-karari, cnf-esdeger, model-saglar, alt-diziler, dogruluk-tablosu) vektör karşılığını örnek olarak taşır. Doğrulayıcı bu adları bilmez.

## Seçim: permütasyon vektörde

Onur: "Permutasyon seçim yöntemi ekle. vektöre." Onur (15 Ara): "app seçildiğinde geriye permutasyon yöntemi ile adımlar belirlenir." Onur (16 Ara 07:56): "vektörü ilkeye bağla". Onur (16 Ara 08:21–08:22): "Koordinatlardaki puanları bağlayalım. geri kalan ise istem dışı tut." "Ama sadece girdi olarak gözükecek. sakın bağlantı kurma", "Kullanmayacak değil? serbest bırak". Onur (16 Ara 08:43): "Her bir dağılımı göster. Seçim mekaniği yok? o ilkeye bağlı vektörde." Onur (16 Ara 08:52): "İşte o sınırda permütasyon yok mu? neden seçimleri sınırlayayım".

Adayların denenme sırası vektörün `secim` yönergesinden gelir. Yönerge, gördüğü adayların `sira` numaralarının bir permütasyonunu döndürür (her numara tam bir kez). Permütasyon değilse ya da yürütülemezse INVALID_INPUT.

### 10 vektör (5.7.0)

Onur (16 Ara 08:50): "her ilke 10 tane vektör". Onur (16 Ara 10:33–10:36): "aynı girdinin farklı yorumları ayrı vektörlere verilirse her vektörün seçimi ayrışır. örnek aynı kalır." "A,B ile B,A". Onur (16 Ara 10:49, 12:16–12:18): "evet hakemi kaldır zaten." "En az adım değil. => onu da kaldır." "Kalıyor en basit <kolay> yol." "Sayı var? koordinat var? ilke de var. hepsi statik değil. birleşik. ve vektöre özgü." Onur (16 Ara 12:25): "Aynı anda belirlenecek? seçim ise karşılaştırma ile olacak? ama burada hakem yok. Çünkü hakem yok. herkes bildiği ölçüde. orta yol". Onur (16 Ara 12:41) aşağıdaki 1, 2, 3. maddeleri (benim önerim) kabul etti.

1. 10 vektörün her biri aynı anda kendi tam sırasını verir. k. vektör (k = 0..9) bekleyen adayları eşleştiricinin sırasının k kez kaydırılmış hâliyle görür: A,B,C / B,C,A / C,A,B ...
2. Her yolun 10 vektördeki yerleri (0'dan sayılır) toplanır; toplamı en küçük olan yol önce denenir. Her vektörün sırası eşit sayılır.
3. Toplam eşitse eşleştiricinin sırası kalır.

Kodda ölçü yok: kolay yolun ne olduğuna vektörün kendi seçim yönergesi karar verir; adım sayısı, koordinat puanı, ilke ve dağılım ona girdidir.

Benim seçimim (TASLAK): kaydırma ile 10 sıra kurmak; yerleri 0'dan saymak; `VEKTOR_SAYISI = 10`; 10 vektörün ilke başına ayrı saklanmaması (örneğin tek `secim` yönergesi 10 sırada yürütülür).

Not (hesaptan): örnek seçim gördüğü sırayı döndürdüğü için 10 ya da daha az adayda sıra eşleştiricinin sırasıdır. 10'dan çok adayda eşleştiricinin ilk 9 adayı bazı vektörlerde sona düşer ve toplamları büyür; o zaman sıra değişir.

`assets/vektorler.json`'daki örnek seçim kendi sıralamasını eklemez: gördüğü sırayı olduğu gibi döndürür.

Açık: ağırlık (doğru 0,00011) ve eğimin (yanlış 0,0001) permütasyonu nasıl seçeceği Onur'un sözlerinde belirli değil ("yanlış ne kadar çok olursa o yöne gidiş eksilmeyecek, yeniden tanımlanacak"). `koordinat_puani` seçime serbest girdidir; kod ona bağlı bir şey yapmaz.

Benim seçimim (TASLAK): `{secim, yonerge}` biçimi; `adaylar`, `permutasyonlar`, `fark` işlemleri; seçimin `sira` listesi döndürmesi; ilkeye bağlamanın adım başına `ilkede` alanıyla yapılması; puanın aday başına tek `koordinat_puani` alanı olarak verilmesi (adım başına `dogru`, `yanlis` zaten vardı). `assets/vektorler.json`'daki örnek seçim bu alanlara bakmadan gördüğü sırayı döndürür.

Vektörü sağlayan ilk zincirde yürütücü durur; kalanlar çalıştırılmaz ve iz almaz.

### Sıfır toplam (6.2.0)

Onur (16 Ara 14:46): "Girdi=>çıktı döngümde sıfır toplam olması lazım". 6.0.0–6.1.0'da her çağrının çıktısı bütün aday listesini taşıyıp sonraki çağrıya `onceki` olarak geri veriliyordu; 100 zincirde bu liste 64 KB'yi aşıyordu. 6.2.0'da hiçbir çıktı geri verilmez.

Benim seçimim (TASLAK): iki çağrı biçimi; sıranın aday yerleri (sayılar) olarak dönmesi; zincir çağrısının tek zincirin planını yeniden alması; hafızanın her zincir çağrısında yazılması; geçen yoksa "bilmiyorum" kararının yürütücüde verilmesi; yürütücünün sıraya uyduğuna güvenilmesi (sonuç sırası, durma ve önceki çıktı denetimleri kalktı).

Sıra çağrısında sürüm ve özet isteğe bağlı (benim seçimim): doğrulayıcı onları kullanmaz; 100 adayın planı sürüm ve sha256 ile 64 KB'yi aşıyordu, yürütücü planları onlarsız gönderir.

`cnf_mi` bütün formül `True` ise CNF der (Onur, 16 Ara 13:18: "Saysın"). `False` ve içinde sabit geçen formüller CNF sayılmaz (benim seçimim: yalnız sorduğum kadarı).

`alt_diziler` aynı alt diziyi bir kez verir; dizide tekrar eden öğe varsa 2^n'den az liste çıkar (Onur, 16 Ara 13:00: "boş ve tekrar eden parçayı gereksiz yere ekleme"; 14:16: "Yaz ve koştur"). İlk görülenin kalması benim seçimim.

Kaldırılanlar (Onur'un sözünden gelmiyordu): zincir anahtarı, hedef ve örnek anahtarı, `sorgu` ve `kesildi` girdileri, karar ve neden alanları, plan derinliği 6 sınırı, vektör derinliği 64 sınırı, `atamalar` ve `alt_diziler` için 16 sınırı, tekrarlı zincirin (cnf(cnf(x))) elenmesi.

## Koordinat (TASLAK, karar Onur'un)

8 karakter (karakter j = bit j): 0-3 paketin kümedeki sırası; 4-5 çıktı alanının sırası (4 ile kalan); 6 son adım mı; 7 girdisinde başka kümeden adım var mı.

## Kapsam kimlikleri

### Girdi sınıfları

- `sira-cagrisi`: adayların denenme sırası döner; aday yoksa boş.
- `zincir-cagrisi`: tek zincirin sonucu denetlenir.
- `secim-vektorde`: sıra 10 vektörün seçim yönergesinden gelir, yer toplamıyla birleşir.
- `ilkede-yanlis`: ilkede yanlış duran zincir atlanmaz, sırada kalır.
- `ilkeden-silinir`: ilkedeki koordinat çalışıp doğru puanı yanlışı geçince yanlış ilkeden silinir.

### Sınırlar

- `cagri`: iki çağrı biçimi karışamaz; zincir çağrısında `aday` ve `sonuc` birlikte gelir; değilse INVALID_INPUT.

### Bilinen uç durumlar

- `ozellik-kurali`: başka sırada ya da kısmi ama vektörü sağlayan sonuç doğrudur.
- `surum-b`: kalan zincir yazılmaz (iz ve hafıza boş); `yazilan` alanı INVALID_INPUT.
- `calisma-hatasi`: çalıştırma hatası iz bırakmaz.
- `baslangic-ornekte`, `hafiza-bicimi`, `ornek-zorunlu`, `vektor-bicimi`: belgelenmiş alan kuralları; INVALID_INPUT.

## Kurallar

- Her kümenin hafızası ayrıdır, merkez yoktur, kümeler birbirinin hafızasını okumaz.
- Ağırlık: vektörü sağlayan zincirin adım koordinatlarına 11 eklenir. Sürüm-b'de sağlamayan zincir yazılmaz. Hiçbir şey silinmez.
- İlke: yalnız yanlışı tutar. Doğru > yanlış ise yanlış ilkeden silinir; yanlış >= doğru ise kalır. İlkedeki adım atlanmaz. Sürüm-b'de ilkeye yeni yanlış girmez; girdiyle gelen ilke yalnız küçülebilir. Bu, "Deneyerek yanlış kaydedilir" kuralıyla çatışır.
- Paket çağrılmaz; çalıştırma ve durma yürütücünündür.

## Hata davranışı

| Çıkış | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı, `{"ok":true,"result":…}` |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | UTF-8/JSON bozuk, BOM, yinelenen anahtar veya desteklenmeyen sayı. |
| 2 | `INVALID_INPUT` | Kök nesne, şema veya belgelenmiş alan kuralı sağlanmadı. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı veya yanıt 65.536 baytı aşacaktı. |

## Geçerli çağrı örneği (test vektörü `uc-model-kismi`)

```sh
printf '%s' '{"aday":{"adim_sayisi":2,"plan":{"adim":{"cikti_alani":"model","girdiler":{"ifade":{"adim":{"cikti_alani":"sonuc","girdiler":{"ifade":{"baslangic":"ifade"}},"manifest_sha256":"d19ab1e9b659dbce66717032eb0e3e347251deb79d61e36ca4415b14f3122491","paket":"cnf-donusumu","surum":"0.1.0"}}},"manifest_sha256":"6d893d1e2dd4173c87ea01ba49b1824f905b7de2e39a75fabeebf8717a8397eb","paket":"dpll-sat","surum":"0.1.0"}}},"ornek":{"girdi":{"ifade":"A | B"},"vektor":{"secim":["esle","a",["adaylar"],["al",["ad","a"],"sira"]],"yonerge":["olsun","f",["formul",["girdi","ifade"]],["eger",["veya",["esit",["deger"],null],["esit",["deger"],false]],["degil",["herhangi","a",["atamalar",["degiskenler",["ad","f"]]],["hesapla",["ad","f"],["ad","a"]]]],["ve",["esit",["tur",["deger"]],"nesne"],["hepsi","v",["degerler",["deger"]],["esit",["tur",["ad","v"]],"bool"]],["hepsi","a",["atamalar",["cikar",["degiskenler",["ad","f"]],["anahtarlar",["deger"]]]],["hesapla",["ad","f"],["birlestir_nesne",["deger"],["ad","a"]]]]]]]}},"sonuc":{"deger":{"A":true},"durum":"cikti"}}' | python -B tool/main.py; echo "çıkış: $?"
```

Beklenen stdout (çıkış 0):

```json
{"ok":true,"result":{"durum":"gecti","hafiza":{"mantik/normal-bicim":{"agirlik":{"00000000":[11,0]},"ilke":[]},"mantik/onerme-cikarimi":{"agirlik":{"00000011":[11,0]},"ilke":[]}},"iz":[{"koordinat":"00000000","kume":"mantik/normal-bicim","sonuc":"dogru"},{"koordinat":"00000011","kume":"mantik/onerme-cikarimi","sonuc":"dogru"}]}}
```

## Geçersiz çağrı örneği (test vektörü `gecersiz-eksik-ornek`)

```sh
printf '%s' '{"adaylar":[{"adim_sayisi":1,"plan":{"adim":{"cikti_alani":"alt_diziler","girdiler":{"dizi":{"baslangic":"dizi"}},"manifest_sha256":"67983eb7c7cfa06d6946e6659539587fef97c0b467f754d8df560d32f015ceca","paket":"alt-dizi-uretimi","surum":"0.1.0"}}}]}' | python -B tool/main.py; echo "çıkış: $?"
```

Beklenen stdout (çıkış 2):

```json
{"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."},"ok":false}
```
