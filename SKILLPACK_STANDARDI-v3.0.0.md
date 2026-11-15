# Skillpack üretim standardı

| Alan | Değer |
| --- | --- |
| Standart sürümü | `3.0.0` |
| Profil | `function` |
| Durum | Yürürlükte |
| Tarih | 13 Kasım 2026 |
| Normatif künye | `manifest.json` |

## 1. Kapsam ve normatif dil

Bir Skillpack, **tek bir işi yapan**, açık bir girdi sözleşmesinden belirli bir sonuç üreten, yerel ve ağsız çalıştırılabilen bir programın dağıtım birimidir. Program, kullanım yönergesi, kaynak ve lisans kanıtı, şemalar ve çalıştırılabilir testler aynı paket kimliğini taşır. Model aracı seçebilir ve sonucu açıklayabilir. İşlevi yürütme, girdi doğrulama, sonuç üretme ve hata yönetimi koda aittir.

**ZORUNLU** şart karşılanmadığında ilgili kabul kapısı geçilemez. **YASAK** davranış bir uygunsuzluktur. **İSTEĞE BAĞLI** özellik sunulduğunda kendi şartları uygulanır. Numaralı denetim kimlikleri ve kod bloklarındaki normatif sözleşmeler doğrulayıcının girişidir. Örnekler açıkça örnek olarak işaretlenmiştir.

Bu sürüm Linux üzerinde Python 3 ile çalışan işlev paketlerini kapsar. Paketin çağrı arayüzü UTF-8 JSON stdin/stdout’tur. JSON Schema iş verisinin sözleşmesini, **Evrensel Beceri Çalıştırıcısı (Skill Runner)** doğrulama ve çağrı kurallarını belirler. Uygulamalar ve akışlar, bu profile uyan bütün paketleri aynı Skill Runner üzerinden çağırır. Pakette ikinci bir çağrı arayüzü veya ağ dinleyicisi bulunamaz. Kod yürütmeyen akış paketleri ve paketler arası zincirler kendi sürümleriyle tanımlanır. Bir zincirde kullanılan her işlev paketi bu standarda ayrı ayrı uygun olmalıdır.

## 2. Paket anatomisi ve kimlik

Arşiv adı `<name>-<version>.zip`, tek üst dizini `<name>/` olmalıdır. Künye, kod, şema ve kanıt yolları bu dizine göre çözülür. Skill Runner paket dışında kurulan ortak bileşendir ve her paket kendi kopyasını taşıyamaz. `name` 1–64 karakterdir ve `^[a-z0-9]+(?:-[a-z0-9]+)*$` ile eşleşir. Arşiv kökü, `manifest.json.name` ve `SKILL.md` ön bilgisindeki ad aynı olmalıdır. Bir `name@version` tek bir ZIP SHA-256 değerine karşılık gelmelidir. Yayımlanmış bir kimliğin içeriği değişirse yeni paket sürümü gerekir.

| Yol | Durum ve içerik |
| --- | --- |
| `manifest.json` | ZORUNLU. Kimlik, kaynak bağlantısı, lisans, çalışma ortamı, doğruluk düzeyi ve SHA-256 envanteri. |
| `SKILL.md` | ZORUNLU. Agent Skills ön bilgisi ve çalıştırılabilir kullanım örnekleri. |
| `tool/main.py` | ZORUNLU. Tek CLI giriş noktası. İşlev ve özel yardımcıları `tool/` altında bulunabilir. |
| `schema/input.schema.json` | ZORUNLU. stdin üzerinden verilen işlev girdisinin şeması. |
| `schema/output.schema.json` | ZORUNLU. stdout üzerinden verilen JSON yanıtının tamamının şeması. |
| `tests/vectors.json` | ZORUNLU. Sabit vektörler, beklenen yanıtlar ve bunların kökeni. |
| `tests/test_contract.py` | ZORUNLU. Vektörleri gerçek CLI üzerinde çalıştıran pytest giriş dosyası. Ek test dosyaları taşınabilir. |
| `SOURCE.md` | ZORUNLU. Çalışan sembol, kaynak eşlemesi, değişiklikler ve referans davranışın nasıl üretildiği. |
| `LICENSE`, `NOTICE` | ZORUNLU. Birinci taraf lisansı, üçüncü taraf kapsamı ve gereken atıflar. |
| `licenses/` | Koşullu. Üçüncü taraf bileşen varsa doğrulanmış tam lisans ve varsa kaynak bildirim kopyaları burada bulunur. |
| `TEACHING.md` | ZORUNLU. Uygulanan iş kuralları, sınırlar, vektör kimliğiyle bağlı örnekler ve usta kaydına konu olan kural sürümü. |
| `references/upstream/` | Koşullu. Kaynaktan alınan veya uyarlanan işlevin değişmemiş kaynak kanıtı. |
| `assets/` | İSTEĞE BAĞLI. Sabit veri ve test örnekleri. İşlev veya örnek gerektiriyorsa içerik ve lisans kaydı zorunludur. |
| `vendor/` | İSTEĞE BAĞLI. Çevrimdışı kurulum için izinli ve özeti sabitlenmiş bağımlılık arşivleri. |

Arşiv yolları `/` ile ayrılmış göreli ASCII bileşenlerden oluşur. Her bileşen `^[A-Za-z0-9_][A-Za-z0-9._-]*$` ile eşleşmeli ve noktayla bitmemelidir. Aynı dosya adı, büyük/küçük harf duyarsız çakışma, dosya/dizin çakışması, bağlantı ve özel dosya reddedilir. Kaynak depo yolu farklı bir yazım gerektiriyorsa özgün yol künye içinde saklanır ve paket yolu ayrı kaydedilir. Belgelerde ve betiklerde başvurulan yerel dosyalar aynı arşivde mevcut olmalıdır. Kardeş paket, üretim makinesine özgü mutlak yol, kullanıcı dizini veya ortam değişkeninden gelen örtük veri yolu kullanımı yasaktır.

