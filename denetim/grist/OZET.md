# Bağımsız denetim özeti: grist-* paketleri, SKILLPACK_STANDARDI v3.0.0 §8 (SP01–SP09)

Denetlenen dal: `claude/adoring-babbage-t5q5z7`. Ölçüt: `SKILLPACK_STANDARDI-v3.0.0.md` (sha256 `3aefb4418a9559e1da536aa5a6fc26aa003c0beb048dd3da8953e831b015a3d3`; üreten daldaki ve `main`deki kopya bayt bayt aynı).

Ortam: Linux 6.18.44-fc-v5705 x86_64; Ubuntu 24.04.5 LTS; CPython 3.12.14 (python.org Python-3.12.14.tgz sha256 6c6df908d2c3fd24e6d76869e92542abd0f33aec9dfc18df8875f89660286d43; bu makinede kaynaktan derlendi). Runner: skillchain.runner (uygulama kendi sürüm numarasını bildirmiyor; kimlik: skillpack-factory main @ 51de297084385f06539ac3acdff49ad9db761a39, runner.py sha256 efae6a366a59188e8d0e6e518d9c925618d2a67294ca64d308c344c8f6049b6d). Agent Skills doğrulayıcısı: skills-ref 0.1.1 (PyPI skills_ref-0.1.1-py3-none-any.whl sha256 d35db5bb8de71ae301daf5ca9cb71f8a555e8c6f83a6d40e46a5bc09f8f461b5).


## Kapsam içi: grist-sum 0.3.0 + 394007a6 commit'indeki 30 matematik paketi (31 paket)

| Kapı | PASS | FAIL | BLOCKED |
|---|---|---|---|
| SP01 | 31 | 0 | 0 |
| SP02 | 31 | 0 | 0 |
| SP03 | 31 | 0 | 0 |
| SP04 | 31 | 0 | 0 |
| SP05 | 31 | 0 | 0 |
| SP06 | 31 | 0 | 0 |
| SP07 | 0 | 0 | 31 |
| SP08 | 31 | 0 | 0 |
| SP09 | 0 | 0 | 31 |

Aday kararı (§8 karar tablosu): {'BLOCKED': 31}. RELEASE_READY yazılan paket yok.

Koşulan iş: 179 vektör gerçek CLI'de (her biri iki ayrı süreçte), 527 JSON çağrı/hata testi, 116 vektörde gerçek upstream sembolü çağrısı, 179 gerçek Runner alt süreç çağrısı. Alt kontroller: {'PASS': 1705, 'SKIP': 62, 'BLOCKED': 31}.

