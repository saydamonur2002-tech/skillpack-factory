# Skillpack Eşleştirici (Koordinatör), Skillpack 3.0.0'a uyumlu tasarım

## 1. Mimari: standart bölmeyi zorunlu kılıyor

§3 bir function paketinin başka Skillpack çağırmasını ve iş akışı yorumlamasını yasaklar.
Bu yüzden "koordinatör" iki parçadan oluşur. İkisi de hiçbir işi kendisi yapmaz:

| Parça | Ne | Standarttaki yeri |
|---|---|---|
| `skillpack-eslestirici` | **Function paketi.** Tek görevi: arşivdeki etiketlere bakarak aday zincirleri listelemek. Paket çağırmaz. Arşiv ve sözlük `assets/` altındadır ve SHA-256 ile bağlıdır (§6). | §1–§9 |
| `yurutucu.py` | **Akış yürütücüsü.** Eşleştiriciyi ve zincir adımlarını Skill Runner ile çağırır, örneklerle doğrular. Hatadan sonra sonraki adımı çalıştırmaz. BİLMİYORUM kapısı buradadır. | §10 |
| `runner/skill_runner.py` | Skill Runner komutu `run <name> <version> <sha256>`. İnce sarmalayıcıdır: yetkiyi (katalog kararı) denetler, işi deponun Runner'ına ve kafesine (`chain/skillchain/runner.py`, `kafes.py`) devreder. | §5.3, §6 |
| `fabrika/uret.py` | Üretim hattı ve doğrulayıcı: paket üretir, deterministik ZIP yapar, SP01–SP09 kapılarını işletir, katalog ve arşivi kurar. | §7–§9 |
| `fabrika/yalitim.py` | Kafesle ölçülen kapılar: SP04 ölçümü, SP05–SP07 koşuları ve §7.4 Runner uyumluluk fikstürleri. | §6, §7.2, §7.4 |

```
istek ──► yürütücü ──Runner──► skillpack-eslestirici ──► aday planlar (sürüm+SHA sabit)
              │
              └─ her aday, her örnek: adımlar ──Runner──► function paketleri
                 └─ doğrulama ─► durma testi ─► zincir eseri (zincirler/*.json) | BİLMİYORUM
```

## 2. Arşiv kaydı (`arsiv.jsonl`, tek dosya)

```json
{"kimlik":"liste-permutasyon@1.0.0","girdi":{"liste":26},"cikti":{"permutasyonlar":22},
 "islev":"Listenin bütün permütasyonlarını üretir","islev_etiketi":437,
 "kume":"metin_araclari/kombinatorik",
 "kanit":{"karar":"TECHNICALLY_ACCEPTED","on_test":"PASS","truth_level":"bagimsiz"},
 "ozet":"a1d61a2e…"}
```

| Görev alanı | Standarttaki karşılığı |
|---|---|
| kimlik | `name@version`. §2 ve §10 gereği sürüm kimliğin parçasıdır; **seçim ölçütü değildir.** |
| girdi etiketi | Girdi şemasındaki alan → etiket. Sıra bilgisi, alan adı bağlamasıyla taşınır. |
| çıktı etiketi (çok) | `result` nesnesinin alanları → etiket. Planda `cikti_alani` olarak seçilir. |
| işlev tanımı | Kayda özel işlev metni ve işlev etiketi (asal çarpımı). |
| küme | `uygulama/konu` |
| kanıt | Denetim kararı (§8), geliştirme ön testi ve `truth_level` |
| program özeti | Deterministik ZIP'in SHA-256 değeri (§2, §9.1) |

**Kod çoğaltılmaz:** `liste-sirala` iki kümede iki ayrı işlev kaydıdır, ama katalogda tek bir ZIP'e, aynı özete bağlanır.

## 3. Etiketler: elle yönetilen sözlük (`sozluk.json`)

İlkel özellikler asal sayılardır, etiket bunların çarpımıdır. **Eşleşme kuralı:** `istenen | sağlanan`.
Örneğin `kelime_listesi = liste·metin_ogesi = 26`, `sirali_kelime_listesi = 182` ve 26 | 182.
Tür bilgisi de özellik olarak kodlanır. Bu sayede `liste-sirala` (metin listesi ister), `liste_listesi`
(22) ile eşleşmez. Takma adlar ("ifade" → metin) etiketi alan adından değil, anlamdan verir.