`SKILL.md`, güvenli YAML ayrıştırıcısıyla okunabilen `---` sınırları içindeki ön bilgiyle başlar. Yinelenen anahtarlar reddedilir. `name` ve 1–1024 karakterlik, tek satırda tırnaklanmış `description` zorunludur. Açıklama hem görevi hem hangi durumda seçileceğini söyler. Gövde görevi, giriş/çıkış şeması bağlantılarını, birimleri, önkoşulları, sınırları, hata davranışını ve en az bir geçerli ve bir geçersiz çağrı örneğini içerir. Geçerli örnek paketin içindeki bir test vektörüyle eşleşir. Kılavuz, örneğin stdin’e nasıl verileceğini ve çıkış kodunun nasıl okunacağını gösterir. Son arşivden çıkarılan gerçek kök dizin, sabitlenmiş Agent Skills referans doğrulayıcısından geçmelidir. [Agent Skills belirtimi](https://agentskills.io/specification)

## 3. Künye ve işlev sınırı

Ek A, künye şemasıdır. Bütün alanlar şemaya ve bu bölümdeki çapraz kontrollere uymalıdır. `version`, `producer_version` ve `validator_version` başında gereksiz sıfır bulunmayan `major.minor.patch` biçimindedir. Künye, şemalar ve vektörler UTF-8 JSON dosyalarıdır. Üretici bunları JCS gösterimine tek LF ekleyerek yazar. Çift anahtar, BOM, geçersiz Unicode, sonlu olmayan sayı ve birbirinden ayrı birden çok JSON değeri reddedilir.

- `implementation.kind` için `upstream_direct` gerçek upstream giriş noktasını, `upstream_adapted` değiştirilmiş kodu veya portu, `original` özgün uygulamayı belirtir. `implementation.path` mevcut bir `tool/` dosyasını, `symbol` o dosyada tanımlanan ve her çağrıda yürütülen tek işlev girişini gösterir. Kaynaklı türlerde bu giriş, `source` kaydında tanımlanan gerçek upstream sembolüne veya kayıtlı uyarlamasına bağlanır. İlk iki türde `source` nesnesi, özgün işlevde `source: null` zorunludur. Özgün işlev de `SOURCE.md` içinde görev tanımını, doğruluk referansını ve kullanılan üçüncü taraf bileşenleri kaydeder.
- `runtime` kesin Python sürümünü, hedef Linux mimarisini ve çalışma zamanı ile test bağımlılıklarının geçişli kilidini içerir. Python paket bağımlılıkları sürüm ve dağıtım SHA-256 değeriyle sabitlenmelidir. Adayın pytest testlerini çalıştırmak için pytest kilit kaydında bulunmalıdır. Bir hedef ve bağımlılık adı için tek dağıtım seçilir. Hem yürütme hem test için gerekli olan bağımlılık `runtime` kapsamında bir kez yazılır. Paket kendi sanal ortamı veya eşdeğer izolasyonla çalışır. Doğrulama, bildirilen sürüm ve özetleri sağlanmış çevrimdışı ortamda yapılır. Aday doğrulamasında Skill Runner uygulamasının adı ve kesin sürümü denetim raporuna yazılır. Paketler birbirlerinin Python ortamına bağımlı olamaz. `path: null` olan bağımlılık önceden sağlanan çevrimdışı depodan gelir. Paket içinden yükleniyorsa `vendor/` yolu ile envanter özeti eşleşmelidir. Ağ üzerinden eksik bağımlılık tamamlama ve bildirilmemiş çalışma zamanı veya veri kullanımı yasaktır.
- `input_partitions` desteklenen ayrık girdi sınıflarını, `boundaries` ilan edilen sınırları, `known_edge_cases` bilinen kaynak veya alan tuzaklarını kimlikle listeler. Bir kimlik yalnız tek listede bulunabilir. Her kimliğin anlamı ve karşılık gelen giriş kuralı `SKILL.md` içinde yazılır. Koşul uygulanmıyorsa ilgili liste boştur ve gerekçe `SKILL.md` içinde belirtilir.
- `denetim` üretici sürümünü ve doğrulayıcı sürümünü sabitler. Koşu tarihi, test sonucu ve arşiv SHA-256 değeri dış denetim raporuna yazılır. `usta_onayi` pakette `pending` değerini taşır. Güncel usta ve bölge onayları paket özetiyle bağlı dış kayıtlardan okunur. `bolge` hedef ülke/bölge kodlarının sıralı listesidir. Boş liste, bölgesel onay gerektirmeyen genel yayın başvurusudur.
- `files_sha256`, `manifest.json` dışında paketteki **her normal dosyayı** bir kez kapsar. Her değer ilgili dosyanın ham baytlarından hesaplanan 64 haneli küçük harfli SHA-256 özetidir. Kaynak kanıtı, lisans metinleri, vektörler, şemalar ve isteğe bağlı varlıklar bu kurala dahildir. Liste dışında kalan veya özeti uyuşmayan dosya reddedilir. Künye dahil arşivin tamamı yayın imzasıyla bağlanır.

Girdi sınıfı ve kural kimlikleri künye dizilerinde ASCII sırasıyla yazılır. Bağımlılıklar ada, lisans bileşenleri kimliğe, kaynak dosya kayıtları paket yoluna göre sıralanır.

Bir işlev, tek cümleyle tarif edilen **tek görev** ve tek çağrı noktası sunmalıdır. İç yardımcılar ve algoritma içi adımlar kullanılabilir. Bir `action`, `command` veya `mode` alanıyla bağımsız işler arasında seçim yapmak, paketin içinde başka bir Skillpack çağırmak, bir iş akışını yorumlamak ve başarısız bağlamada ilk bulunan sembole düşmek yasaktır. Aynı dönüşümün belgelenmiş parametreleri ve ayarları kullanılabilir. Örneğin bir tarih dönüşümünde takvim sistemini parametreyle seçmek aynı iştir. Dönüştürme, filtreleme ve rapor üretme üç ayrı iştir.

Üretici, kaynak dosyasını ve tam sembol adını iş tanımından açıkça almalı, bağlamayı statik olarak kontrol etmeli ve yürütülen örneklerde gerçek sembole erişildiğini test etmelidir. Stub, yankı, önceden hazırlanmış başarı cevabı, çalışma yolunda etkin test taklidi veya sembol bulunamayınca özgün kodla sessiz ikame reddedilir.

## 4. Köken ve lisans

1. Dış kaynak için depo adresi, tam ve değişmez Git commit kimliği, depo içi dosya yolu ve tam sembol adı zorunludur. Etiket ve dal izlenebilirlik amacıyla `SOURCE.md` dosyasına eklenebilir. Depo adresi kimlik bilgisi içermeyen kanonik HTTPS adresidir. Depo içi yollar göreli olmalı ve kök dışına çıkmamalıdır. Fabrika, sabit commit’in ağaç içeriğini depo nesnelerinden veya aynı commit’e bağlı bağımsız kaynak kopyasından okur. Kirli çalışma dizini, hareketli dalın güncel içeriği veya paketin kendi kopyası tek başına kanıt olamaz.
2. `source.files` bağlanan sembolün tanımlandığı dosyayı ve alınan, port edilen veya çalışma için gerekli olan ilgili upstream dosyalarını kapsar. `role` değerleri `code`, `data`, `test`, `license`, `notice` olabilir. Her kayıt upstream yolu, paket yolu ve özgün baytların SHA-256 değerini taşır. Her iki yol kendi alanında benzersiz olmalıdır. `entry_path` tam olarak bir `code` kaydının `upstream_path` değeriyle eşleşir. Kod/veri/test kanıtı `references/upstream/`, lisans ve bildirim kanıtı `licenses/` altında saklanır. Her kanıtın özeti, commit’ten bağımsız olarak okunan baytlarla ve `files_sha256` ile eşleşmelidir. Kaynak kanıtı üzerinde biçimlendirme veya satır sonu dönüşümü yasaktır.
3. `upstream_direct` için gerçek kaynak çalışma yolunda kullanılmalıdır. Sabit dağıtım paketi kullanılıyorsa dağıtım sürümü ve SHA-256 değeriyle kaynak commit’i arasındaki doğrulanabilir bağ `SOURCE.md` içinde gösterilir. `upstream_adapted` için özgün kanıt ve çalışan uyarlama ayrı yollarda tutulur. `SOURCE.md` kaynak ve hedef dosya/simge eşlemesini, değişiklikleri ve kapsamı kaydeder. Kaldırılan özellikler ve kasıtlı farklılıklar yayımlanan sözleşmede açıkça sınırlandırılır.
4. İzinli üçüncü taraf kaynak ve pakete alınan bileşen lisansları `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` ile sınırlıdır. Etkin lisans, sabit kaynak sürümündeki tam metin, ilgili dosya başlığı/SPDX bildirimi ve bileşene özgü lisans kaydı birlikte incelenerek seçilir. Tanımsız, çelişkili, doğrulanmamış veya liste dışı etkin lisans reddedilir. Çoklu lisans ifadesinde `OR` dalı açıkça seçilir ve gerekçelendirilir. Seçilen dalın ve uygulanabilir tüm `AND` bileşenlerinin şartları karşılanır. İzin listesinde tanımlanmamış lisans istisnası otomatik kabul edilmez. Lisans başlıkları ve SPDX kimlikleri gerçek metnin yerine geçemez. [SPDX lisans listesi](https://spdx.org/licenses/)
5. Birinci taraf özgün dosyalar MIT lisanslıdır ve paket yazarı `Skillpack contributors` olarak kaydedilir. `LICENSE` birinci taraf lisansının tam metnini ve üçüncü taraf lisanslarının bulunduğu yeri gösterir. `licenses/` ilgili lisans metinlerini ham biçimde taşır. `NOTICE` bileşen, hak sahibi bildirimi, lisans dosyası ve değişiklik kaydını bağlar. Apache-2.0 kapsamında dağıtılan değişmiş dosyalara değişiklik bildirimi eklenir ve ilgili upstream NOTICE atıfları korunur. Pakette üçüncü taraf malzeme bulunmuyorsa `NOTICE` bunu açıkça belirtir. Gerekli hak sahipliği adları ve kanonik depo adresleri korunur. Üreticiye ait kişisel hesap, makine yolu, kullanıcı verisi, kimlik bilgisi ve oturum bağlantısı yayımlanamaz. [Apache License 2.0, madde 4](https://www.apache.org/licenses/LICENSE-2.0)
6. `license.components` dağıtılan veya işlevi sağlayan her üçüncü taraf kaynak, veri ve bağımlılık bileşenini kapsar. `id` benzersizdir. `scope` işlevi ve pakete alınan malzemeyi kapsayan `skill` ile pakete katılmadan çevrimdışı sağlanan genel doğrulama ve yürütme altyapısını kapsayan `environment` değerlerinden biridir. `skill` kayıtlarında `paths` mevcut paket yollarını, `texts` mevcut tam lisans dosyalarını gösterir. Yalnız sabit bir dış dağıtımdan çalıştırılan, pakete ayrıca kopyalanmamış bileşende `paths` boş kalabilir. `environment` için `paths` ve `texts` boştur, kesin dağıtım ve lisans kanıtı denetim raporunda tutulur. Ortam bileşenleri için de etkin SPDX ifadesi ve kullanım yetkisi doğrulanır. Paket dışında kalan genel altyapıya kaynak/dağıtım izin listesi uygulanmaz. Ortam sınıfı, işlevin algoritmasını, verisini veya ZIP içine konulan bir bileşeni lisans kontrolünden çıkarmak için kullanılamaz. Depo kaynağının lisans kayıtları ilgili `skill` bileşenlerine bağlanır. Her `runtime.dependencies` öğesi tek bir `component_id` ile lisans kaydına bağlanır.

## 5. Çağrı sözleşmesi

### 5.1 Ortak şema ve değerler

Şemalar JSON Schema Draft 2020-12 kullanır. `input.schema.json` bir nesneyi tanımlar ve bildirilmeyen alanları reddeder. Zorunluluk, tür, aralık ve uzunluk kuralları şemada ifade edilir. Paket ve Skill Runner aynı dosyaları kullanır. Girdi ve çıktı dosyaları kökte `"$schema": "https://json-schema.org/draft/2020-12/schema"` bildirir ve doğrulayıcının yerel meta şema kaydıyla denetlenir. Birim, yuvarlama, saat dilimi, sayı hassasiyeti ve varsayılan değerler şema açıklamasında ve kılavuzda belirtilir. Runner şema doğrulaması sırasında girdiyi değiştiremez. Varsayılan değerler ve şemayla ifade edilemeyen alanlar arası kurallar paketin giriş katmanında uygulanır. `format` tek başına geçerlilik kuralı olarak kullanılamaz. Bu sürümde şema referansları aynı belgenin `#` parçalarıyla sınırlıdır. Şema yüklerken ağ erişimi yasaktır. [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)

`output.schema.json`, aşağıdaki iki kapalı nesnenin `oneOf` birleşimidir. Başarı dalındaki `result` şeması göreve özgüdür ve bir JSON değeri tanımlar. Hata dalı sabit sözleşmeye uyar. Hata metni 1–256 karakterdir. Her hata kodu için aşağıdaki tabloda verilen metin kullanılır. Kullanıcı değerleri, sistem yolları ve istisna izleri hata gövdesine eklenemez.

```json
{"ok":true,"result":{"milliseconds":1500}}
```

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

Örnekteki başarı alanı temsilidir. Ek B, iki yanıt dalının normatif şema şablonudur. Çıktı dallarının üst düzey anahtarları sırasıyla `ok,result` ve `ok,error` olmalıdır. `error` yalnız `code,message` anahtarlarını alır. `ok` değeri başarı dalında `true`, hata dalında `false` sabitidir.

### 5.2 Paket giriş noktası

Paket kökünden, bildirilen Python ile `python -B tool/main.py` çalıştırılır. Bir çağrı stdin’den EOF’a kadar **tek ham JSON nesnesi** okur. Gönderen, nesneyi yazdıktan sonra stdin’i kapatır. Yanıt sürecin stdout’u ve çıkış kodu birlikte okunarak değerlendirilir. İş alanları kök nesnede bulunur. `input` adlı bir iş alanı yalnız şema onu açıkça tanımlıyorsa kabul edilir. Limit, son satır sonu ve boşluklar dahil **65.536 bayt** UTF-8 girdidir. Okuyucu en fazla sınırın bir bayt fazlasını okumalıdır. stdout, yanıtın RFC 8785 JCS ile üretilen UTF-8 baytları ve tek LF karakteridir. stdout’a başka veri yazılamaz. Büyük tamsayılar ve kayıpsız ondalıklar gerektiğinde açık şemalı dizeler kullanılır. JSON sayıları en yakın ikili64 değere, tam ortada çift basamağa yuvarlama kuralıyla ayrıştırılır. Sonlu olmayan sonuçlar ve mutlak değeri 2⁵³−1’den büyük tamsayılar reddedilir. Sayı ve Unicode gösterimi için JCS kuralları uygulanır. Eşdeğer nesne anahtar sırası çağrı sonucunu değiştiremez. [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html)

| Çıkış kodu | `error.code` | `error.message` | Koşul |
| --- | --- | --- | --- |
| 0 | — | — | Geçerli başarı dalı. |
| 2 | `INPUT_TOO_LARGE` | Girdi boyut sınırını aştı. | Girdi bayt sınırını aştı. |
| 2 | `INVALID_JSON` | Girdi geçerli JSON değil. | UTF-8/JSON bozuk, BOM veya yinelenen anahtar var ya da JSON sayısı desteklenen aralıkta değil. |
| 2 | `INVALID_INPUT` | Girdi koşulları karşılanmadı. | Geçerli JSON, fakat kök nesne, girdi şeması veya işlevin belgelenmiş alan kuralı sağlanmadı. |
| 3 | `TIMEOUT` | Çağrı süresi doldu. | Gözetilen çağrı süre sınırını aştı. |
| 3 | `RESOURCE_LIMIT` | Çalışma kaynağı sınırı aşıldı. | Gözetmen bellek, süreç, çıktı veya diğer ilan edilmiş kaynak sınırının ihlalini doğruladı. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. | İşlev beklenmedik biçimde sonlandı veya çıkış protokolü ya da çıktı şeması bozuldu. |

Girdi hata önceliği tablodaki sırayı izler. Doğrudan süreç öldürülürse stdout ve çıkış kodu sözleşmesini çağıran gözetmen yukarıdaki son üç satıra göre tamamlar. Kaynak ihlali doğrulanmadan `RESOURCE_LIMIT` verilmez. Beklenen kod ve gövde birbiriyle uyuşmadığında çağrı başarı sayılmaz. Tanılama gerekirse stderr’de, kullanıcı argümanı veya sonuç gövdesi olmadan yazılır.

### 5.3 Evrensel Beceri Çalıştırıcısı (Skill Runner)

Skill Runner uygulamadan paket kimliğini ve ham JSON nesnesini alır. Paketlerin iş kuralları, birimleri ve alanları kendi şemalarında ve kodlarında tanımlanır. Runner içinde beceri adına göre özel dal, veri dönüşümü veya algoritma bulunamaz.

**Komut sözleşmesi**

```text
skill-runner run <name> <version> <archive-sha256>
```

Üç konumsal argüman zorunludur ve §2–§3’teki ad, sürüm ve SHA-256 kurallarına uyar. İş verisi stdin’den EOF’a kadar okunur. Çağıran taraf stdin’i kapatır ve stdout ile çıkış kodunu birlikte okur. Uygulama bu komutu argüman dizisiyle çağırır. İş girdisini komut satırı argümanına veya kabuk komutuna dönüştürmek yasaktır.

**Çağrı sırası**

1. **Paketi çöz.** Kimliği yerel katalogdan `name`, `version` ve `archive_sha256` tam eşleşmesiyle bul. Katalog, yükleyicinin doğruladığı ZIP’i ve ona ait salt okunur çalışma kopyasını aynı kimlikle bağlamalıdır. Girdi yolundan paket, kod, yorumlayıcı veya komut seçilemez. Uygulama çağrısında yalnız §9.2’ye göre geçerli yayın kaydı olan paket çalıştırılır. Otomasyon doğrulayıcısı, `SP01`–`SP04` sonrasında aynı yürütme yolunu ayrı ve yetkili aday kaydında kullanır. Aday kaydı uygulama komutuna açılamaz.
2. **Şemaları ve ortamı hazırla.** Desteklenen standart sürümünü, künye ile paket kimliğinin eşleşmesini ve kullanılacak kopyanın bütünlüğünü denetle. Künye ve şemaları paket kodu yüklemeden, ağsız olarak ayrıştır ve doğrula. İşçiye verilecek Python sürümünü, bağımlılıkları ve §6 yalıtımını doğrula. Şemalar yalnız doğrulanmış paket özetiyle ilişkilendirilerek önbelleğe alınabilir. Önbellek, güncel yayın yetkisi ve çalıştırılan dosyaların bütünlük denetimlerini atlayamaz.
3. **Girdiyi doğrula.** Önce §5.2 bayt sınırını, sonra UTF-8/JSON geçerliliğini ve `schema/input.schema.json` sözleşmesini denetle. Hata durumunda işçi başlatma. Kabul edilen isteğin özgün UTF-8 baytlarını işçiye ilet. Alan ekleme, tür dönüştürme veya hata sonrasında girdiyi değiştirip tekrar deneme.
4. **Tek işçi çalıştır.** Sabit komut `[python_yolu, "-B", "tool/main.py"]` ve çalışma dizini doğrulanmış paket köküdür. Yorumlayıcı, doğrulanmış çalışma ortamından seçilir. Kabuk çalıştırılmaz. Her istek için ayrı işçi açılır, stdin kapatılır ve §6 süre/kaynak sınırları uygulanır.
5. **Yanıtı doğrula.** Stdout’u sınır dahilinde oku, tek kanonik JSON yanıtını ve `schema/output.schema.json` uyumunu denetle. Çıkış kodu ve sabit hata metni §5.2 ile eşleşmelidir. İşçiden gelen `TIMEOUT` veya `RESOURCE_LIMIT` yalnız gözetmen aynı ihlali doğruladıysa kabul edilir. Geçerli yanıtı aynı baytlar ve aynı çıkış koduyla çağırana ilet. Uygulama yalnız başarı gövdesi ve kod `0` birlikte geldiğinde `result` değerini kullanır. Eksik, geçersiz veya fazladan stdout ile çıkış kodu uyuşmazlığı `INTERNAL_ERROR` olur. Doğrulanmış zaman aşımı ve kaynak ihlali sırasıyla `TIMEOUT` ve `RESOURCE_LIMIT` olarak önceliklidir.

**Runner hataları**

§5.2’deki çıkış kodları ve yanıtlar Skill Runner için de geçerlidir. Aşağıdaki hazırlık hataları yalnız Runner tarafından verilir. Hepsi çıkış kodu `4` ve aynı `{"ok":false,"error":{"code":"…","message":"…"}}` yapısını kullanır. Stdout kanonik UTF-8 JSON ve tek LF içerir.

| `error.code` | `error.message` | Koşul |
| --- | --- | --- |
| `RUNNER_USAGE` | Çalıştırıcı komutu geçersiz. | Komut ya da kimlik argümanı hatalı. |
| `PACKAGE_NOT_FOUND` | Beceri paketi bulunamadı. | Katalogda istenen ad ve sürüm yok. |
| `PACKAGE_REJECTED` | Beceri paketi doğrulanamadı. | Özet, bütünlük, şema, standart sürümü veya yayın kaydı denetimi başarısız. |
| `RUNNER_UNAVAILABLE` | Çalıştırma ortamı kullanılamıyor. | Katalog, çalışma ortamı, gerekli yalıtım veya gözetmen hazır değil. |

Kod `4` ile gelen yanıtlar paket çıktı şemasına verilmez. Bunlar Ek C’deki Runner hata şemasıyla doğrulanır. Hazırlık hatasında paket işçisi başlatılmaz. Paketin kendi stdout’unda Runner hata kodu üretmesi `INTERNAL_ERROR` sayılır. Çağrı günlükleri girdi, sonuç, kimlik bilgisi veya kullanıcı dosya yolu içeremez.

## 6. Deterministik davranış ve çalışma ortamı

Aynı sürüm, aynı desteklenen çalışma hedefi ve eşdeğer girdi, bağımsız süreçlerde aynı başarı sonucunu ya da aynı girdi hatasını bayt düzeyinde üretmelidir. Zaman aşımı ve altyapı arızaları operasyonel hata olarak raporlanır. Rastgelelik gerekiyorsa tohum ve algoritma sürümü sözleşmeyle sabitlenir. Gerçek zaman, saat dilimi, yerel ayar, dizin sıralaması, dış veri, donanım durumu ve ortam değişkeni örtük iş girdisi olamaz. İş için gereken değer açık girdiden ya da SHA-256 ile bağlanmış paket verisinden gelir. Sıralama, yuvarlama ve eşitlik bozma kuralları açıkça belirlenir.

Üretim ve doğrulama sırasında üçüncü taraf işlevi ve referans oracle ayrı, yetkisiz işletim sistemi süreçlerinde çalıştırılır. Çalışma ve test ortamı ağ erişimini kapatır, dosya sistemini paket ve sabitlenmiş çalışma zamanı için salt okunur görünümle sınırlar ve yalnız temiz geçici alana yazmaya izin verir. Ana makine dosyaları, kimlik bilgileri, ev dizini ve paylaşılan yazılabilir dizinler görünmemelidir. Kullanıcı ortamı devralınmaz. İşlev ağ, telemetri, çerez, dış süreçlere kaçış veya çağrılar arası kalıcı durum kullanamaz.

- Her beceri çağrısı için üst duvar saati sınırı **10.000 ms**’dir. Ölçüm, doğrulanmış girdinin işçi yürütme katmanına tesliminden sonuç doğrulamasına kadar süreç açılışı dahil yapılır. Gözetmen süre dolduğunda işçi süreç ağacını sonlandırır.
- Bellek, CPU, süreç sayısı ve çıktı sınırları künye `limits` alanında sayısal olarak ilan edilir ve süreç ağacına uygulanır. Yanıt limiti CLI’nin tek LF dahil stdout yanıtına uygulanır. Gözetmenin standart hata yanıtı da bu limite sığmalıdır.
- Yalıtımın gerçekten çalıştığı, üreticiden bağımsız doğrulayıcının zararsız kontrol programlarıyla ölçülür. Ağ veya dosya sistemi yalıtımı ya da kaynak gözetimi sağlanamazsa güvenilmeyen kod çalıştırılmaz ve ilgili denetim `BLOCKED` olur. Güvenilen test fixture’ı ile alınan sonuç gerçek dış kaynak koşusunun yerine geçemez.

## 7. Test ve doğruluk kanıtı

### 7.1 Vektörler

`tests/vectors.json` boş olmayan bir dizidir. Her öğe yalnız aşağıdaki alanları taşır. `id` benzersizdir. `covers` değerleri künye kapsam kimliklerine çözülür. Tam beklenen yanıt, çıktı şemasına ve `expected_exit` tablosuna uymalıdır.

| Alan | Tip ve kural |
| --- | --- |
| `id` | Kısa, boş olmayan benzersiz dize. |
| `case` | `typical`, `boundary`, `invalid` veya `edge`. |
| `covers` | Sıralı, benzersiz kapsam kimlikleri dizisi. `typical` en az bir `input_partitions`, `boundary` en az bir `boundaries`, `edge` en az bir `known_edge_cases` kimliği içerir. `invalid` için dizi boş olabilir. |
| `input` | Beceriye stdin üzerinden verilecek ham JSON nesnesi. `invalid` vektörü, belgelenmiş girdi hatası koşulu taşır. |
| `expected` | Başarı ya da hata zarfının tamamı. |
| `expected_exit` | Bu nesne vektörlerinde `0` veya `2`. `2` olan nesne vektörü `INVALID_INPUT` ya da `INPUT_TOO_LARGE` bekler. |
| `oracle` | `kind`, `reference` ve `sha256` alanları olan nesne. `kind`: `upstream`, `independent` veya `contract`. `reference` göreve özgü beklentiyi yeniden üretmeye yarayan, sabit sürüm veya commit ile konumu gösteren boş olmayan dizedir. `sha256` referans kanıtı dosyasının özetidir. Yalnız `contract` sınıfında, dosyaya dayanmayan sözleşme maddeleri için `null` olabilir. |

Beklenen yanıtlar beceri koşusundan önce sabitlenir. Referans dosyası paketteki özet envanterine veya doğrulayıcının erişebildiği dış kanıt kaydına çözülebilmelidir. Kanıt koşusunda dosyanın özeti tekrar hesaplanır. `upstream` vektörü, özgün commit’teki sembolün ayrı işçi süreçte doğrudan çağrısından elde edilir. `SOURCE.md` girdi eşlemesini, varsa temsile ilişkin sabit çıktı eşlemesini ve yeniden çalıştırma komutunu verir. `independent` vektörü bağımsız yayımlanmış test sabiti, eşdeğer ayrı uygulama veya kaynağı gösterilmiş elle hesaplanmış sonuç kullanır. Aynı çalışan algoritma ve aynı kütüphane bağımsız kanıt sayılmaz. `contract` vektörü örneğin eksik alan, yerel hata kodu veya zarf davranışı gibi yazılı bir sözleşme kuralına dayanır. Üretilen paketin çıktısının kendisinden beklenen sonuç üretmek yasaktır.

### 7.2 Asgari testler

1. **İşlev ve sınırlar.** Her girdi sınıfı için en az bir tipik vektör, ilan edilen her sınır için sınırdaki değer ve tanımlanabiliyorsa hemen dışındaki değer, her bilinen uç durum için bir vektör çalıştırılır. Eşdeğer birim ve veri biçimleri ayrı sınıflar olarak kapsanır. Birden çok kontrolü kapsayan vektörün ilişkisi `covers` ve test raporunda belirtilir.
2. **Geçersiz girdi.** Uygulanabildiği her durumda zorunlu alanın eksikliği, yanlış tip, fazla alan, aralık dışı değer ve alanlar arası kural ihlali sınanır. JSON çağrı testi ayrıca boş girdi, bozuk JSON/UTF-8, BOM, çift anahtar, kökü nesne olmayan değer, birden fazla belge, 65.536 ve 65.537 bayt ve çıkış kodu uyumunu sınar. Tam sınırdaki test, geçerli küçük girdiye JSON boşluğu eklenerek yapılabilir.
3. **Kaynak eşdeğerliği.** Doğrudan alınmış veya uyarlanmış beceride, upstream’e anlamlı biçimde iletilebilen her tipik, sınır ve uç durum vektörü için gerçek upstream kıyası çalıştırılır. İşlevin ilan ettiği kabul alanı içinde açıklanmayan fark teknik kabulü engeller. Protokole özgü retler sözleşmeyle doğrulanır. Özgün işlevde en az bir başarılı vektör bağımsız beklenen sonuca dayanır. Karşılaştırma ortak JSON değerleri için JCS bayt eşitliğidir. Sayısal çözünürlük gerekiyorsa sözleşmede sabitlenen dönüşüm iki tarafa da uygulanır. Gizli tolerans ve genel “çökmedi” kontrolü kabul edilmez.
4. **Tekrarlanabilirlik.** Bütün tipik vektörler ve en az bir geçersiz girdi iki temiz süreçte denenir. En az bir başarı girdisi değişik anahtar sırası, geçici çalışma yolu, saat dilimi/yerel ayar ve Python hash tohumu ile yeniden çalıştırılır. Aynı girdi sonuçlarının kanonik baytları karşılaştırılır.
5. **Gerçek Skill Runner çağrısı.** Aday, ortak Runner’ın yetkili aday kaydı üzerinden gerçek alt süreçte çalıştırılır. En az bir geçerli vektörde işçinin çağrıldığı, yanıt baytlarının doğrudan paket çağrısıyla eşleştiği ve çıkış kodunun `0` olduğu doğrulanır. Şema dışı bir istekte Runner `INVALID_INPUT` ve kod `2` döndürür. İşçi açılmaz. Paketin kendisinin uyguladığı bir alan kuralı varsa onun geçerli JSON ile ürettiği hata da gerçek işçi üzerinden sınanır. Uygulamayla dağıtılan pakette, uygulamanın aynı Runner arayüzünden en az bir başarı ve bir hata yanıtını doğru işlediği gösterilir. Runner sürümünün ayrıca §7.4 uyumluluk kanıtı bulunmalıdır.
6. **Taşınabilirlik ve gözetim.** Aday ZIP temiz bir yola çıkarılır, bildirilen ortam çevrimdışı hazırlanır ve paketteki kullanım örneği çalıştırılır. Ayrı zararsız kontrol programları, süre sonlandırmayı, ağ ve dosya sistemi yalıtımını, kaynak sınırı ile hata eşlemesini doğrular. Test sırasında paket dışında bildirilmeyen veri veya kod kullanılamaz.

### 7.3 `truth_level`

| Değer | Kanıt |
| --- | --- |
| `bagimsiz` | Her girdi sınıfı, ilan edilen her sınır, bilinen her uç durum ve bağımsız tanımı olan her hata sınıfı için eşleşen bağımsız vektör çalıştırılmıştır. |
| `kismi` | En az bir bağımsız vektör çalıştırılmış ve tüm bağımsız kıyaslar eşleşmiştir. Kapsanmayan sınıflar `SKILL.md` ve denetim raporunda belirtilir. |
| `sozlesme` | Bağımsız kıyas yoktur. Sözleşme ve uygulanabildiği yerde doğrudan upstream kıyası başarıyla doğrulanmıştır. |

Doğruluk düzeyini doğrulayıcı gerçek kıyaslardan türetir. Künye değeriyle uyuşmazlık veya zorunlu kıyasta tek bir fark bile ilgili denetimde `FAIL` sonucudur. Doğrudan upstream kıyası, bağımsız kıyas derecesi vermez. Kapsamı düşük bir doğruluk düzeyi, zorunlu testleri kaldırmaz.

### 7.4 Skill Runner uyumluluk testi

Her Runner sürümü, aynı kurulumda farklı girdi ve çıktı şemalarına sahip en az iki tek işlevli test paketiyle sınanır. Her ikisi de aynı komut sözleşmesinden ve işçiyi başlatan aynı yoldan geçmelidir. Aşağıdaki durumların her biri gerçek komut/alt süreç koşusu veya doğrulayıcının kontrolündeki örnek işçiyle ölçülür.

| Durum | Beklenen sonuç |
| --- | --- |
| İki farklı pakette geçerli girdi | İlgili işçi her çağrıda bir kez başlar. Her paketin girdi ve çıktı şemaları uygulanır. Sonuç doğrudan çağrının kanonik baytlarıyla eşleşir. |
| Bozuk JSON, şemaya uymayan girdi veya 65.536 baytı aşan istek | Sırasıyla `INVALID_JSON`, `INVALID_INPUT` veya `INPUT_TOO_LARGE`, çıkış `2`, işçi açılmaz. |
| Eksik paket, yanlış özet veya kullanım yetkisi olmayan paket | İlgili `PACKAGE_NOT_FOUND` veya `PACKAGE_REJECTED`, çıkış `4`, işçi açılmaz. |
| Geçersiz çıktı, fazla stdout verisi veya çıkış kodu uyuşmazlığı | `INTERNAL_ERROR`, çıkış `3`. |
| Doğrulanmış zaman aşımı veya kaynak ihlali | Sırasıyla `TIMEOUT` veya `RESOURCE_LIMIT`, çıkış `3`, işçi ve alt süreçleri sonlandırılır. |
| Yalıtım ya da çalışma ortamı eksikliği | `RUNNER_UNAVAILABLE`, çıkış `4`, işçi açılmaz. |

## 8. Doğrulama ve teknik kabul

Üretim hattı aşağıdaki sırayı uygulamalıdır. Betikler kaynak ve lisans incelemesini, test koşusunu, şema doğrulamasını, özetleri ve paketlemeyi yürütür. Modelden alınan açıklamalar veya önerilen bağlamalar girdi olarak kullanılabilir. Model beyanı kabul kanıtı olamaz. Aday paket hatası o adayı durdurur. Diğer bağımsız adayların kuyruğu işlenebilir. Otomatik onarım upstream kanıtını, lisans metnini veya bir hatayı gizlemek için beklenen sonucu değiştiremez. Değişen aday için etkilenen dosya özetleri yeniden oluşturulur ve kabul kapıları baştan çalıştırılır.

| Kimlik | Kapı | PASS için gerekli kanıt |
| --- | --- | --- |
| `SP01` | Künye, kimlik ve anatomi | Güvenli arşiv ön denetimi, Ek A doğrulaması, zorunlu yollar, tek çağrı giriş noktası, çapraz alanlar, yerel bağlantılar ve gerçek kökte Agent Skills doğrulaması. |
| `SP02` | Köken ve gerçek bağlama | Tam commit ve dosya baytları bağımsız kaynaktan doğrulanır. Seçilen tek görev ve sembol statik olarak doğrulanır. `original` için görev, çalışan sembol ve köken beyanı incelenir. |
| `SP03` | Lisans, bütünlük ve veri izi | İzin listesi, gerçek lisans metinleri, atıf ve değişiklik bildirimleri, bağımlılık kilidi, bütün dosya özetleri ve kişisel veri/kimlik bilgisi taraması doğrulanır. |
| `SP04` | Ortam, taşınabilirlik ve yalıtım | Sabitlenmiş ortam temiz çıkarımdan çevrimdışı kurulabilir. Ağ, dosya sistemi ve kaynak sınırı kontrolleri başarıyla yürütülür. |
| `SP05` | CLI ve görev doğruluğu | Doğrulayıcı adayın pytest dosyasını çalıştırır ve kendi denetim betiğiyle gerçek CLI üzerinden zorunlu vektörleri ve hata testlerini doğrular. Yürütülen sembolün kanıtı ve bağımsız ya da upstream referans koşusu kaydedilir. `truth_level` yeniden hesaplanır. |
| `SP06` | Belirlenimcilik | Temiz süreç ve ortam varyasyonlarında kanonik yanıt baytları eşleşir. |
| `SP07` | Evrensel Beceri Çalıştırıcısı | Adayın gerçek Runner çağrısı §7.2’yi geçer. Kullanılan Runner sürümüne ait §7.4 uyumluluk kanıtı doğrulanır. |
| `SP08` | Yeniden üretim | Aynı sabit girdi ve araçlarla iki bağımsız üretimin ZIP SHA-256 değerleri eşleşir. Test edilen ZIP özeti raporlanan özettir. |
| `SP09` | Usta, imza ve bölge | Aynı ZIP için geçerli usta onayı, yayın imzası ve beyan edilen bütün bölgeler için geçerli bölge kayıtları vardır. Yalnız genel yayın için bölge listesi boş olabilir. |

`SP01`–`SP03` geçmeden aday kodu çalıştırılmaz. `SP04` yalıtım kanıtını adayın veya upstream’in kodunu yüklemeden alır. Çalıştırmaya dayalı sonraki kapılar için `SP04` zorunludur. Başka bir kapıya bağımlı bir kontrolün önkoşulu sağlanmazsa `BLOCKED` ve önkoşul kimliği kaydedilir.

Kapı durumları `PASS`, `FAIL`, `BLOCKED` değerlerinden biridir. `PASS` ilgili kontrolün tamamlandığını ve kanıtlandığını belirtir. Çelişki, bozuk kanıt veya başarısız test `FAIL` olur. Eksik ortam, erişilemeyen dış kanıt, tamamlanmamış onay veya önkoşul eksikliği `BLOCKED` olur. `SKIP` yalnız bir kapı içindeki uygulanamaz alt kontrol için, gerekçe ile kullanılabilir. Atlanan, xfail ile maskelenen veya hiç toplanmayan zorunlu test kapıyı geçiremez. Önceki üretim raporu yeni adayın kanıtı olamaz.

| Koşul | Aday kararı |
| --- | --- |
| Herhangi bir kapı `FAIL` | `REJECTED` |
| `SP01`–`SP08` içinde `BLOCKED` var, hiçbir kapı `FAIL` değil | `BLOCKED` |
| `SP01`–`SP08` tamamı `PASS`, `SP09` `BLOCKED` | `TECHNICALLY_ACCEPTED` |
| `SP01`–`SP09` tamamı `PASS` | `RELEASE_READY` |

Aday kararı yukarıdan aşağıya ilk eşleşen satırdır. `TECHNICALLY_ACCEPTED` yalnız teknik kabul anlamına gelir. Katalogda yayınlanabilir durum ve dağıtım yalnız `RELEASE_READY` ile mümkündür.

### 8.1 Dış denetim raporu

Her aday koşusu için ZIP dışında, UTF-8 bir `<name>-<version>.validation.json` oluşturulur. Aşağıdaki alanların tamamı bulunur. Zaman ve koşu kanıtları dış raporda tutulur. Böylece paketin yeniden üretilebilirliği korunur.

| Alan | Tip ve kural |
| --- | --- |
| `standard_version`, `name`, `version` | Künye alanları. Güvenle belirlenemeyen aday kimliği veya sürümü için `null` kullanılır. |
| `archive_sha256` | Tam ZIP’in SHA-256 değeri. ZIP oluşturulmadıysa `null`. |
| `decision`, `truth_level` | Karar tablosu ve hesaplanan doğruluk düzeyi. Düzey hesaplanamadıysa `null`. |
| `started_at`, `completed_at` | UTC, `YYYY-MM-DDTHH:MM:SSZ`. |
| `environment` | `platform`, `python`, `producer`, `validator`, `agentskills_validator`, `runner` anahtarları. Değer kesin sürüm/kimlik dizesi veya ölçülemediyse `null`. `runner`, `SP07 PASS` için zorunlu olarak uygulama adı ve sürümünü belirtir. |
| `checks` | Tam olarak `SP01`–`SP09` anahtarları. Her biri `status`, `reason` ve `evidence` taşır. `reason` insan tarafından okunabilir boş olmayan dizedir. `BLOCKED` durumu eksik önkoşulu veya ilgili kapı kimliğini bu alanda belirtir. `evidence`, güvenli dış kanıt alanındaki göreli yol ve SHA-256 çiftlerinden oluşan `{"path":"…","sha256":"…"}` dizisidir. `PASS` için en az bir kanıt zorunludur. |

Aday adı veya sürümü güvenle belirlenemiyorsa rapor dosya adı `rejected-<run-id>.validation.json` biçimindedir. `SP01` kanıtı uygulanan azami dosya sayısını ve azami toplam arşiv içeriği baytını kaydeder.

Test kanıtı en az komut veya işlem adı, vektör kimliği, beklenen ve gerçekleşen çıkış/yanıt özeti, tekrar sayısı ve sonucu içerir. Kanıt referansları doğrulanabilir olmalıdır. Argümanlar, kullanıcı verisi ve ham günlükler yayımlanamaz. Doğrulama amaçlı sabit ve kişisel veri içermeyen fixture’lar tam karşılaştırma için kullanılabilir.

## 9. Arşiv, onay ve yayın

### 9.1 Deterministik ZIP

Normal dosyaları arşiv içi tam yolun ASCII bayt sırasıyla yaz. Dizin girdisi, yorum, ek alan ve ZIP64 kullanma. Dosyalar `ZIP_STORED` ile yazılır. Her girdinin DOS zamanı `1980-01-01 00:00:00`, Unix türü ve izinleri normal dosya `0100644` olmalıdır. ZIP oluşturucu işletim sistemi kodu Unix (3), oluşturucu ve asgari açıcı sürümü 2.0, genel amaç bitleri, dahili nitelikler ve disk numaraları sıfırdır. Veri tanımlayıcısı kullanılmaz. Merkezi dizin ve yerel başlıklarda yol, yöntem, boyut ve CRC eşleşmelidir. Şifreleme, sembolik bağlantı, ön/son ek veri, geçici dosya, önbellek, `.git`, `__pycache__` ve bayt kodu yasaktır.

Arşiv işlenmeden önce üretim ortamının ilan ettiği dosya sayısı ve toplam bayt bütçesi denetlenir. Bu bütçe depolama ortamının kapasitesidir ve doğrulayıcı raporunda kayıtlı olmalıdır. Güvenli çıkarma her hedef yolu doğrulanmış kök altında açar ve gerçek okunan boyutu da denetler. Aynı iş tanımı, commit, bağımlılık kilidi, kabul vektörleri, belge girdileri ve üretici sürümüyle iki ayrı çalışma dizininde oluşturulan ZIP’ler aynı SHA-256 değerini vermelidir. Zaman damgası, makine adı ve koşu kimliği paket içeriğine alınamaz.

### 9.2 Onay ve imza

1. **Usta kaydı.** Teknik olarak kabul edilen ZIP için yetkili alan uzmanı `TEACHING.md` kurallarını ve bağlı örnekleri inceler. Kural sürümü `TEACHING.md` içinde paket sürümüyle aynı değer olarak yazılır. Usta onayı dış kayıtta tutulur. Kural ve örnekler değişirse yeni paket kimliği ve yeni onay gerekir.
2. **Yayın imzası.** Geçerli usta onayından sonra yayıncı tam ZIP baytlarını saf Ed25519 ile imzalar. Dış dosya adı `<name>-<version>.signature.json` ve alanları tam olarak `{"algorithm":"Ed25519","key_id":"…","archive_sha256":"…","signature":"…"}` olmalıdır. İmza 64 bayttır ve dolgulu standart Base64 olarak kodlanır. Doğrulayıcı önce ZIP’in SHA-256 değerini, sonra güvenilen dış anahtar kaydıyla imzayı denetler. Arşivde sunulan anahtar güven kaynağı olamaz. [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html)
3. **Bölge kaydı.** İmzadan sonra `bolge` listesindeki her kod için ilgili devlet kurumu veya o bölge için yetkili kuruluşun kaydı alınır. Aynı ZIP ve teknik testler bölgeler için yeniden yazılmaz. Bölge kodları ISO 3166-1 alfa-2 ülke kodu veya ISO 3166-2 alt bölge kodudur ve ASCII sırasıyla yazılır. Bölgesel kurallar paket davranışını değiştiriyorsa değişiklik yeni paket sürümü ve yeniden teknik kabul gerektirir.

Her dış onay kaydı `role` (`usta` ya da `region`), `authority_id`, `archive_sha256`, `standard_version`, `region` (usta için `null`), `status` (`approved` ya da `rejected`), `issued_at`, `expires_at` (`null` olabilir) ve `evidence_id` alanlarını taşır. Tarihler §8.1 UTC biçimindedir. Yayın kaydı, onay ve imzanın §9.2’deki sırayla gerçekleştiğini doğrulanabilir zaman kaydıyla göstermelidir. Kanıt kimliği doğrulayıcının güvendiği onay kaydına çözülmelidir. Yetki, özet eşleşmesi, zaman aralığı ve iptal durumu yayında ve yüklemede denetlenir. Doğrulayıcı denetim raporunu ve onay kayıtlarını güvenilir dış kayıttan alır. Bir paketin kendi yayın durumunu beyan etmesi kabul kanıtı değildir. Kayıt yoksa, süresi dolmuşsa veya yetki henüz doğrulanamıyorsa `SP09 BLOCKED` olur. Doğrulanmış ret, iptal veya bozuk imza `SP09 FAIL` olur. Fabrika kendi adına usta veya bölge onayı veremez.

Yayıncı, katalog kaydını yalnız doğrulanmış ZIP ve dış rapor, imza ve onay kayıtları aynı özete bağlı olduğunda etkinleştirir. Yükleyici arşiv bütünlüğü, güvenilir imza ve geçerli yayın kanıtı bulunmadığında paketi yüklemez. Kullanıcı açıkça istemedikçe üretim adımı dış paylaşım, commit veya push yapmaz.

## 10. Eski paketlerin geçişi ve zincirler

- Önceki işlev paketinin giriş noktası `tool/main.py` olarak düzenlenir. Eski bağdaştırıcı dosyaları ve bunlara özgü bağımlılıklar yeni paketten çıkarılır. Ham JSON, yanıt zarfı, çıkış kodları, şemalar ve gerçek alt süreç çağrısı yeniden denetlenir. `scripts/main.py` ve kökteki `main.py` giriş noktası olarak kabul edilmez. İş girdisi protokol zarfına alınmaz ve hatada sıfır çıkış kodu kullanılamaz.
- `skillpack.yaml`, `paket.yaml` ve kod yürütmeyen `flow.yaml` paketleri bu doğrulayıcıda `function` paketi olarak yüklenemez. Yayımlanmış eski kimlikler kendi doğrulayıcılarıyla değerlendirilir. Geçişte gerçek sembol, commit, lisans ve test kanıtı yeniden elde edilir.
- Paketler arası bir zincir ayrı eserdir. Zincir adımları sürüm ve özetle sabitlenmiş Skillpack’lere başvurur. Akış yürütücüsü girdiyi önceki doğrulanmış çıktılardan ve açık başlangıç verisinden kurar, her adımı Skill Runner ile çağırır. Tür, birim ve anlam eşleşmesini, her adımın önkoşulunu ve durma koşulunu denetler. Hata, eksik girdi veya geçersiz başvuru sonrası sonraki adımı çalıştırmaz. Gerekirse kullanıcıdan eksik bilgi ister. Zincir doğrulaması en az bir tam koşu ve bir hata sonrası durma testi gerektirir.

## Ek A. Normatif manifest şeması

Aşağıdaki blok doğrudan Draft 2020-12 doğrulayıcısına verilebilir. Metindeki çapraz kontroller, kaynak ispatı ve koşu kanıtı ayrıca zorunludur.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Skillpack function manifest 3.0.0",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "standard_version", "profile", "name", "version", "author",
    "implementation", "source", "license", "runtime", "limits",
    "input_partitions", "boundaries", "known_edge_cases",
    "truth_level", "usta_onayi", "bolge", "denetim", "files_sha256"
  ],
  "properties": {
    "standard_version": {"const": "3.0.0"},
    "profile": {"const": "function"},
    "name": {
      "type": "string", "minLength": 1, "maxLength": 64,
      "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
    },
    "version": {"$ref": "#/$defs/version"},
    "author": {"const": "Skillpack contributors"},
    "implementation": {
      "type": "object",
      "additionalProperties": false,
      "required": ["kind", "path", "symbol"],
      "properties": {
        "kind": {"enum": ["upstream_direct", "upstream_adapted", "original"]},
        "path": {"$ref": "#/$defs/path"},
        "symbol": {"$ref": "#/$defs/nonempty"}
      }
    },
    "source": {"oneOf": [{"type": "null"}, {"$ref": "#/$defs/source"}]},
    "license": {
      "type": "object",
      "additionalProperties": false,
      "required": ["first_party", "components"],
      "properties": {
        "first_party": {"const": "MIT"},
        "components": {"type": "array", "items": {"$ref": "#/$defs/component"}}
      }
    },
    "runtime": {
      "type": "object",
      "additionalProperties": false,
      "required": ["python", "platform", "dependencies"],
      "properties": {
        "python": {"type": "string", "pattern": "^3\\.[0-9]+\\.[0-9]+$"},
        "platform": {"enum": ["linux-x86_64", "linux-aarch64"]},
        "dependencies": {
          "type": "array", "items": {"$ref": "#/$defs/dependency"}
        }
      }
    },
    "limits": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "input_bytes", "wall_ms", "cpu_ms", "memory_bytes", "processes", "output_bytes"
      ],
      "properties": {
        "input_bytes": {"const": 65536},
        "wall_ms": {"const": 10000},
        "cpu_ms": {"type": "integer", "minimum": 1, "maximum": 10000},
        "memory_bytes": {"type": "integer", "minimum": 1},
        "processes": {"type": "integer", "minimum": 1},
        "output_bytes": {"type": "integer", "minimum": 512}
      }
    },
    "input_partitions": {"allOf": [{"$ref": "#/$defs/id_list"}, {"minItems": 1}]},
    "boundaries": {"$ref": "#/$defs/id_list"},
    "known_edge_cases": {"$ref": "#/$defs/id_list"},
    "truth_level": {"enum": ["bagimsiz", "kismi", "sozlesme"]},
    "usta_onayi": {"const": "pending"},
    "bolge": {
      "type": "array", "uniqueItems": true,
      "items": {"type": "string", "pattern": "^[A-Z]{2}(?:-[A-Z0-9]{1,3})?$"}
    },
    "denetim": {
      "type": "object",
      "additionalProperties": false,
      "required": ["producer_version", "validator_version"],
      "properties": {
        "producer_version": {"$ref": "#/$defs/version"},
        "validator_version": {"$ref": "#/$defs/version"}
      }
    },
    "files_sha256": {
      "type": "object",
      "minProperties": 1,
      "propertyNames": {
        "allOf": [
          {"$ref": "#/$defs/path"},
          {"not": {"const": "manifest.json"}}
        ]
      },
      "additionalProperties": {"$ref": "#/$defs/sha256"}
    }
  },
  "if": {"properties": {"implementation": {"properties": {"kind": {"const": "original"}}}}},
  "then": {"properties": {"source": {"type": "null"}}},
  "else": {"properties": {"source": {"$ref": "#/$defs/source"}}},
  "$defs": {
    "nonempty": {"type": "string", "minLength": 1, "pattern": "\\S"},
    "version": {
      "type": "string",
      "pattern": "^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)$"
    },
    "id": {"type": "string", "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$", "maxLength": 64},
    "id_list": {"type": "array", "uniqueItems": true, "items": {"$ref": "#/$defs/id"}},
    "sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$", "minLength": 64, "maxLength": 64},
    "path": {
      "type": "string",
      "pattern": "^(?:[A-Za-z0-9_][A-Za-z0-9._-]*/)*[A-Za-z0-9_][A-Za-z0-9._-]*$"
    },
    "source": {
      "type": "object",
      "additionalProperties": false,
      "required": ["repository", "commit", "entry_path", "symbol", "files"],
      "properties": {
        "repository": {"$ref": "#/$defs/nonempty"},
        "commit": {
          "type": "string",
          "pattern": "^(?:[a-f0-9]{40}|[a-f0-9]{64})$",
          "anyOf": [{"minLength": 40, "maxLength": 40}, {"minLength": 64, "maxLength": 64}]
        },
        "entry_path": {"$ref": "#/$defs/nonempty"},
        "symbol": {"$ref": "#/$defs/nonempty"},
        "files": {
          "type": "array", "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["upstream_path", "package_path", "role", "sha256"],
            "properties": {
              "upstream_path": {"$ref": "#/$defs/nonempty"},
              "package_path": {"$ref": "#/$defs/path"},
              "role": {"enum": ["code", "data", "test", "license", "notice"]},
              "sha256": {"$ref": "#/$defs/sha256"}
            }
          }
        }
      }
    },
    "component": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "scope", "declared_expression", "effective_spdx", "paths", "texts"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "scope": {"enum": ["skill", "environment"]},
        "declared_expression": {"$ref": "#/$defs/nonempty"},
        "effective_spdx": {
          "type": "array", "minItems": 1, "uniqueItems": true,
          "items": {"$ref": "#/$defs/nonempty"}
        },
        "paths": {"type": "array", "uniqueItems": true, "items": {"$ref": "#/$defs/path"}},
        "texts": {"type": "array", "uniqueItems": true, "items": {"$ref": "#/$defs/path"}}
      },
      "if": {"properties": {"scope": {"const": "skill"}}},
      "then": {
        "properties": {
          "texts": {"minItems": 1},
          "effective_spdx": {
            "items": {
              "enum": ["MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"]
            }
          }
        }
      },
      "else": {"properties": {"paths": {"maxItems": 0}, "texts": {"maxItems": 0}}}
    },
    "dependency": {
      "type": "object",
      "additionalProperties": false,
      "required": ["name", "version", "scope", "distribution", "sha256", "path", "component_id"],
      "properties": {
        "name": {"$ref": "#/$defs/id"},
        "version": {"$ref": "#/$defs/nonempty"},
        "scope": {"enum": ["runtime", "test"]},
        "distribution": {"$ref": "#/$defs/nonempty"},
        "sha256": {"$ref": "#/$defs/sha256"},
        "path": {"oneOf": [{"type": "null"}, {"$ref": "#/$defs/path"}]},
        "component_id": {"$ref": "#/$defs/id"}
      }
    }
  }
}
```

## Ek B. Normatif çıktı şeması şablonu

Üretici yalnız başarı dalındaki `result` şemasını görevin çıktısıyla değiştirir. Aşağıda bu konumun değeri `{}` olarak gösterilmiştir. Çıktı türünü belirtmeyen boş şema tamamlanmış pakette kullanılamaz. Gerekirse kökte `$defs` eklenebilir.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "oneOf": [
    {
      "type": "object",
      "additionalProperties": false,
      "required": ["ok", "result"],
      "properties": {"ok": {"const": true}, "result": {}}
    },
    {
      "type": "object",
      "additionalProperties": false,
      "required": ["ok", "error"],
      "properties": {
        "ok": {"const": false},
        "error": {
          "type": "object",
          "additionalProperties": false,
          "required": ["code", "message"],
          "properties": {
            "code": {
              "enum": [
                "INPUT_TOO_LARGE", "INVALID_JSON", "INVALID_INPUT",
                "TIMEOUT", "RESOURCE_LIMIT", "INTERNAL_ERROR"
              ]
            },
            "message": {"type": "string", "minLength": 1, "maxLength": 256}
          }
        }
      }
    }
  ]
}
```

