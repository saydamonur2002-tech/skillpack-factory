# single-machine-schedule 0.1.0 sözleşmesi

Görev: tek makinede tablodaki satır sırasıyla, beklemesiz ve kesintisiz işlenen işlerin başlangıç, bitiş, gecikme (lateness) ve geç kalma (tardiness) sürelerini hesaplar.

Girdi: `{"table": ortak tablo, "processing_column": ad, "due_column": ad, "start": ondalık metin}`; `start` isteğe bağlıdır, yoksa `0`; başka alan yok; iki sütun adı farklıdır.

- İşlem sırası tablodaki satır sırasıdır; beceri sıralama yapmaz (EDD/SPT sıralaması önceki adımın işidir). Zaman, girdideki birimde sayıdır; tarih değildir.
- İşlem süresi ≥ 0, teslim zamanı ≥ 0, `start` ≥ 0. `start` satır olmasa da doğrulanır.
- S1 = `start`, Si = C(i−1); bitiş Ci = Si + pi. Gecikme Li = Ci − di (negatifse iş erken biter). Geç kalma Ti = max(0, Li). Örnek: `start` 0, (p, d) = (3, 5), (4, 6) → S 0, 3; C 3, 7; L −2, 1; T 0, 1.
- Çıkış: girdi sütunları ve satır sırası aynen; sona sabit adlı `start_time`, `completion_time`, `lateness`, `tardiness` eklenir. Değerler kesindir, en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `7.50`→`7.5`, `4.0`→`4`); negatif sıfır yazılmaz.
- Bir sonuç 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız dört sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; dört sabit çıkış adı tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