## 4. Benzersizlik

Arşiv kurulurken `(küme, işlev_etiketi)` yinelenirse kayıt alınmaz. Gerekçe
`raporlar/arsiv-reddedilen.json` dosyasına yazılır. Eşleştirici de savunma amacıyla aynı kuralı uygular.

## 5. Yol bulma (eşleştirici)

İstenen çıktıdan geriye doğru arar. Hedefin en seyrek asalının indeksinden başlar, adayları
bölünebilirlikle eler. Girdi alanlarının kartezyen çarpımıyla dallanır. Derinlik ve 20.000 düğüm tavanı
vardır. Adaylar `(adım sayısı, planın JCS metni)` sırasıyla dizilir, yani belirlenimcidir (§6).
`kabul` parametresi iki değer alır:
- `yayin`: yalnızca `RELEASE_READY` kayıtlar.
- `gelistirme`: kararı `BLOCKED`, `TECHNICALLY_ACCEPTED` veya `RELEASE_READY` olan ve ön testi geçen kayıtlar. `REJECTED` paket arşive hiç girmez.

## 6. Doğrulama ve §10 zincir kuralları

- Her adım Skill Runner ile çağrılır. `result` yalnızca çıkış kodu 0 ve başarı gövdesi birlikte gelirse kullanılır.
- Hata, eksik başlangıç verisi veya eksik çıktı alanı olursa zincir **durur**.
- Seçilen zincire **durma testi** uygulanır: başlangıç verisi geçersiz (`null`) verilir. İlk adım hata vermeli ve başka hiçbir adım çağrılmamalıdır.
- Aynı paket aynı girdiyle tekrar çağrılırsa sonuç önbellekten alınır. §6 belirlenimciliği bunu meşru kılar. Durma testinde önbellek kapalıdır.

## 7. BİLMİYORUM kapısı

Şu durumlarda sistem cevap vermez, BİLMİYORUM der:
- Örnek verilmemişse.
- Eşleştirici çağrılamıyorsa (örneğin yayın modunda Runner reddederse).
- Zincir yoksa.
- Hiçbir zincir doğrulamayı geçmiyorsa.
- En kısa uzunlukta birden fazla zincir geçiyorsa.
- Durma testi başarısızsa.

## 8. Uyum durumu: dürüst döküm

| Kapı | Durum | Kanıt |
|---|---|---|
| SP01 Künye/anatomi | PASS | Ek A şeması, JCS dosyaları, zorunlu yollar, ZIP yapısı, Agent Skills doğrulaması (skills-ref 0.1.1), asılı bağlantılar, vektör kapsamı, ECMA desen denetimi |
| SP02 Köken | PASS | `original`. Sembol tanımlı ve `main()` içinde çağrılıyor (AST ile) |
| SP03 Lisans/bütünlük | PASS | MIT birinci taraf, test ortamı bileşenleri `environment` kapsamında, özet envanteri, kişisel veri taraması |
| SP04 Yalıtım | PASS (kök + cgroup varsa) | Deponun kafesinde 19 zararsız denetim (ağ, dosya sistemi, kullanıcı, yetki, seccomp/no_new_privs…), 4 kaynak denetimi (duvar saati, işlemci, bellek ve süreç sınırı; son ikisi cgroup olaylarından gözetmence doğrulanır) ve ağ ad alanı boşken `--no-index --require-hashes` kurulum |
| SP05 CLI ve görev | PASS (tarih-bul FAIL) | Adayın pytest'i kafeste; her vektör gerçek Runner'dan bayt bayt; `setprofile` iziyle sembolün yürütüldüğü; `truth_level` gerçek eşleşmelerden yeniden hesaplanır |
| SP06 Belirlenimcilik | PASS | Ayrı işçilerde aynı bayt; ters anahtar sırası, başka geçici yol, `TZ`, `LC_ALL`, `PYTHONHASHSEED` varyasyonu |
| SP07 Runner | PASS | Gerçek Runner çağrısı = doğrudan çağrı (bayt), şema dışı istekte işçi açılmaz; §7.4 takımı (aşağıda) |
| SP08 Yeniden üretim | PASS | İki ayrı dizinde üretilen ZIP'lerin SHA-256 değerleri aynı; CI'da iki koşu da aynı |
| SP09 Usta/imza | **BLOCKED** | Usta onayı ve Ed25519 imzası yok. Fabrika kendi adına onay veremez (§9.2) |

