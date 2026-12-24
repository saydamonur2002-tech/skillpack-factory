# Kökses, değinge, kararlı kök

Usta (23 Aralık 2026) bağlantıyı verdi.

| Alan | Değer |
| --- | --- |
| Kitap | Hüseyin Rahmi Göktaş, *Kökses Teorisi – Türkçenin Geleceği*, O Yayınları, 1. baskı, Ekim 2020, İstanbul |
| Erişilen | https://www.scribd.com/document/535469732/ — 130 sayfanın tamamı okundu |
| Telif | Künye: "Bu kitabın yayın hakları O Yayınları'na aittir. Metin, tanıtım ve kaynak gösterme amacı dışında … çoğaltılamaz ve paylaşılamaz." |

Kitabın metni depoya konmadı; aşağıda yalnız kuralın dayandığı tümceler kaynak göstererek alıntılandı.

## Alınan tümceler

1. s. 106-107: "Kelimenin kökündeki ses köksestir, eklerdeki ünlü sesler köksesin okunuşuna uyarlar. Köksesin
   kelimede kapladığı somut alan, kelime sessiz harfle başlıyorsa o harften sonraki ilk hecede, sesli harf ile
   başlıyorsa o harfle okunan hecededir."
2. s. 107: "Değingeler köksesin önünde bulunurlar fakat bir ek değildirler. Köksesle birlikte ortaklaşa bir
   bütün olarak kararlı kökleri oluştururlar."
3. s. 111: "Kararlı kökler yapısal olarak birer şey'dir. Tek hecedir."
4. s. 33: "Birincisi köksesler ve değingelerin ortaklığıyla üç harften oluşan yapıdır … Diğeri ise değingenin
   görünür olmadığı doğrudan köksesten çıkar görünen iki harften oluşan yapıdır."
5. s. 31: "İsimlere, fiillere, kavramlara, bağlaçlara ne varsa hepsine kararlı kökler üzerinden geçilir."
6. s. 111: "…yapısal bütünlükleri söküme kapalıdır, sökülmeye çalışıldığında Türkçeden anlam sahasından çıkarlar."

Kitabın kendi ayırdığı biçimler (kesme imi değingeyi ayırır): b'en, s'en, y'en (yeni), y'er, y'an, k'ap (kapı),
k'an, t'an, s'an, b'an, s'ık, k'ıs, t'ek, b'ek, s'ek, y'ok, y'oğ, ç'oğ, b'il, s'il, g'er; iki harfli: ek, en.
Adını andığı köksesler: -an, -ap, -at, -ek, -en, -er, -eğ, -in, -oğ, -ıs, -eş, -uç.

## Mimaride karşılığı

`beceriler/kokses-ayir`: kök → değinge + kökses = kararlı kök, kalan harfler. Kural 1-4'ün yapısal okuması:
kökses = ilk ünlü + ardındaki ünsüz; değinge = baştaki tek ünsüz; kararlı kök iki ya da üç harf. Büyük harf ses
ayrımı sayılmaz. Yapıya uymayan kök için (`su`, `o`, `ve`, `tren`, `Kur’an`) kararlı kök uydurulmaz.

Kitabın yukarıdaki 23 biçimi testte beklenen olarak kullanıldı (`test_leibniz.py`, `Kokses` sınıfı).

## Kitabın okumaları (usta: "Almadıklarını da al")

Kitabın değingelere, kökseslere ve seslere verdiği okumalar veri olarak alındı: `veri/kokses-okuma.json`. Her kayıt
kitabın kendi sözü ve sayfa numarasıdır; söz değiştirilmedi, birleştirilip yeni anlam kurulmadı.

| Alınan | Kayıt |
| --- | --- |
| Değinge okuması | 9: b' (s. 26), y' (26), k' (28), g' (28), s' (29), n' (29), ş' (30), ç' (30), c' (30) |
| Değinge olmayan | r: "r' değinge olarak bulunmaz, istisnası yoktur." (s. 29) |
| Kökses okuması | 8: -en (s. 19), -ıs (23), -ek (25), -an (29), -er (29), -eş (30), -uç (30), -oğ (48) |
| Adı geçen, okuması yazılmayan kökses | -ap, -at, -eğ, -in |
| Ses türü | sabit: a, e (s. 112); uyumlu: ı, i, u, ü (s. 113); o ve ö iki kümenin de dışında |

Beceriler: `kokses-okuma` (değinge ve köksesin kitaptaki okuması), `ses-turu` (ünlü sabit mi uyumlu mu).
Kitabın okuma yazmadığı her şey için sonuç "bilmiyorum"dur: t', d', m', p' gibi değingeler ve yukarıdaki sekiz
dışındaki bütün köksesler.

Eğitim verisindeki 380 kararlı kökte kapsam: 21'inde hem değinge hem kökses okuması var (`ben`, `sen`, `yer`,
`yan`, `kan`, `san`, `yen`, `kıs`, `bek`, `yoğ` …); 158'inde yalnız değinge; 19'unda yalnız kökses; 182'sinde hiçbiri.

Bu okumalar yazarın yorumudur. Beceri onları aktarır; doğru olduklarını göstermez ve hiçbir kararda kullanılmaz.

**Kitabın metni yine alınmadı.** Künye, tanıtım ve kaynak gösterme dışında çoğaltmayı yasaklıyor; 130 sayfayı
depoya koymak çoğaltmadır. Alıntılar kaynak gösterme sınırında tutuldu.

## Bu beceriler neyi yapmaz (benim sınırlarım; kitap bunları söylemiyor)

- **Türkçe kökenli olanı ayırmaz.** Kitap kararlı kökü Türkçenin yapısı sayar; beceri kuralı her köke aynı
  uygular. `kitap` → `kit`, `mükemmel` → `mük`, `algoritma` → `al` çıkar. Hangi kökün kararlı kök taşıdığını
  söyleyen bir liste kitapta yok.
- **Kaba bir kimliktir.** Farklı kökler aynı kararlı köke iner: `kara`, `karar`, `kare`, `kart`, `karış`, `karşı`
  hepsi `kar`. Eğitim verisinde 814 kök 374 kararlı köke indi.
- Kuram yazarın kendi denemesidir; dilbilimde yerleşik bir çözümleme değildir. Burada yalnız yapısal kuralı
  kullanıldı.
