# RAR QKV — Factory entegrasyonu v0.3

Bu koordinatör Skillpack standardını, beceri arşivlerini, Runner ve plan şemasını değiştirmez. `automation/production-bundle` (24034632b565467ed3acb9b8d1a90fee2b9bbc95) temelinde çalışır. 221 teknik kabul ve HTTP API kabulü bulunan planın tamamı, 204 farklı mevcut arşive sabit kimlik/özet ile bağlandı. 20 reçetesiz görev kapalıdır. SP09/Usta onayı veya ortam işlemi üretildiği iddia edilmez.

## Kurulum ve kullanım

1. Repo içindeki `chain/fabrika/otomasyon/URETIM.md` gereği, önce mevcut kabul edilmiş Linux üretim paketini açın (GitHub Actions üretim artefaktı); bu koordinatör paketleri yeniden üretmez, sürekli sunucu başlatmaz.
2. Node 22+ ile bu dizinde `npm ci` ve `npm run restore:data` çalıştırın. Veri paketindeki 144 dosyanın içerik SHA-256 özeti doğrulanır. `data-pack/` sıkıştırılmış taşımadır; açılmış JSON'lar Git'e yeniden eklenmez.
3. Üretim paketi üzerinde `python3 verify-runtime.py /yol/skillpack-otomasyon-linux-x86_64` çalıştırın. Böylece sunucu katalogu, 221 plan, 204 arşiv ve üretim kabul kanıtı dosya seviyesinde doğrulanır. Sonra mevcut sunucuyu o paket ve onun `sunucu/isler.json` dosyasıyla açın. Başka Runner'ı işaret etmeyin.
4. Tokeni yalnız güvenli ortam değişkeninden sağlayın. HTTP adaptörü sadece loopback kabul eder ve mevcut yalıtım/kimlik/şema kapılarının yerine geçmez.

```sh
cd coordinators/rar-qkv
npm ci
npm run restore:data
node cli.mjs --factory-catalog
node cli.mjs --task-info 8.18
export SKILLPACK_URL=http://127.0.0.1:8765
read -rs -p 'SkillPack token: ' SKILLPACK_TOKEN; echo; export SKILLPACK_TOKEN
node cli.mjs --factory-task < examples/08-factory-task.json
node cli.mjs < examples/07-controlled.json
```

Dört yazıcı: sembol→kod, şablon→kod, sıra+birleştirme, kod düzenleme. Plan 8.18 → template-fill; 8.17 → workflow-topological-order; 8.1 → text-patch-apply + text-diff-lines. Diğer işler ayrı `--factory-task` modunda açık görev numarası ve girdisiyle seçilir; 221 kabul edilmiş işi doğrudan eşler, anlamsal tahmin yapmaz. XState Q→K→V→yansıtma. Gerekli olduğunda `control` zarfıyla 9 boyutlu denetim. Görevler arasında birikim yoktur; bilinmeyen görev, girdi alanı, kapalı eşik, erişim/yalıtım veya çıktı bütünlük hatasında durur.

HTTP sunucusunun mevcut /v1/isler uç noktası iş kimliğini ve girdi şemasını döndürür, plan SHA-256'sını yayımlamaz; bu yüzden **çevrimdışı verify-runtime denetimi gereklidir**. Sunucu yeni bir sürümde plan SHA-256'sı döndürürse adaptör onu da karşılaştırır. HTTP yanıtında koşu kimliği, iş kimliği, çıktı kapsamı, dosya adı, boyut ve SHA-256 denetlenir. İkili çıktı dosyaları kullanıcıya Base64 olarak döner, kendiliğinden diske yazılmaz.

## Test

Mevcut fabrikanın Python 3.12 işçi bağımlılıkları (`chain/requirements-runtime.txt`) ile `npm test`. Bu dizinin testleri mevcut repo `chain/catalog/` paketlerine ve `chain/fabrika/otomasyon/kabul.json` vektörlerine başvurur; bağımlı beceri arşivleri kopyalanmadı. Dört yazıcı mevcut orijinal paketin CLI'larına test-only köprü ile bağlanır. 221 genel görev HTTP adaptörü testleri gerçek kabul vektörlerini taklit sunucudan alır; **bu yeni bir 221 kafes yürütmesi değildir**. Önceki üretim paketindeki 221/221 gerçek Runner ve API kabul raporu ayrıca doğrulanmıştır. Bu ortamda hedef cihazın canlı yalıtımlı Runner'ı başlatılmamıştır. `TEST_RESULTS_v0.3.txt` entegrasyon kanıtı.

## v0.2 tasarım ve kapsam (tarihsel not)

Aşağıdaki kaynak açıklamaları v0.2 arşivine aittir; Git entegrasyon kurulumu için yukarıdaki v0.3 adımlarını kullanın.

