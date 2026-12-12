# process-capability-cpk 0.1.0 sözleşmesi

Görev: ölçümler ve şartname sınırlarından grup (karakteristik) başına süreç yeterlilik indekslerini Cp ve Cpk'yı hesaplar. Kaynak: AIAG SPC el kitabı tanımları; σ yerine örneklem standart sapması s (n − 1) kullanılır, alt grup içi σ (R̄/d2) kapsam dışıdır.

Girdi: `{"table": ortak tablo, "value_column": ad, "group_column": ad, "lsl": {"column": ad} | {"constant": ondalık metin}, "usl": {"column": ad} | {"constant": ondalık metin}}`; `group_column` isteğe bağlıdır (yoksa bütün tablo tek grup); başka alan yok; `lsl` ve `usl` nesnelerinde tam olarak birer alan.

- Sınır sütundan veriliyorsa grubun bütün satırlarında sayısal değerce aynı olmalıdır. Her grupta LSL < USL. Sabit sınırlar satır olmasa da doğrulanır.
- Grup başına n ≥ 2. μ = Σx / n; s = √(Σ(x − μ)² / (n − 1)); s = 0 ise girdi geçersizdir.
- Cp = (USL − LSL) / (6s); Cpk = min(USL − μ, μ − LSL) / (3s). Cpk negatif olabilir (ortalama sınır dışında).
- Hesap yolu: μ, varyans V ve Cpk payı kesin kesirdir. Python `decimal` bağlamı prec=50, rounding=ROUND_HALF_EVEN: V = pay/payda bağlam bölmesiyle Decimal'e çevrilir, s = bağlamda karekök; 6s ve 3s bağlamda çarpılır; Cp payı (kesin ondalık) ve Cpk payı (pay/payda bağlam bölmesi) bu çarpımlara bağlamda bölünür.
- Yazım: `mean` kesin μ'dan, `stdev` 50 basamaklı s'den, `cp` ve `cpk` 50 basamaklı sonuçtan 4 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `-1.23445`→`-1.2345`) yuvarlanır ve her zaman 4 kesir basamağıyla yazılır; negatif sıfır yazılmaz (`0.0000`). `n` ondalıksız tam sayı metnidir.
- Çıkış sütunları: `group_column` (verilmişse), `n`, `mean`, `stdev`, `cp`, `cpk`; gruplar ilk görüldükleri sırayla, eşitlik birebir dizgi eşitliği. Satırsız tablo: satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit adların girdi tablosunda bulunması sorun değildir, ama `group_column` sabit adlardan biriyse girdi geçersizdir (çıkış sütunları birbirinden farklıdır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