Sonuç: altı paket ve eşleştirici `TECHNICALLY_ACCEPTED`, `tarih-bul` `REJECTED`. Hiçbiri
`RELEASE_READY` değil, çünkü SP09 bir insan kararıdır. **Yayın modunda sistem hâlâ hiçbir şey
çalıştırmaz ve BİLMİYORUM der** (Senaryo 0). Demo, açıkça etiketlenmiş aday modunda çalışır.

Kök yetkisi, cgroup veya çevrimdışı wheel deposu yoksa SP04 **BLOCKED** olur ve aday kod
kafese alınmaz. Ölçümde tutmayan bir denetim de FAIL değil BLOCKED yazılır: ortamın kusuru paketin
kusuru değildir. Aynı mantıkla Runner'ın §7.4 kanıtı yoksa SP07 BLOCKED olur.

`tarih-bul` kasıtlı olarak bir saplamadır (stub). Statik kapılar onu yakalayamadı; SP05 yakaladı
(pytest kaldı, `tipik-aralik` vektörü farklı, `truth_level` iddiası tutmadı). Bu yüzden katalogda
`REJECTED` olarak durur (Runner aday modunda bile reddeder) ve arşive girmez.
Ders şu: saplamayı statik denetim değil, bağımsız vektör yakalar.

### §7.4 Runner uyumluluk takımı (`fabrika/yalitim.py`)

Fabrika koşusu başına bir kez ölçülür ve her paketin SP07 kanıtına eklenir.

| Durum | Gözlenen |
|---|---|
| İki farklı şemalı paket (metin-ayir, liste-say), geçerli girdi | çıkış 0, işçi tam +1, doğrudan çağrıyla aynı bayt |
| Bozuk JSON / şema dışı / 65.537 bayt | `INVALID_JSON` / `INVALID_INPUT` / `INPUT_TOO_LARGE`, çıkış 2, işçi +0 |
| Uyuyan paket | `TIMEOUT`, 3 (`wall_timeout`) |
| Bellek yiyen / çatallanan paket | `RESOURCE_LIMIT`, 3 (`memory_limit` / `process_limit`, cgroup olayı) |
| Şemaya uymayan çıktı / fazla stdout / çıkış kodu uyuşmazlığı | `INTERNAL_ERROR`, 3 (neden etiketiyle) |
| Paketin kendisinin uydurduğu `RESOURCE_LIMIT` | `INTERNAL_ERROR`, 3: gözetmen doğrulamadıysa kabul edilmez |
| Eksik paket, eksik sürüm / yanlış özet | `PACKAGE_NOT_FOUND` / `PACKAGE_REJECTED`, 4, işçi +0 |
| Yayın modunda yetkisiz paket | `PACKAGE_REJECTED`, 4, işçi açılmaz |
| Künyedekinden farklı Python sürümü | `RUNNER_UNAVAILABLE`, 4, işçi açılmaz |

## 9. Standartta bulunan çelişki

§5.2, stdout'un RFC 8785 JCS olmasını ister. JCS anahtarları sözlük sırasına dizer ve hata
yanıtını `{"error":…,"ok":false}` olarak üretir. §5.1 ise hata dalının üst düzey anahtarlarının
"sırasıyla `ok,error`" olmasını ister. İkisi aynı anda sağlanamaz. Uygulama JCS'yi izler,
çünkü bayt düzeyinde test edilen kural odur.
Öneri: §5.1'deki "sırasıyla" ifadesi "yalnız şu anahtarlar" olarak düzeltilmeli.

## 10. Açık eleştiriler

1. **Doğrulama, örnekler kadar iyidir** (Senaryo 2). `"a b" → 2` örneğiyle sistem kelime sayısını seçer.
   En kısa benzersiz zincir o olduğu için bilmiyorum demez. Çözüm önerisi: geçen bütün zincirleri
   kullanıcıdan alınan ek girdilerle karşılaştırmak. Bu iş yeni işlev yazmayı gerektirmez.