# RAR QKV 0.2 — 9 boyutlu seçilimsel denetim ve upstream eşleme

Bu sürüm önceki gerçek XState 5.33.5 Q–K–V koordinatörünün dört yazım işlevini korur. Ek katmanlar: WebAssembly native WAT eşleme kataloğu, SnipMate açık-bağlam adaptörü ve 9 boyutlu denetim.

## 1. Sembol ve şablon durumu

- **499/499** WebAssembly 3.0 sembolü resmî komut dizini ve Bytecode Alliance `wast` WAT ayrıştırıcısı ile birebir eşlendi. 368 komutun parser tablosunda immediate yok, 131 komutun açık immediate biçimi veya bağlamsal girdisi var. `data/native-wat-catalog.json`: opcode, native mnemonic, parser argüman türü, abstract signature, stack type, doğrulama/işletim referansı, kaynak blob ve sabit commit. 13 önceki iç sembolün 7 dildeki 91 eşlemesi korunur. Diğer 486 sembole C/Python/JS/Rust vb. karşılıklar UYDURULMADI. WAT native modu yeni bir kaynak metni parçası üretir; tüm modül/operand/stack doğrulaması veya aynı opcode byte dizisinin üretimi otomatik garanti edilmez. Özellikle 20 relaxed SIMD komutunda uygulamaya bağlı sonuçlar olabilir.
- **975/975** eski bloke SnipMate kaydı ayrı açık bağlam adaptörüne eşlendi: **686** açık kullanıcı bağlam değeriyle, **289** belirsiz kaynak parçaları için açık kaynak düzeltmesi onayı ve değeriyle doldurulur. Parent placeholder değiştirilince iç içe tab stop atlanır (SnipMate dokümantasyonu); Vim eval, VISUAL, transformation için çıktı açık kullanıcı/araç girdisi olur. 975 kaydın her birinin üretilen çağrısı, orijinal `template-fill/perform` işleviyle ve şemasıyla iki kez test edildi. Bu, orijinal Vim eval veya kaynak düzeltmelerinin otomatik semantik eşdeğerliği testi DEĞİLDİR. Varsayılan değerler veya gömülü Vim/shell ifadeleri kendiliğinden çalıştırılmaz.
- İlk 5.948 düz şablon + 686 açık bağlamlı şablon = **6.634** kaynak eşleme, 289 incelemeli kayıt = 6.923. İncelemeli kayıtlar `source_override_confirmed:true` ve tüm açık değerler olmadan durur. Kayıt kimlikleri ve kaynak konumu korunur.
- Gerçek SkillPack çağrısı, önceki 8.18 doldurma, 8.17 sıra, 8.1 patch/diff planlarıdır; üretim Runner kapıları değişmez.

Native WAT örneği (`examples/05-native-wat.json`):
```json
{"operation":"symbol","language":"wat","instruction":{"symbol":"0x20","immediate":"$local"}}
```
Sonuç: `local.get $local`. Bu bir kaynak parçasıdır, tek başına tam modül değildir. Gerçek modül için upstream wasm-tools parse ve validate gerekir; bu ortamda bütün komutlar derlenmedi. Örneğin `wasm-tools parse full.wat -o full.wasm` ve `wasm-tools validate full.wasm`.

## 2. 9 boyutlu seçilimsel denetim

| Grup | Bit | İsim | 1 anlamı |
|---|---:|---|---|
| Fiziksel/sanal | P1 | Erişim | Gerekli erişim mevcut |
| | P2 | Kaynak yeterliliği | Kaynak yeterli |
| | P3 | Ortam uygunluğu | Gerekli platform ve ortam uygun |
| İnsani | H1 | Açık niyet | İstek açıkça tanımlı |
| | H2 | Yetki/onay | Gereken açık onay var |
| | H3 | Geri bildirim uyumu | Açık dönütle uyumlu |
| Bilgi | B1 | Kaynak doğruluğu | Gereken kanıt mevcut |
| | B2 | Bağlam eşleşmesi | Kaynak bağlama uygun |
| | B3 | Sonuç doğrulanabilirliği | Doğrulama yöntemi/kanıtı mevcut |

Her koşul 0 veya 1. Kanıt yoksa üçüncü bir **eşik değeri** yaratılmaz; ayrı known_mask biti 0 olur. Uygulanmayan koşul active_mask dışında kalır. İnsan boyutlarında duygu, niyet veya onay model tarafından tahmin edilmez; açık bildirim ve kanıt gerekir.

**Kombine eşitlik:** x = 9 bit koşul vektörü; m = görevin etkin eşik maskesi; k = bilinen koşulların maskesi; t = hedef bit örüntüsü.

