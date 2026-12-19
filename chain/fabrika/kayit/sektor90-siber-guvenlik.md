# Sektör 90: Siber güvenlik

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cvss31-base-score | 40 | İstek alanları table, vector_column, score_column, severity_column. Vektör "CVSS:3.1/" önekli; sekiz taban metriği tam bir kez, sıra serbest; eksik, yinelenen, zamansal/çevresel metrik (E:X dahil), küçük harf ve boşluk geçersiz; tek kötü vektör bütün girdiyi geçersiz yapar (hesaplayıcı). Kesin kesirle hesap, Roundup Ek A tamsayı yöntemi. Çıktı tek kesir basamaklı skor ve sabit İngilizce düzey (None, Low, Medium, High, Critical). ISS, Impact, Exploitability ayrı yazılmıyor. Kaynak: FIRST CVSS v3.1 belirtimi (atıf ve ağırlıklar bellekten, doğrulanmadı). |
| cve-id-validate | 40 | İstek alanları table, cve_column, valid_label, invalid_label, status_column, year_column, sequence_column. Büyük harf "CVE-", yıl 4 hane ve ≥ 1999 (üst sınır yok, saat kullanılmaz), sıra 4 hane serbest (0000 dahil) ya da 5–19 hane baştaki sıfırsız. Denetleyici: bozuk kimlik yalnız o satırda geçersiz etiketi alır, yıl ve sıra boş kalır. Sıra metin yazılır (0042). Gerçek kayıt olup olmadığına bakılmaz. Kaynak: CVE Programı kimlik sözdizimi (atıf bellekten, doğrulanmadı). |
| ip-in-cidr | 39 | İstek alanları table, address_column, blocks [{cidr, label}] (en az 1), no_match_label, label_column, match_column. Yalnız IPv4, subnet-calc dilbilgisi; konak bitleri dolu blok maskelenir; en uzun önek eşleşmesi, liste sırası etkisiz. Normalize hâli aynı iki blok ya da blok etiketine eşit no_match_label geçersiz. Geçersiz adres bütün girdiyi geçersiz yapar. Eşleşme yoksa no_match_label ve boş blok hücresi. Kaynak: RFC 4632 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 090-01 CVSS taban skoru | oku → cvss31-base-score → sort (skor, decimal, desc) → xlsx | ESIT |
| 090-02 Zafiyet yaşlandırma | oku → date-diff-days (sabit bugün) → bucketize (30, 90, 180) → group-count [kova, önem] → xlsx | ESIT |
| 090-03 Log analizi | oku → group-count [olay] → sort (decimal, desc) → xlsx | ESIT |
| 090-04 CVE kimliği doğrulama | oku → cve-id-validate → xlsx | ESIT |
| 090-05 Olay müdahale süresi | oku → date-diff-days → column-stats (2 basamak) → xlsx | ESIT |
| 090-06 Varlık bazlı risk skoru | oku ×2 → join [varlik] → multiply (2 basamak) → sort (decimal, desc) → xlsx | ESIT |
| 090-07 Yama uyum oranı | oku → (group-count ∥ filter guncel → group-count) → join → divide (4 basamak) → threshold-flag (lower 0.8) → xlsx | ESIT |
| 090-08 Oturum açma anomalisi | oku → timestamp-to-shift → group-count [kullanıcı, vardiya günü, vardiya] → threshold-flag (upper 3) → xlsx | ESIT |
| 090-09 IP aralığı eşleştirme | oku → ip-in-cidr (5 blok istekte) → xlsx | ESIT |
| 090-10 Yama önceliği kuyruğu | oku → cvss31-base-score → sort (skor, decimal, desc) → xlsx | ESIT |

Sapma ve veri notları:
- 090-04: xlsx'te sayı sütunu yok; yıl ve sıra metin kalır (0042, 0000 baştaki sıfırla), geçersiz satırda boş.
- 090-05: column-stats ortanca vermiyor; çıktı count, min, max, mean, stdev.
- 090-07: katalog zinciri tek group-count ile kurulamıyor; iki dal, table-filter-rows ve table-join eklendi. Hiç güncel varlığı olmayan grup (Lab) iç birleşimde düşüyor ve tabloda görünmüyor (en kötü durum kayboluyor). Eşiğe tam eşit oran ok alıyor.
- 090-08: group-count anahtarına vardiya günü eklendi (küçük sapma); yoksa farklı günlerin aynı vardiyası tek grupta sayılırdı. 00:00 Gece vardiyasında, önceki güne yazılıyor.
- 090-09: eşleşmeyen satırın blok hücresi boş metin olarak xlsx'e gidiyor.
- 090-10: sınır skorları 3.9, 4.0, 6.9, 7.0, 8.9, 9.0 ve beş düzeyin hepsi veride var.
- Veriler uydurma; CVE kimliklerinde yalnız 2099, 1999 ve 1998 yılları; adresler yalnız RFC 5737 ve RFC 1918 aralıklarından. Çıktılar güvenlik denetimi, sızma testi raporu, uyum belgesi, olay müdahale raporu ya da resmî zafiyet değerlendirmesi değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Sonuç |
|---|---|---|
| 090-01 | VR-11 vektörüne "/E:X" eklendi (zamansal metrik) | durdu: skorla (cvss31-base-score) |
| 090-09 | VR-41 10.40.3.17 → 10.40.3.256 | durdu: esle (ip-in-cidr) |
| 090-04 | VR-41 CVE-2099-0042 → CVE-2099-042 (3 haneli sıra) | tamamlandı; satır "gecersiz", yıl ve sıra boş (tasarım gereği) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Üç becerinin kaynakları ve CVSS ağırlıkları bellekten, doğrulanmadı.
- cvss31-base-score: bu ağırlıklarla hiçbir taban vektörde Roundup saf tavandan ayrışmıyor (2592 vektör tarandı); fark yalnız sayısal örnekle gösterilebildi. Skor 0.1–1.5 hiç oluşmuyor. Düzey etiketleri sabit İngilizce; CVSS 3.0, 4.0 ve zamansal/çevresel skor kapsam dışı.
- cve-id-validate: yıl üst sınırı yok (gelecek yıl geçerli); U+200B gibi isspace sayılmayan görünmez karakterler geçerli ad ve etiket sayılıyor.
- ip-in-cidr: blok sayısına sınır yok (yalnız girdi boyutu); IPv6 kapsam dışı.
- Join sessiz düşürme yine en kritik grubu gizliyor (090-07 Lab, 090-06 VR-17); dış birleşim yok.
- group-count'tan sonra group-sum yok; sıfır sayımlı grup hiçbir becerinin çıktısında görünmüyor.
- column-stats ortanca vermiyor.
- password-policy-check katalogda bu sektöre bağlı ama hiçbir uygulamada kullanılmıyor.
