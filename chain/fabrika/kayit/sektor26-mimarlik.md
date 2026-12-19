# Sektör 26: Mimarlık

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| floor-area-ratio-check | 39 | TAKS = taban / parsel, KAKS = inşaat / parsel, 4 basamak; sınırlar satır başına sütun; sınıra eşitlik uygun; karşılaştırma kesin değerle |
| stair-dimension-check | 40 | r = H/n, 2r + g, Blondel aralığı iki parametre (uçlar dahil), 2 basamak; n tam sayı değerli ≥ 1; karşılaştırma kesin değerle |
| polygon-area | 40 | Gauss formülü; köşe sırası satır sırası; en az 3 köşe; kendini kesen çokgen denetlenmez; yeni tablo [kimlik, area] döner |
| egress-width-calc | 40 | Genişlik = yük × mm/kişi, en küçük genişlikle büyüğü; yük sütundan (alandan hesap kapsam dışı); yuvarlama yok |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

026-01 TAKS/KAKS denetimi, 026-02 alan çizelgesi, 026-03 otopark, 026-04 merdiven, 026-05 bina alanı,
026-06 ısı yalıtımı (U değeri), 026-07 kaçış yolu, 026-08 hizmet bedeli (kademeli), 026-09 çatı alanı, 026-10 revizyon takibi.

Taramadan sapma:
- 026-05: table-group-sum çıkarıldı. polygon-area yalnız [kimlik, alan] döndürüyor; gruplama her grubu tek satır yapardı.
- 026-10: table-group-count anahtarı [proje, dönüş günü]; yalnız projeye göre sayılsaydı gün farkı düşer, date-diff-days adımı boşa giderdi.

## Bozuk veri durdurma

- 026-01 parsel alanı 0 → `denetle`.
- 026-04 rıht sayısı 17.5 → `denetle`.
- 026-05 iki köşeli çokgen → `alan`.

Kalite kapısı GECTI: 026-01, 026-04, 026-05.

## Açık noktalar (usta kararı)

- 026-03 otopark: table-column-round yalnız half_up yapar, yukarı tamamlamaz (8.2 → 8, tavan 9). Yönetmelik kesirli ihtiyacı yukarı tamamlıyorsa zincir eksik sayı verir; bir tavan becerisi ya da round'a kip eklenmesi gerekir. Ayrıca iki aşamalı yuvarlama (8 basamak, sonra 0) kuramsal çift yuvarlama riski taşır.
- polygon-area: kapanış köşesi yinelenirse köşe sayısına katılır; (P, Q, P) 3 köşe sayılıp alan 0 verir.
- egress-width-calc: yük alan/kişi başı alandan hesaplanmıyor; ayrı beceri gerekebilir.
- floor-area-ratio-check: taban alanının inşaat alanından büyük olması denetlenmez.
- Bütün parsel, sınır, merdiven, koordinat, katman, yük, ücret kademesi ve tarih verileri uydurma örnektir; imar ve yangın yönetmeliği, IBC/NFPA tablolarından değer alınmadı.