- (k & m) == m : gerekli bilgilerin tamamı mevcut
- ((x XOR t) & m) == 0 : yalnız etkin bitlerde hedefle eşleşme
- Uygunluk denetiminde t=m: sadece seçilen tüm koşullar 1 ise YAP (1). Bilinmeyen etkin bit varsa YAPMA (0) + kanıt talebi. Bilinen uygunsuzluk varsa YAPMA (0) + ilgili eşik.
- Diğer t örüntüleri davranış dalı eşlemesi (`matchThresholds`) için kullanılabilir, fakat onay kapısını tersine çevirmez.

512 tam durum vardır; her üçlü grup teorik olarak 8 durumdur. 512 satırlı tablo üretmek şart değil. İşin hedefi yalnız bir/iki/üç koşul gerektiriyorsa o bitleri seç. Onaylanmış hedef kataloğu (`GOAL_RULES`) açık hedef → koşul eşlemesidir, ör. virtual-execution→P1/P2/P3; apply-feedback→H3; verify-result→B3. Birden fazla hedefin gerekli koşulları OR birleştirilir. Gerekirse seçim `checks` ile tekil veya `groups` ile üçlü belirtilebilir. Önceki işin maskesi sonraki işe taşınmaz; kural seçilir, silinmez veya eğitim verisi gibi birikmez. Mevcut Worker/Runner güvenlik, şema, izin ve izolasyon kapıları bu kontrol ile atlatılamaz.

**Ters-JEPA (benzetim, gerçek JEPA terslemesi değil):** JEPA bağlamdan hedef temsilini öngörür. Buradaki yaklaşım hedef sonucu Q'dan alır; hedefe gerekli mevcut şablon ve kuralları K ile seçer; yalnız gereken eşikleri açar; V ile nedensel sıra verir ve sonucu geri yansıtır. Bu deterministik hedef-öncelikli geri-zincirleme/kural seçimi, JEPA'yı matematiksel veya öğrenilmiş model olarak tersine çevirdiği iddiası değildir. DMN karar tabloları, OPA koşullu politika ve XState geçiş mekanizması mimari referanslardır; bu pakette çalışma motoru XState ve küçük maskeli denetimdir, OPA/DMN çalışma motoru kurulmadı.

## 3. Çalıştırma

Node>=20, XState 5.33.5 arşiv içinde. Önceki 4 yazım algoritması ve gerçek SkillPack HTTP adaptörü için README_v0.1.md. Mevcut üretim sunucusu kullanıcı Linux'unda çalışır; bu ortamda canlı Runner'a bağlanılmadı.

```sh
node cli.mjs --catalog
node cli.mjs --policy < examples/06-policy.json
# Gerçek mevcut SkillPack Runner tokenini ve loopback URL'yi ayarladıktan sonra:
node cli.mjs < examples/07-controlled.json
node cli.mjs < examples/05-native-wat.json
npm test
```

Denetim zarfı: { request, control }. control.selection.goals, .groups, .checks açık tanım; control.facts her seçili boyut için {value:0|1,evidence:"belirtilen kanıt"}. Yazılan kanıt metni otomatik bağımsız doğrulama değildir; gerçek kaynak doğrulayıcıları ayrı görevlidir. Zarf yoksa önceki QKV akışı korunur. Denetim seçilmişse 0 veya eksik aktif koşul yazıcıyı başlatmaz.

## 4. Kaynaklar ve kanıt

- WebAssembly spec: https://github.com/WebAssembly/spec/blob/7296ef2a49f97948933a429d754ef3beb4a132ac/document/core/appendix/index-instructions.py
- Bytecode Alliance WAT parser: https://github.com/bytecodealliance/wasm-tools/blob/c42b6f1e79b4aa64cc5fa570d4bcaba3139a5f2c/crates/wast/src/core/expr.rs
- SnipMate grammar: https://github.com/garbas/vim-snipmate/blob/1331cfe8cbf9b9d79f4b60c1afc211b77c181ad4/doc/SnipMate.txt
- Meta I-JEPA: https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/
- OPA: https://www.openpolicyagent.org/docs/policy-language
- DMN: https://www.omg.org/spec/DMN/
- XState: https://stately.ai/docs/cheatsheet
- TEST_RESULTS_v0.2.txt, RECOVERY_TEST_REPORT.json, RULE_TEST_REPORT.json. 18/18 test, 262.144 maske karşılaştırması, 975/975 explicit dönüşüm işlevi testi, önceki 91/91 CLI testi. Katalog hash'leri data/INTEGRITY.json altında, dijital imza değildir.

Üretim Github dalı/ana deposu değiştirilmedi. Tüm programlama dillerinin eşdeğer kod üretimi, 289 kaynak incelemesinin otomatik tamamlanması veya hedef modüllerin yürütülmesi iddia edilmez.
