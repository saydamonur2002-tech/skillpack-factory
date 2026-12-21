# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. K(x) = önce `İ` → `i`, `I` → `ı`, sonra `str.lower`. Etiket = columns[0]. Aday sütunlar =
columns[1:]; her aday için K(ad) metninin K(mesaj) içinde alt metin olarak geçip geçmediğine bakıldı. Tam bir aday
geçerse value_column = title = o adın tablodaki yazımı; sıfır ya da birden çok aday INVALID_INPUT.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Alt metin eşlemesi sözcük sınırı tanımaz ve en uzun eşleşmeyi seçmez: `vergi` ve `vergi_orani` sütunları
  `vergi_orani` mesajında ikisi de geçer → INVALID_INPUT (vektör `nested-names`). Sözleşmenin "tam olarak bir
  sütun" kuralı birebir uygulandı.
- `I` → `ı` ön eşlemesi İngilizce kısaltmaları kırar: `ID` → `ıd`, `id` sütunuyla eşleşmez (vektör `id-no-match`).
  Sözleşme metnine uygun; kullanıcı beklentisine aykırı olabilir.
- `str.lower` tam küçük harf eşlemesidir, casefold değildir: `STRASSE` ile `Straße` eşleşmez. Vektöre konmadı.
- Boşluk, noktalama ve Unicode normalleştirme (NFC/NFD) yapılmaz; bileşik ve ayrık yazılmış aynı harf eşleşmez.
  Vektöre konmadı.
- Mesajın uzunluğu kod noktasıyla sayılır (JSON Schema `maxLength`); 2000 × `ş` benzeri mesaj 3995 bayt da olsa
  geçerlidir.
- Sütun adları yalnız `columns` içinde benzersizdir; K altında aynı olan iki ad (`Vergi`, `vergi`) ikisi de geçer ve
  INVALID_INPUT verir. Vektöre konmadı.
- Hücreler metin olmalıdır (ortak tablo); sayı tipli hücre ya da kısa satır INVALID_INPUT. Hücre içeriği
  denetlenmez.

## inflected-word
Sözleşme örneği: columns `mukellef`, `matrah`, `vergi`; mesaj `Vergileri grafikle göster` → K
`vergileri grafikle göster`. `matrah` geçmez, `vergi` geçer (`vergi|leri`) → mukellef / vergi / vergi.

## multiword-name
columns `Bölge`, `Satış Tutarı`, `Adet`; mesaj `Bölgelere göre satış tutarı` → K `bölgelere göre satış tutarı`.
K(`Satış Tutarı`) = `satış tutarı` geçer; K(`Adet`) = `adet` geçmez; `Bölge` ilk sütun, sayılmaz →
Bölge / Satış Tutarı / Satış Tutarı (başlık büyük harfleriyle).

## values-ignored
columns `ay`, `gelir`, `gider`; hücreler `x`, ``, `1,5`, `abc`; mesaj `Gider grafiği` → K `gider grafiği`;
`gelir` geçmez, `gider` geçer → ay / gider / gider.

## row-count
1 satır: columns `a`, `b`, satır [`x`, `y`], mesaj `b` → a / b / b (aynı vektör 2 sütun ve 1 karakterlik mesaj).
200 satır: columns `kod`, `tutar`, satır i = [`k{i}`, `{i}`], i = 0…199; mesaj `Tutar` → K `tutar` → kod / tutar /
tutar.

## message-length
1 karakter: yukarıdaki `b` vektörü. 2000 karakter: 1995 × `ş` + `vergi` (2000 kod noktası); sözleşme örneğinin
tablosu; `matrah` geçmez, `vergi` geçer → mukellef / vergi / vergi.

## column-count
2 sütun: `a`, `b` vektörü (etiket `a`, tek aday `b`).

## dotted-i
columns `bölge`, `ihracat`, `ithalat`; mesaj `İHRACAT grafiği` → İ → i: `iHRACAT grafiği` → küçük harf
`ihracat grafiği`. `ihracat` geçer, `ithalat` geçmez → bölge / ihracat / ihracat.

## dotless-i
columns `ürün`, `ıskonto`, `indirim`; mesaj `ISKONTO oranı` → I → ı: `ıSKONTO oranı` → `ıskonto oranı`.
`ıskonto` geçer, `indirim` geçmez → ürün / ıskonto / ıskonto.

## first-column-ignored
columns `ürün`, `adet`; mesaj `ürün adet grafiği`: `ürün` geçer ama ilk sütundur; tek aday `adet` geçer →
ürün / adet / adet.
