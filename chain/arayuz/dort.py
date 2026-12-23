"""Dört vektör-beceri: kuralsız hali (usta, 23 Aralık 2026: "Şimdi=>4 beceride ki bütün kural /varsayımları kaldır.").

Ustanın dosyası S8: "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri"; S6: "Katmanda 4 beceri = 4 vektör eşlenir. Her parça kendi
işini yapar."  Dört beceri ustanın filozof adlarıyla tanımladığı yuvalardır. Her birinde ustanın kendi sözü birer
tümcedir (aşağıda, olduğu gibi). Bu tümcelerin dışındaki her şey kaldırıldı, çünkü hepsi Claude'un yazdığı ve
"onay bekliyor" işaretli kural, tablo ya da varsayımdı:

  Wittgenstein  tümce türü kuralları (soru/emir/ünlem sırası, soru sözcükleri, soru eki), tümce türü x kavram türü
                -> işlev tablosu, durak sözcükler, dil kümesi türü -> kavram türü eşlemesi
  Weisgerber    sözcük -> alan tablosu (MASSIVE senaryoları), yön = en çok paylaşılan alan, köke bakma
  Heidegger     belirtme ekli ad = istenen nesne, son sözün dışarıda tutulması, olumsuz emir = karşıt, ilişki tablosu
  Ponty         öznel ifade tablosu, olumlu/olumsuz yön etiketi, öneri tümceleri

Paket arşivleri (chain/dil/katalog/) bu daldan çıkarıldı; eski arayüzün dalında (claude/adoring-babbage-t5q5z7) ve
bu dalın geçmişinde durur. Kural olmadığı için hiçbir vektör sonuç üretmez: her biri "bilmiyorum (kural-yok)" der.
Bir vektöre kural, ustanın verdiği sözle eklenir; burada uydurulmaz.
"""

YUVALAR = [      # ad ve etiket eski arayüzdeki gibidir; kural ustanın sözüdür (19 Aralık 2026, aynen)
    {"ad": "oyun", "etiket": "Wittgenstein (yapı, dil oyunu)",
     "kural": "wittgenstein=>terim basit örnekler ile aktarılır/dilin bir çok kullaım biçim amaclanır.yani kavram "
              "tümceye göre ayrı işleve yönelir/buna dilin oyunu denir.dil herseyi söylemez.aktarılan işi oyunlastırır."},
    {"ad": "anlam", "etiket": "Weisgerber (anlam, yön)",
     "kural": "weisgerber=>dil diıs dünya ile gerçeklik arasında ara dünyadadır.aktarılan tümcenin kavramın anlmaı "
              "diger dillere göre degişkenlik gösterir.evrensel bir orm yoktur.baglama (gramere) göre değişir"},
    {"ad": "nesne", "etiket": "Heidegger (istenen nesne)",
     "kural": "heidegger=>sual hangi nesneyi istiyorsa o verilier.(karsıt olarak aktarılan konut geri yansıtılır) "
              "dil varlığı yansıtır"},
    {"ad": "öznel", "etiket": "Ponty (öznel durum, öneri)",
     "kural": "ponty=>subjektif durum bildiren kavramlar nedensellik dısı tutulur.fenomon dünya görüşü olumsuz "
              "kavrama giderse saglık önerisi sunulur.(kural) .olumlu kavrama giderse (karsıt öneri sunulur(şüphe)"},
]


def vektorler(mesaj):
    """Dört vektör. Uygulama kuralı kalmadığı için her biri sonuç vermez; ustanın sözünü taşır."""
    return {y["ad"]: {"durum": "bilmiyorum", "neden": "kural-yok", "kural": y["kural"]} for y in YUVALAR}


def yazi(ad, r):
    return "bilmiyorum (" + r["neden"] + ")"
