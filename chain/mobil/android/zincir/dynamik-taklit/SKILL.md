---
name: dynamik-taklit-skillpack
description: Dynamik taklit. LLM'lerin kural ve hesapla yaptığı 15 işi (selam, kendini tanıtma, yüzde, üs, karekök, en büyük/küçük, ortalama, medyan, yüzde değişim, kesir, standart sapma, işlem önceliği, birim dönüşümü, denklem, tic-tac-toe) ayrı skillpack'lerle yapar; bağlayıcı paket.json. Leibniz eşleştirme katmanı (cümle → komut/DUR/beceri, MASSIVE konu ve alt başlık) 17. parçadır. Her parça İngilizce suali kuralla okur, üretir, bağımsız doğrular, emin değilse B (bilmiyorum) der. Model ve sinir ağı yok; işlemcide çalışan C programları, belirlenimli. Kök-ilke paketini parça olarak içine alır (yerinde, kopya yok).
---

# Dynamik taklit

Üst pakettir: kök-ilke (kök, ilke, sanal-transistor), 15 kural parçası ve leibniz, toplam 17 parça yan yana durur, her birinin ayrı girişi vardır, aralarında
mesaj yoktur (`gonderir` boş). Her parça kendi klasöründe kendi `SKILL.md`, `paket.json`, `calistir.sh` ve
C kaynağıyla tam bir skillpack'tir. Kök-ilke yerinde kalır (`../skillpack-kok-ilke`); bu paket onun dosyalarına yazmaz. Akış kök (X şeması) ile aynı: üret → doğrula → kapı; cevap
`K <bicim> = <sonuc>` ya da `B <neden>`.

## Parçalar

| Klasör | İş |
|---|---|
| `../skillpack-kok-ilke/` | Kök-ilke 0.7, olduğu gibi: kök (X şeması), ilke, sanal-transistor; kendi `paket.json`'u ve `calistir.sh`'iyle |
| `selam/` | Selam ve hal hatır, usta onaylı kayıt (`hafiza/selam.txt`) |
| `kendini-tanit/` | "Sen nesin, seni kim yaptı", usta onaylı kayıt (`hafiza/kendini-tanit.txt`) |
| `yuzde/` | X percent of Y |
| `us/` | a üssü b |
| `karekok/` | Tam kareyse kök, değilse B |
| `en-buyuk-kucuk/` | Listeden en büyük ya da en küçük |
| `ortalama/` | Aritmetik ortalama |
| `medyan/` | Medyan |
| `yuzde-degisim/` | Eskiden yeniye yüzde değişim |
| `kesir/` | Kesirle dört işlem |
| `standart-sapma/` | Varyans ve standart sapma |
| `islem-onceligi/` | Dört işlem, üs, parantez |
| `birim-donusum/` | Uzunluk, kütle, hacim, sıcaklık |
| `denklem/` | Doğrusal ve ikinci derece denklem |
| `xox/` | Tic-tac-toe, tam arama |
| `leibniz/` | Leibniz eşleştirme katmanı 0.5 (yanlışlar ret kaydına): cümle → komut / DUR / çekirdek becerisi / `-`; MASSIVE cümlesi → konu ya da alt başlık (varsayılan küme adı; yalın açıkça; küme adı + rol kapalı kural, yalnız ölçüm). Kendi `SKILL.md`'si. Usta 2026-12-12 onayladı. |
| `denetim/denetle.py` | Bağımsız denetleyici: sualleri ve beklenen cevabı Python Fraction ile üretir, karşılaştırır. |
| `sonuc/` | Ham çıktılar: `test/<parça>/` ve `llm-isleri/`. |
| `paket.json` | Bağlayıcı. |
| `calistir.sh` | Çalıştırıcı. |

## Kullanım

```bash
CIKTI=/tmp/dt sh calistir.sh derle
echo "What is 7 plus 8 times 2?" | CIKTI=/tmp/dt sh calistir.sh en islem-onceligi
CIKTI=/tmp/dt sh calistir.sh test denklem
CIKTI=/tmp/dt sh calistir.sh kok-ilke muhur
CIKTI=/tmp/dt sh calistir.sh leibniz test/massive/en-US.test.konu.tsv konu-test en-US      # kip yok: ad
CIKTI=/tmp/dt sh calistir.sh hepsi          # 36 komut birlikte başlar: 1-8 kök-ilke, 9-23 15 test, 24-36 leibniz
python3 denetim/denetle.py karsilastir sonuc/test/denklem/sualler.txt sonuc/test/denklem/beklenen.txt /tmp/dt/hepsi/22.txt
```

`hepsi` 36 ayrı süreci birlikte başlatır; her sürecin içi sıralıdır ve aynı anda çalışan süreç sayısı çekirdek
sayısıyla sınırlıdır. `CIKTI` proje klasörünün dışında olmalıdır. Kök-ilke'nin `kok-test`'i kökün kendi `kok/cikti/`
klasörüne yazar; bu yüzden kök-ilke'nin kendi kuralı gibi onu bir kopyadan çalıştırmak için `KOK_ILKE=<kopya>` verilir.

## Tutulan sonuç

0.5, 2026-12-12, `CIKTI=/tmp/dt05 KOK_ILKE=/tmp/ki_03 sh calistir.sh hepsi`, 4 çekirdek: 36 süreç, 9,57 s gerçek zaman.
0.4 ile: 31 çıktı bayt bayt aynı; 8 yalnız süre satırları; 26, 29, 32, 35 (varsayılan kip, test bölümü) ret kaydı yüzünden
farklı: değişen satırlar kayıttaki cümleler ve toplam satırı, yanlış 0. Ham: `sonuc/hepsi_0.5/`.