| Paket | ZIP SHA-256 | Karar | SP01 | SP02 | SP03 | SP04 | SP05 | SP06 | SP07 | SP08 | SP09 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| grist-abs-0.1.0 | `f33118e9036044c6…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-acosh-0.1.0 | `1982a8e41e667fdf…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-ceiling-0.1.0 | `a993bdef009ab87b…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-combin-0.1.0 | `ba314bdcd6f8b4e6…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-even-0.1.0 | `1f9ded52d5eae6b9…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-fact-0.1.0 | `43a3e45862353c8e…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-factdouble-0.1.0 | `4968f81838e682b0…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-floor-0.1.0 | `8f59a2d1608753d4…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-gcd-0.1.0 | `12f4961827b27d29…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-int-0.1.0 | `908b5684128ae6c9…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-lcm-0.1.0 | `26c772cfd1a124d1…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-log-0.1.0 | `037c12718f02874b…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-log10-0.1.0 | `da5206cef266608f…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-mod-0.1.0 | `4289228f7361f9e9…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-mround-0.1.0 | `6a594005eecd0d39…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-multinomial-0.1.0 | `c80bcd1084b6f567…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-num-0.1.0 | `f051e1ecf7697340…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-odd-0.1.0 | `040741534fa3647f…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-power-0.1.0 | `193ca23ca7a43ee2…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-product-0.1.0 | `be042f389dbd86b6…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-quotient-0.1.0 | `501acc860582871a…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-round-0.1.0 | `31a19a75a764d975…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-rounddown-0.1.0 | `b7f516f60b25b2ef…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-roundup-0.1.0 | `b8cc96a3b28ad06a…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-seriessum-0.1.0 | `82a1641133baaa0d…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-sign-0.1.0 | `6dba8c7d56329ee1…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-sqrt-0.1.0 | `41e5775dc364df61…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-sum-0.3.0 | `77324a2033322319…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-sumproduct-0.1.0 | `5c5db1883fa1235b…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-tanh-0.1.0 | `b166de0f4be256c1…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-trunc-0.1.0 | `95e64d755e7eea0a…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |

## Ek: a6e6e7c9 commit'iyle dala sonradan gelen 47 paket (stats, logical, text, info)

| Kapı | PASS | FAIL | BLOCKED |
|---|---|---|---|
| SP01 | 47 | 0 | 0 |
| SP02 | 47 | 0 | 0 |
| SP03 | 47 | 0 | 0 |
| SP04 | 47 | 0 | 0 |
| SP05 | 47 | 0 | 0 |
| SP06 | 47 | 0 | 0 |
| SP07 | 0 | 0 | 47 |
| SP08 | 47 | 0 | 0 |
| SP09 | 0 | 0 | 47 |

Aday kararı (§8 karar tablosu): {'BLOCKED': 47}. RELEASE_READY yazılan paket yok.

Koşulan iş: 349 vektör gerçek CLI'de (her biri iki ayrı süreçte), 795 JSON çağrı/hata testi, 257 vektörde gerçek upstream sembolü çağrısı, 349 gerçek Runner alt süreç çağrısı. Alt kontroller: {'PASS': 2585, 'SKIP': 94, 'BLOCKED': 47}.

| Paket | ZIP SHA-256 | Karar | SP01 | SP02 | SP03 | SP04 | SP05 | SP06 | SP07 | SP08 | SP09 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| grist-and-0.1.0 | `1acf9d9fab383ec0…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-average-0.1.0 | `c62e77ad9b60487c…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-averagea-0.1.0 | `8fc77c88cb3e7a3a…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-char-0.1.0 | `9c65c240d68bd4fb…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-code-0.1.0 | `317b135ad991e0d0…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-concat-0.1.0 | `ddc1c66763ff3ff8…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-concatenate-0.1.0 | `c2103b0836f8812d…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-count-0.1.0 | `3a65391730295f6f…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-counta-0.1.0 | `9825041f2677716e…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-dollar-0.1.0 | `b1ff7c0eab59e042…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-exact-0.1.0 | `79d4f91c9e9949a0…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-false-0.1.0 | `69e4bb032b47937c…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-find-0.1.0 | `49ec5bc95050f3e9…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-fixed-0.1.0 | `3cbe01a9331cf8d0…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-if-0.1.0 | `280b2b2bed0a61bd…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-isemail-0.1.0 | `0733314996ac8142…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-iserr-0.1.0 | `f1865bf0c2ed5afe…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-islogical-0.1.0 | `ca249aca8b7b2b77…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-isna-0.1.0 | `e55b1c69fcbca588…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-isnumber-0.1.0 | `7028e5dd0a866e5e…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-isurl-0.1.0 | `e34d9f16e1ab63c7…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-left-0.1.0 | `28a70bcc72774654…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-len-0.1.0 | `3c38c0a656e912f8…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-lower-0.1.0 | `e4905e7994a9f11b…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-maxa-0.1.0 | `8e4e1a0c1dfe2fca…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-median-0.1.0 | `5dd43cdd2870fc06…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-mid-0.1.0 | `4fbd84f853d08789…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-mina-0.1.0 | `c4b930eb09472eac…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-not-0.1.0 | `542845ce28653181…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-or-0.1.0 | `aafaed79e0495cc2…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-proper-0.1.0 | `c77ac78fbf6e1a77…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-regexextract-0.1.0 | `1375af7c3ac44b5d…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-regexmatch-0.1.0 | `5be49fa13b13e997…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-regexreplace-0.1.0 | `f67d7e3d1ff83e0d…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-replace-0.1.0 | `3adc7983681e1cc3…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-rept-0.1.0 | `fb7a5e2f93e4f2e8…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-right-0.1.0 | `b683612ac7ebed69…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-search-0.1.0 | `c9b0bdba4f08e183…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-stdev-0.1.0 | `deaad5cb13ac85da…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-stdeva-0.1.0 | `fb3c24ea13ef44b3…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-stdevp-0.1.0 | `3926d37b531c9159…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-stdevpa-0.1.0 | `09e20433a3f051f9…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-substitute-0.1.0 | `80f4e9917fa83326…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-tasteme-0.1.0 | `de158be2a83b9ad5…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-trim-0.1.0 | `375896735ec5436e…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-true-0.1.0 | `2acaf8e2fdf23daf…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |
| grist-upper-0.1.0 | `a4bd9944cd6afed6…` | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS | BLOCKED | PASS | BLOCKED |

## SP07 neden BLOCKED (78 paketin hepsinde aynı neden, paket kaynaklı değil)

SP07'nin PASS kanıtı iki parçadır (§8): (a) adayın gerçek Runner çağrısı §7.2'yi geçer, (b) kullanılan Runner sürümünün §7.4 uyumluluk kanıtı doğrulanır.

- (a) her pakette geçti: bütün vektörler `python -m skillchain.runner run <ad> <sürüm> <arşiv-sha256>` komutuyla gerçek alt süreçte koştu; geçerli vektörlerde çıkış 0, yanıt baytları doğrudan paket çağrısıyla aynı, işçi bir kez başladı; şema dışı isteklerde `INVALID_INPUT`, çıkış 2, işçi açılmadı.
- (b) tamamlanamadı: §7.4 tablosundaki "kullanım yetkisi olmayan paket → `PACKAGE_REJECTED`, çıkış 4" satırı ölçülemiyor. Depodaki Runner'da (`chain/skillchain/runner.py`, main @ 51de2970) yayın kaydı / aday kaydı ayrımı yok; tek katalog dizinine konan her paket çalıştırılıyor. Matrisin geri kalan 33 ölçümü geçti (`kanit/ortak/runner-7.4.json`).

Bu yüzden SP07 `BLOCKED` (eksik ortam), aday kararı da karar tablosu gereği `BLOCKED`. Düzeltme paketlerde değil, Runner'da.

## Kapı kanıtını bozmayan gözlemler (karar ustaya ait)

Kapı durumu yalnız §8 tablosundaki "PASS için gerekli kanıt"a göre verildi. Aşağıdakiler standardın başka maddelerine dokunuyor; denetçi bunları FAIL saymadı, ama yazıyor. Sayılar: 31'lik grup / 47'lik grup.

| Kapı | Gözlem | 31 | 47 |
|---|---|---|---|
| SP05 | §7.1 `upstream` vektörünün "özgün commit'teki sembolün ayrı süreçte doğrudan çağrısından" elde edilmesini ister. Paketlerdeki `references/upstream-oracle.py` sembolü çağırmıyor; beklenenleri kaynak dosyadaki açıklama (docstring) örneklerinden okuyor. Denetçi gerçek sembolü kendisi çağırdı; bütün vektörler tuttu. | 31 | 47 |
| SP05 | Belgelenen "işlev ValueError verirse `INVALID_INPUT`" yolu için pakette vektör yok (geçersiz vektörlerin hepsi şema düzeyinde). §7.2.5'teki "paketin kendi alan kuralı gerçek işçide sınanır" alt kontrolü bu yüzden SKIP kaldı. | 31 | 47 |
| SP05 | Girdi şeması işlevin kabul etmediği türü (ör. sayı bekleyen işlevde metin) kabul ediyor; o girdide yanıt `INTERNAL_ERROR`, çıkış 3. SKILL.md bunu belgeliyor, ama §5.1 "tür kuralları şemada ifade edilir" ile birlikte okunmalı. | 21 | 10 |
| SP03 | `tool/main.py` içinde tarihli bir kişi talimatı alıntısı var (`usta, 25 Aralık 2026: "…"`). §4.5 "kullanıcı verisi" ve §9.1 "zaman damgası paket içeriğine alınamaz" açısından bakılmalı. Metin sabit; yeniden üretim aynı özeti veriyor. | 31 | 47 |
| SP01 | `tool/` dışında doğrudan çalıştırılabilir iki dosya var: `references/upstream-oracle.py` ve `vendor/fastjsonschema/__main__.py`. §1 "pakette ikinci bir çağrı arayüzü bulunamaz" açısından bakılmalı. | 31 | 47 |
| SP03 | Değiştirilmemiş üçüncü taraf dosyalarında e-posta deseni var (fastjsonschema AUTHORS, upstream kaynak). Hak sahibi atıfları; kişisel veri sayılmadı. | 31 | 47 |
| SP03 | `grist-isemail` ve `grist-isurl`: belge ve vektörlerde e-posta adresleri var; hepsi kaynak dosyadaki örnek sabitleriyle harfi harfine aynı, upstream test verisi sayıldı. | 0 | 2 |
| SP06 | Tek alanlı girdide anahtar sırası değiştirilemez; o varyasyon yalnız boşluk/biçim farkını sınadı. | 13 | 18 |

Ayrıca kapı dışı iki not: (1) çalışma zamanında kullanılan `fastjsonschema` ve `rfc8785`, `runtime.dependencies` içinde değil; `vendor/` altında açık kaynak dosyaları olarak taşınıyor ve `license.components` ile `files_sha256` içinde kayıtlı. §2 `vendor/`yi "bağımlılık arşivleri" diye tanımlıyor; bu kullanımın standarda uyup uymadığı metinden kesin çıkmıyor. Dosyaların baytları PyPI dağıtımı ve NOTICE'taki git commit'leriyle aynı. (2) `fastjsonschema` Draft 2020-12 üretecine sahip değil; `$schema` 2020-12 olan şemada Draft 2019-09 üretecini seçiyor. Bu şemalarda ölçülen bütün girdilerde Runner'ın Draft 2020-12 doğrulamasıyla aynı sonucu verdi.

## Ne yapıldı, ne yapılmadı

- Fabrikanın hakemi (`fabrika/hat.py`) kullanılmadı, üreticinin koşu çıktıları okunup kanıt sayılmadı. Paketler değiştirilmedi.
- Köken: grist-core `feea36f8…` commit'i GitHub'dan bağımsız çekildi; kaynak dosya baytları, lisans ve NOTICE metinleri oradan karşılaştırıldı. Pakete kopyalanan işlev tanımları o commit'teki metinle karşılaştırıldı. `vendor/` dosyaları PyPI dağıtımları ve NOTICE'taki git commit'leriyle karşılaştırıldı.
- Ortam: Python 3.12.14 python.org kaynak arşivinden bu makinede derlendi; kilitteki 5 test dağıtımı PyPI'den indirilip özetleri künyeyle karşılaştırıldı ve `--no-index` ile kuruldu.
- Aday kodun bütün koşuları Runner'ın kendi kafesinde yapıldı (ağsız, salt okunur, uid 65534, künye sınırları). Yalıtım önce aday kod yüklenmeden ölçüldü: Runner ölçümü 19/19 ve denetçinin kontrol programları.
- SP08: üretici (`fabrika/uret.py` 0.2.0) iki ayrı dizinde, farklı saat dilimi, yerel ayar ve hash tohumuyla çalıştırıldı; iki ZIP ve katalogdaki ZIP aynı özeti verdi. 31'lik grup 394007a6, 47'lik grup a6e6e7c9 ağacından üretildi.
- SP09 yapılmadı: imza, anahtar, usta ya da bölge onayı üretilmedi; hepsi `BLOCKED`.
- Yapılamayan: §7.4'ün "kullanım yetkisi olmayan paket" satırı (yukarıda). §7.2.5'in "uygulamayla dağıtılan paket" cümlesi uygulanamaz (SKIP, gerekçeli).
- Denetçinin kendi betiği geliştirme sırasında üç kez yanlış FAIL verdi (NOTICE atfında noktalama farkı, yorum satırını kapsayan satır aralığı, modül düzeyi sabit ve kaynaktaki örnek e-postalar). Üçü de betikte düzeltildi ve bütün paketler son betikle baştan koşturuldu. Betiğin kalabildiği, üç bozulmuş kopyayla ayrıca sınandı (beklenen değeri değişmiş vektör → SP05 FAIL; değişmiş işlev gövdesi → SP02 FAIL; özeti tutmayan dosya → SP03 FAIL).
- Kapsam: `grist-sum` 0.1.0 ve 0.2.0 denetlenmedi (eski sürümler).

## Dosyalar

- `raporlar/<ad>-<sürüm>.validation.json`: §8.1 raporu, paket başına bir tane (78).
- `kanit/<ad>-<sürüm>/SP01.json … SP09.json`: kapı başına alt kontroller ve ham ölçümler.
- `kanit/ortak/`: ortam kimliği, yalıtım ölçümü, Runner §7.4 matrisi, iki koşunun ham çıktısı.
- `araclar/`: denetçinin betikleri. Betikler makineye özgü yollar bekler (`/opt/sp-audit` altında derlenmiş Python ve sanal ortamlar); başka makinede önce ortam kurulmalıdır.
