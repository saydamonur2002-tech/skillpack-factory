# net-quantity-check 0.1.0 sözleşmesi

Görev: hazır ambalaj net miktar ölçümlerini, grup (parti) başına nominal miktar ve izin verilen eksi hata (TNE) kurallarıyla denetler. Kaynak: 76/211/EEC Ek I'deki TNE tablosu.

Girdi: `{"table": ortak tablo, "group_column": ad, "weight_column": ad, "nominal": ondalık metin}`; başka alan yok. Birim gramdır.

- `nominal` (Qn) 5 ≤ Qn ≤ 10000 olmalıdır (satır olmasa da). Ağırlıklar ondalık metin ve ≥ 0.
- TNE (gram): 5–50: Qn'nin %9'u; 50–100: 4.5; 100–200: Qn'nin %4.5'i; 200–300: 9; 300–500: Qn'nin %3'ü; 500–1000: 15; 1000–10000: Qn'nin %1.5'i. Yüzdeyle bulunan TNE bir üst 0.1 g'a yukarı yuvarlanır (tam 0.1 katıysa değişmez). Aralık sınırlarında iki kural aynı değeri verir.
- Grup başına: `count` ölçüm sayısı; `mean` kesin ortalama, 2 kesir basamağına yarımda sıfırdan uzağa yuvarlanıp her zaman 2 basamakla yazılır; `tne` 1 kesir basamağıyla yazılır; `t1_count` ağırlık < Qn − TNE olan ölçüm sayısı; `t2_count` ağırlık < Qn − 2×TNE olan ölçüm sayısı.
- `result`: kesin ortalama ≥ Qn ve `t2_count` = 0 ve `t1_count` ≤ ⌊count × 0.025⌋ ise `pass`, değilse `fail`. Yönergedeki örnekleme planı kabul sayıları modellenmez; yalnız bu oran kuralı uygulanır.
- Çıkış sütunları: `group_column`, `count`, `mean`, `tne`, `t1_count`, `t2_count`, `result`; gruplar ilk görüldükleri sırayla. `group_column` bu sabit adlardan biriyse girdi geçersizdir. Satırsız tablo: satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütunlar tabloda yoktur ve birbirinden farklıdır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