0.4, 2026-12-12, `CIKTI=/tmp/dt04 KOK_ILKE=/tmp/ki_03 sh calistir.sh hepsi`, 4 çekirdek: 36 süreç, 10,61 s gerçek zaman
(kullanıcı 13,34 s). 36 çıktının 35'i 0.3 ile bayt bayt aynı; 8 (transistor-olc) yalnız süre, hız ve RSS satırlarında farklı.
26, 29, 32, 35 artık kipsiz (varsayılan ad) satırlar; 27, 30, 33, 36 kapalı rol kuralının ölçümü. Ham: `sonuc/hepsi_0.4/`.

0.3, 2026-12-12, `CIKTI=/tmp/dt03 KOK_ILKE=/tmp/ki_03 sh calistir.sh hepsi` (`/tmp/ki_03` kök-ilke'nin kopyası), 4 çekirdek:
36 süreç, 9,97 s gerçek zaman (kullanıcı 12,79 s). 1-7 ve 9-23, 0.2'nin çıktılarıyla bayt bayt aynı; 8 (transistor-olc) yalnız
süre, hız ve RSS satırlarında farklı, özet ve fark satırları aynı. 24-36 leibniz: 24 = 41 satır (38/41, DUR 7/7, yanlış komut 0);
25-36 MASSIVE test bölümü (tr-TR, en-US × konu, alt başlık × yalın, ad, ad+rol), leibniz'in tek başına çalıştırmadaki
çıktılarıyla bayt bayt aynı. Ham: `sonuc/hepsi_0.3/1..36.txt`.

0.2, 2026-12-12, `CIKTI=/tmp/dt02 KOK_ILKE=/tmp/ki_sonra sh calistir.sh hepsi`, 4 çekirdek: 23 süreç, 9,02 s (gerçek zaman;
kök-ilke 0.7'nin kendi `hepsi`'si aynı makinede 9,08 s). 1-7 kök-ilke'nin kendi `hepsi` çıktısıyla bayt bayt aynı (MUHUR SAGLAM,
özetler 294fc778691269ca ve 346088d8929d6530); 8 (transistor-olc) yalnızca süre satırlarında farklı, çıkış özetleri
10af8122200220db ve f66060aa348de8bc, 0 fark. 9-23, 0.1'in çıktılarıyla bayt bayt aynı. Ham: `sonuc/hepsi_0.2/1..23.txt`.

0.1:
2026-12-12, `CIKTI=/tmp/dt sh calistir.sh hepsi`, 4 çekirdek: 15 süreç, 6.657 sual, 1,23 s (gerçek zaman).
15 çıktının hepsi tek tek çalıştırmadaki çıktılarla bayt bayt aynı. Denetleyiciyle: 5.889 K doğru, yanlış K 0,
768 B (hepsi B olmalıydı). Ham: `sonuc/hepsi/1..15.txt`. llm-isleri'nin 115 suali: 23 K (yalnız kökle önce 4).

## Sınırlar

- Parçalar birbirinin cevabını kullanmaz; bir sual hangi parçaya gideceğini kendisi seçmez, giriş parça adıyla verilir.
- selam ve kendini-tanit kayıtlarındaki cevapları asistan yazdı; usta onayı bekliyor. Kayda yalnızca usta yazar.
- Kök-ilke, kök ve bayt.c'ye bu paket yazmaz; kök-ilke kendi klasöründe yerinde durur.
- 15 kural parçası kök-ilke'nin parçalarıyla konuşmaz; kök-ilke de onlarınkini kullanmaz. Leibniz de kimseyle konuşmaz; cümleyi bir parçaya yönlendirmez, yalnızca eşleştirmeyi yazar.

## Sürüm notları

- 0.1 (2026-12-12): 15 parça (daha önce `kural-skillpackleri` adıyla kurulmuştu) "Dynamik taklit" adıyla ayrı paket oldu; bağlayıcı `paket.json`, çalıştırıcı ve `hepsi` eklendi. Onay: bekliyor.
- 0.2 (2026-12-12): usta "2" dedi: Dynamik taklit üst paket, kök-ilke onun parçası. `paket.json`'a kök-ilke parça olarak (yerinde) eklendi, `tek_giris`'e kök-ilke'nin 8 işi eklendi (23 komut). `calistir.sh`'a `kok-ilke` komutu eklendi. Kök-ilke'nin dosyaları değişmedi. Onay: bekliyor.
- 0.3 (2026-12-12): usta "onayla ve bağla" dedi: leibniz 0.3 (onaylı) 17. parça olarak bağlandı. `paket.json`'a parça satırı ve `tek_giris`'e 13 leibniz komutu (36 komut); `calistir.sh`'a `leibniz <dosya> <komut> ...`. Kök-ilke, kök ve bayt.c'ye dokunulmadı.
- 0.4 (2026-12-12): usta "rol kapalı kalsın": leibniz 0.4, varsayılan kip küme adı. `tek_giris`'te leibniz satırları kipsiz (ad), `yalin` ve `ad+rol`; 4 `ad+rol` satırı `kapali_kural_olcumu` altında etiketli. Komut sayısı ve sırası aynı (36).
- 0.5 (2026-12-12): leibniz 0.5, ret kaydı (yalnız yanlışlar, gerçek etiketle, hafızada kalıcı). `hepsi` komutları aynı; `hepsi` yalnız test çalıştırır, ret yazmaz.