2. **`truth_level: bagimsiz` iddiası zayıf bir bağımsızlık.** Beklenen değerleri ben elle yazdım,
   kodu da ben yazdım. Standart "elle hesaplanmış sonuç" kabul ediyor, ama gerçek bağımsızlık için
   başka bir kişinin hesabı gerekir.
3. **Arşiv eşleştiricinin içinde varlık dosyası olarak duruyor** (§6 gereği). Her arşiv güncellemesi
   yeni bir eşleştirici sürümü, yeni denetim ve yeni onay demek. Yüz bin pakette bu bir operasyon yükü.
4. **Ölçek.** Kaba kuvvet arama yerine APE'deki SAT tabanlı ya da SyPet'teki Petri ağı tabanlı aday üretimi gerekir.
5. **Runner artık deponun Runner'ıdır**, ama iki bulgu var:
   - `NAME_RE`, `SEMVER_RE`, `SHA_RE` `.match` ve `$` ile yazılmış; `"liste-say\n"` üçünü de geçer.
     Sarmalayıcı `fullmatch` ile önce süzdüğü için bu yoldan zarar yok, ama `chain/` içinde düzeltilmeli.
   - Katalogda olmayan bir sürüm, var olan başka bir sürümün özetiyle istenirse Runner `PACKAGE_REJECTED`
     verir. §5 tablosunun harfi "ad ve sürüm yok" için `PACKAGE_NOT_FOUND` der; §7.4 "ilgili NOT_FOUND
     veya REJECTED" dediği için kapıyı düşürmedim, kanıtta not olarak duruyor.
6. **SP04'ün ölçtüğü şey bu makinedir, paket değil.** Aynı paket kök yetkisi olmayan bir makinede
   BLOCKED kalır. Karar, ölçüldüğü ortama bağlıdır; rapordaki `environment` alanı bunu söyler.

## 11. Desen anlamı (ECMA-262) düzeltmesi

İlk sürüm `pattern` denetimini Python `re.search` ile yapıyordu. Bu yüzden `"metin_araclari\n"`,
`^[a-z0-9_]+$` desenini geçiyordu. §5.1 Draft 2020-12, yani ECMA-262 anlamı ister: `$` yalnızca dizenin
sonunda eşleşir. Aynı hata depodaki `chain/` uygunluk düzeltmesinde de bulunmuştu. Şimdiki durum:
- Paketlerin girdi katmanı kendi küçük çevirisini (`ecma()`) taşır; doğrulayıcı ve Runner deponun
  `chain/skillchain/sozlesme.py` çevirisini (`Dogrulayici`, `desenleri_denetle`) kullanır.
- ECMA ile Python'un farklı yorumladığı `.`, `\s`, `\S`, `\b` ve `\B` ögeleri SP01'de reddediliyor.
- Eşleştiriciye bu durum için bir gerileme vektörü eklendi (`gecersiz-sondaki-lf`).

## 12. Sürekli tümleştirme

`.github/workflows/koordinator.yml` yalnızca `claude/koordinator-*` dallarında çalışır. Adımları:
- Ortamları `gereksinimler/*.txt` dosyalarından `--require-hashes` ile kurar.
- Test ortamı wheel'lerini indirir (SP04 bunları ağsız ad alanında kurar).
- Fabrikayı `sudo` ile iki kez çalıştırır (kafes kök ister); ZIP özetleri aynı olmalıdır.
- Kapı sonuçlarını ve SP04 kanıtını günlüğe döker; koordinatör testlerini ve demoyu çalıştırır.
- Raporları artefakt olarak yükler.

SP09 (onay) bu iş akışında da BLOCKED kalır.

## Çalıştırma

```sh
python3 -m venv .ortam && .ortam/bin/pip install --no-deps --require-hashes -r gereksinimler/test-ortami.txt
python3 -m venv .dogrulayici && .dogrulayici/bin/pip install --no-deps --require-hashes -r gereksinimler/dogrulayici.txt
.ortam/bin/pip download --no-deps --require-hashes -r gereksinimler/test-ortami.txt -d /tmp/wheels
# kök olarak (kafes: ad alanları + cgroup)
SKILLPACK_WHEELS=/tmp/wheels .dogrulayici/bin/python fabrika/uret.py   # paketler, katalog, arşiv, raporlar
.dogrulayici/bin/python -m pytest -q testler
python3 demo.py                                                        # 7 senaryo
```
