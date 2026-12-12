# cnc-cutting-time 0.1.0 sözleşmesi

Görev: her işlem satırında kesme yolu boyunu ilerleme hızına bölerek kesme süresini (dakika) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: ilerleme ve devir tanımlarından türeyen kesme süresi, t = L / (f·n) (tornalama, delme: devir başına ilerleme f, devir n) ya da t = L / vf (frezeleme: dakikadaki ilerleme vf = f·n); tanımlar ABD Ordusu TC 9-524 "Fundamentals of Machine Tools" (ABD hükümeti belgesi, kamu malı) ilerleme/devir bölümleriyle aynıdır. Yalnız formül alınmıştır.

Girdi: `{"table": ortak tablo, "length_column": ad, "feed_per_rev_column": ad, "spindle_speed_column": ad, "feed_rate_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; `table`, `length_column`, `output_column`, `decimals` zorunludur; `feed_per_rev_column` ile `spindle_speed_column` ya ikisi birlikte verilir ya hiçbiri verilmez; `feed_rate_column` isteğe bağlıdır; iki yoldan (f ve n çifti, vf) en az biri verilmelidir; başka alan yok.

- Birimler: L ve f aynı uzunluk birimindedir (mm ya da inç), n dev/dak, vf aynı uzunluk birimi/dak; sonuç her zaman dakikadır. Birim dönüşümü yoktur.
- L, yaklaşma ve taşma payları dahil toplam ilerleme yoludur. Paso sayısı, yaklaşma payı ve tezgâh yan süreleri modellenmez (gerekirse önce table-column-multiply ile L çarpılır; parça başı toplam sonra table-group-sum ile alınır).
- Satır kuralı:
  - Yalnız f ve n sütunları verilmişse her satırda f ve n hücresi dolu ondalık metindir ve t = L / (f·n).
  - Yalnız vf sütunu verilmişse her satırda vf hücresi dolu ondalık metindir ve t = L / vf.
  - Üçü birlikte verilmişse (karışık işlem listesi) her satırda tam olarak şu iki durumdan biri olmalıdır: f ve n dolu, vf boş (`""`) → t = L / (f·n); f ve n boş (`""`), vf dolu → t = L / vf. Üçü dolu, üçü boş, f ile n'den yalnız biri dolu ya da bir yol karışık dolu (ör. f ve vf dolu, n boş) olan satır geçersizdir.
  - "Boş" yalnız tam olarak `""` dizgisidir. Yalnız boşluktan oluşan hücre (`" "`) boş sayılmaz ve ondalık desene uymadığı için geçersizdir. `length_column` hücresi hiçbir zaman boş olamaz.
- Değerler: L > 0, f > 0, n > 0, vf > 0 (sıfır ve negatif, `-0` dahil, geçersiz).
- Hesap kesindir (kesir; Fraction ile eşdeğer): f·n kesin çarpılır, bölüm kesin rasyonel değerdir; kayan nokta kullanılmaz. Kesin bölüm `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.625`→`0.63`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sonuç pozitiftir; yuvarlanınca sıfır olursa `0`, `0.00` gibi yazılır (`-0` yazılmaz).
- Yuvarlanmış sonuç 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Çıkış: `{"table": ortak tablo}`; sütunlar girdi sütunları aynı sırayla, sonra `output_column`; satırlar girdi sırasıyla; diğer hücreler birebir korunur. Satırsız tablo: yalnız sütun adı eklenir, satır yoktur.
- Adlar: boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır (`L` ile `l` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır. Verilen girdi sütun adları tabloda vardır ve birbirinden farklıdır; `output_column` tabloda yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır). Aynı parça ya da işlem adının birden çok satırda geçmesi serbesttir; satırlar birbirinden bağımsız hesaplanır, anahtar teklik denetimi yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır).
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnekler (elle hesaplı):

1. Karışık liste, `decimals` 2. Girdi: `{"table":{"columns":["part","op","L","f","n","vf"],"rows":[["P1","turn","120","0.2","1000",""],["P1","mill","250","","","400"],["P2","turn","100","0.15","800",""]]},"length_column":"L","feed_per_rev_column":"f","spindle_speed_column":"n","feed_rate_column":"vf","output_column":"t_min","decimals":2}`.
   Hesap: 120/(0.2·1000) = 120/200 = 0.6 → `0.60`; 250/400 = 0.625 → `0.63` (half_up; half_even `0.62` verirdi); 100/(0.15·800) = 100/120 = 0.8333… → `0.83`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["part","op","L","f","n","vf","t_min"],"rows":[["P1","turn","120","0.2","1000","","0.60"],["P1","mill","250","","","400","0.63"],["P2","turn","100","0.15","800","","0.83"]]}}}`, çıkış 0.
2. Yalnız f ve n, `decimals` 4. Girdi: `{"table":{"columns":["L","f","n"],"rows":[["85.5","0.25","1200"]]},"length_column":"L","feed_per_rev_column":"f","spindle_speed_column":"n","output_column":"t","decimals":4}`. Hesap: 85.5/(0.25·1200) = 85.5/300 = 0.285 → `0.2850`. Çıktı: `{"ok":true,"result":{"table":{"columns":["L","f","n","t"],"rows":[["85.5","0.25","1200","0.2850"]]}}}`.
3. Yalnız vf, `decimals` 0, satırsız: `{"table":{"columns":["L","vf"],"rows":[]},"length_column":"L","feed_rate_column":"vf","output_column":"t","decimals":0}` → `{"ok":true,"result":{"table":{"columns":["L","vf","t"],"rows":[]}}}`.
4. Geçersiz: örnek 1'de ikinci satır `["P1","mill","250","0.1","","400"]` olursa (f ve vf dolu) ya da herhangi bir `L` hücresi `""`, `" 120"` veya `0` olursa → INVALID_INPUT, çıkış 2. Yalnız `feed_per_rev_column` verilip `spindle_speed_column` verilmezse → INVALID_INPUT.