## Ek C. Normatif Runner hata şeması

Bu şema, Skill Runner’ın çıkış kodu `4` ile döndürdüğü yanıtı tanımlar. Çıkış kodu, JSON gövdesinin dışında ayrıca doğrulanır.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["ok", "error"],
  "properties": {
    "ok": {"const": false},
    "error": {
      "enum": [
        {"code": "RUNNER_USAGE", "message": "Çalıştırıcı komutu geçersiz."},
        {"code": "PACKAGE_NOT_FOUND", "message": "Beceri paketi bulunamadı."},
        {"code": "PACKAGE_REJECTED", "message": "Beceri paketi doğrulanamadı."},
        {"code": "RUNNER_UNAVAILABLE", "message": "Çalıştırma ortamı kullanılamıyor."}
      ]
    }
  }
}
```

## Ek D. Denetim bulgularının karşılığı

| Önceki bulgu | Uygulanan kapı |
| --- | --- |
| Geçersiz YAML, dizin adı uyuşmazlığı, eksik dosya ve asılı bağlantılar | `SP01` |
| Stub, örtük sembol seçimi, commit ve lisans kanıtı yokluğu | `SP02`, `SP03`, `SP05` |
| Kullanım örneği için eksik veri, ana makineye bağlı yol ve yetersiz yalıtım | `SP04` |
| Birbiriyle uyumsuz JSON zarfları ve hatada başarı kodu | `SP05` |
| Portların yalnız kendi testlerine dayanması | `SP05` ve §7.3 |
| Ortak yürütücü üzerinden gerçek çağrı kanıtının eksikliği | `SP07` |
| Dosya değişikliği, imza ve onay belirsizliği | `SP03`, `SP08`, `SP09` |
| Zincirde hata sonrası devam edilmesi | §10 zincir kabulü |

## Ek E. Dayanak ve dış başvurular

- [Önceki Skillpack uyumluluk ve düzeltme denetimi](https://chatgpt.com/library?file_id=libfile_a6020065fd348191a174c9689852a1e9&account_id=personal)
- [Skillpack deposu teknik tarama raporu](https://chatgpt.com/library?file_id=libfile_10b05992d8b081919161a0dd8a86f58d&account_id=personal)
- [Agent Skills belirtimi](https://agentskills.io/specification)
- [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)
- [RFC 8785 JSON Canonicalization Scheme](https://www.rfc-editor.org/rfc/rfc8785.html)
- [SPDX lisans listesi](https://spdx.org/licenses/) ve [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [RFC 8032 Ed25519](https://www.rfc-editor.org/rfc/rfc8032.html)
