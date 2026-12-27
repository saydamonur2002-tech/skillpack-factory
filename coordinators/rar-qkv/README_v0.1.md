# RAR Q–K–V Koordinatörü 0.1.0

Linux için gerçek XState 5.33.5 ile çalışan bağımsız koordinatör. XState paketi ve MIT lisansı arşiv içinde; Node.js >=20 gerekir. Model, tahmin, rastgelelik, internet sorgusu veya kod çalıştırma yoktur. Üretim ortamında sadece mevcut, izole SkillPack Runner'a loopback HTTP üzerinden çağrı yapılır.

## Mimari

| Durum | İşlev |
|---|---|
| Q | Kullanıcının açık yapılandırılmış isteğini alır, dört işleve ayırır. Belirsiz niyeti tahmin etmez. |
| K | 499 sembol, 6.923 upstream şablon ve 91 mevcut iç sembol/dil kuralından yalnız kesin eşleme yapar; tür, slot, kapsam ve kimlik kapılarını uygular. |
| V | Sırayı kurar. Parça dizisinin kullanıcı sırasını mevcut workflow-topological-order planı ile doğrular; aksi bağımlılık reddedilir. |
| writing | Dört bağımsız yazım algoritmasından seçileni, mevcut SkillPack planları üzerinden yürütür. |
| reflecting | Metin sonucu, işlem, uzunluk ve kaynak/kural izleriyle kullanıcıya döner. |
| failed | Belirli hata koduyla durur; eksik kural, slot, çelişki veya belirsiz aday için tahmin etmez. |

Dört işlev kullanıcı tarafından onaylanmıştır. `coordinator.mjs` içindeki `writeSymbol`, `writeTemplate`, `writeCompose`, `writeEdit` ayrı işlevlerdir.

1. **Sembol → kod** (`symbol`): K, sembol adresini önce mevcut sözlükte denetler, ardından hedef dil ve tür ile mevcut 91 eşlemeden seçer. Alt ağaçlar soldan sağa, tür kontrolüyle işlenir. Parçalar tek template-fill çağrısında birleştirilir. Kullanıcı değişkenleri u32 saf değer sözleşmesine uymalıdır. 13 opkod / 7 dil dışındaki semboller mevcut olsa bile karşılığı yoksa reddedilir.
2. **Şablon → kod** (`template`): kapsam + upstream trigger, birden fazla aday varsa açık candidate_id. Bütün slot değerleri kullanıcıdan gelmeli; kaynak varsayılanları kendiliğinden seçilmez. Mevcut 5.948 doğrulanmış dolum eşlemesi kullanılabilir. Editöre özgü 975 kayıt otomatik doldurulmaz.
3. **Parçaları sıralayıp birleştirme** (`compose`): parts dizisinin sırası kullanıcıya aittir. DAG'da ardışık kenarlar ile açık sıra sabitlenir; verilen bağımlılıklar bununla çelişirse durur. Mevcut sıra becerisi tek çağrı; tüm seçili parçalar bir template-fill çağrısında birleştirilir. Ayırıcı açık kullanıcı girdisi. Semantik birleştirilebilirlik veya derleme garantisi yoktur.
4. **Mevcut kodu düzenleme** (`edit`): mevcut metin ve sıralı, örtüşmeyen Unicode kod noktası aralıkları. Yerine açık metin, sembol veya şablon çıktısı konur. Task 8.1 mevcut patch/diff akışını yürütür. Dönen yeni metin ve fark raporu, dosya üzerinde kendiliğinden işlem yapmaz.

**Sembol ve hafıza:** 499 sabit WebAssembly sembolü; 91 iç kural yalnızca 13 sembole bağlıdır. 6.923 upstream SnipMate şablonu ayrı yazım kütüphanesidir: bütün şablonlara rastgele WebAssembly adresi atanmaz. Önceki iç kural kökenleri korunur, upstream olarak gösterilmez. XState, herhangi bir LLM'ye çağrı yapmaz. Bir istekte yalnız gerekli planlar çağrılır: sembol/şablon 8.18, sırala+birleştir 8.17 + 8.18, düzenleme 8.1 (gerekirse önce doldurma).

## Kullanım (gerçek mevcut Runner)

Önce hazır Linux otomasyon paketindeki `skillchain.sunucu` yu kendi README'sine göre loopback adresinde başlat. Üretimde izole Runner'ın kabul kapıları geçmelidir. Bu arşiv sunucuyu yeniden üretmez veya başlatmaz. Üç kabul edilmiş planın özgün dosyaları ve dört bağımlı skill arşivi SHA-256 ile paketlenmiştir; sunucu kullanıcı fabrikasının tam kabul edilmiş kataloğundan aynı planları yürütmelidir.

```sh
# Arşiv açıldıktan sonra:
cd qkv-coordinator
node cli.mjs --catalog
# Önceden oluşturulmuş Runner erişim anahtarını güvenli biçimde ortam değişkenine koy.
export SKILLPACK_URL=http://127.0.0.1:8765
read -rs -p 'SkillPack token: ' SKILLPACK_TOKEN; echo; export SKILLPACK_TOKEN
node cli.mjs < examples/01-symbol.json
node cli.mjs < examples/02-template.json
node cli.mjs < examples/03-compose.json
node cli.mjs < examples/04-edit.json
```

Node modülleri arşivde zaten mevcut; `npm ci` kullanmak gerekiyorsa package-lock sürümü ve npm integrity kaydı sabittir. Token dosyaya yazılmaz. Üretim HTTP adaptörü yalnız 127.0.0.1 veya ::1, yalnız üç kabul edilmiş iş, sağlık/izolasyon kontrolü, çıktıda boyut ve SHA-256 kontrolü, süre sınırı, iptal çağrısı (mümkünse). Tauri veya tmux arayüzü daha sonra bu CLI/API'yi kullanabilir.

## Test ve gösterim

`npm test` ve `npm run demo` yalnız **test modudur**; test adaptörü orijinal beceri arşivlerinin SHA-256 kontrolünü yapıp gerçek CLI dosyalarını doğrudan çalıştırır. Güvenli üretim Runner'ı yerine kullanılmamalı. Python 3.12 ve jsonschema gerekir; RFC8785 0.1.4 test bağımlılığı doğrulanmış wheel'den arşivde mevcuttur. Python ortamınız yoksa fabrikanın `data/requirements-runtime.txt` kilitli bağımlılıklarıyla kurulum yapın.

9/9 entegrasyon ve hata testi geçti; gerçek XState 5.33.5, orijinal template-fill, workflow-topological-order, text-patch-apply ve text-diff-lines CLI'ları üzerinden. 91/91 önceki sembol kuralı ayrı gerçek template-fill CLI ile kod metnine dönüştürüldü. HTTP protokolü yerel taklit sunucuda test edildi; kullanıcının canlı izole Runner'ı veya Linux cihazı üzerinde başlatılmadı. Yeni kod metinlerinin hedef derleyicilerde yeniden derlenmesi bu testin kapsamı değildir.

`REQUEST.schema.json` yapılandırılmış komut sözleşmesi; gerçek dinamik kontroller Q/K/V'de yapılır. `TEST_RESULTS.txt` ve `RULE_TEST_REPORT.json` kanıt. `data/INTEGRITY.json` kullanılan JSON dosyalarını okumadan önce SHA-256 ile doğrular; bu özetler dijital imza değildir.

Upstream kaynaklar:
- XState v5: https://stately.ai/docs/cheatsheet ve https://stately.ai/docs/xstate/v5/invoke
- npm XState 5.33.5: package-lock.json; MIT lisansı node_modules/xstate/LICENSE
- Vim-Snippets: https://github.com/honza/vim-snippets/tree/ededcf7581962ee616cadab360d5966f3307f11a ; MIT LICENSE/AUTHORS data/memory/
- Mevcut kullanıcı RAR sembol kümesi ve standart hafıza kümesi; mevcut 91 iç kural aynen korunmuştur.
