"""Model işleyiş tasarımı: ustanın dokuz sayfasının betik hâli (23 Aralık 2026).

Usta: "kurallar sorun.kaldır.=>sadece 9 sayfalık attıgım metni betik olarak yaz.baska bir sey olmasın".

Bu dosyada yalnız sayfalarda yazan vardır. Her bölümün başında geldiği sayfa ve tümce durur. Sayfanın söylemediği
yer doldurulmamıştır: o yer BILMIYORUM verir. Bu betik depodaki başka hiçbir dosyayı çağırmaz; sıklık, tahmin,
vektör hesabı ve sağlayıcı yoktur (Sayfa 1: "Vektör mimarisi değil", "Sıklık yasak"; Sayfa 5: "Sağlayıcı gerekli
midir? -> Değildir (çünkü local)")."""
import threading

BILMIYORUM = "bilmiyorum"

# Sayfa 9: "Tek bir bakış açısı -> x, y, z, t"; "4 farklı iş (görev) => 4 farklı tanımlama (sadece o iş içindir)".
# Sayfa 6: "katmansal olarak (4 adet) kur"; "katmanda 4 beceri = 4 vektör eşlenir".
BAKISLAR = ("x", "y", "z", "t")

# Sayfa 2: "Bugün günlerden ne?" -> data -> "Bugün X günüdür" = deterministik (gramer) sınırları.
# Sayfa 2: "Soru => gramer; cevap şekli => data aktarılır".
# Sayfalarda yazan tek soru ve cevap şekli budur; başka kalıp yazılmadı.
GRAMER = {"Bugün günlerden ne?": "Bugün X günüdür"}


def bilinmeyen_beceri(komut):
    """Sayfa 9: her bakışın işi "sadece o iş içindir"; sayfalar dört işin ne olduğunu söylemiyor."""
    return BILMIYORUM


def bilinmeyen_eslestirici(tanimlar, data):
    """Sayfa 9: "Eşleştirici -> data + 4 bakışı kural mimarisi ile eşleştirir"; Sayfa 6: "eşleştirici = tanımlar".
    Sayfa 8: "K => ne yapmalıyım? => Leibniz + Q". Kural mimarisinin kendisi sayfalarda yazmıyor."""
    return BILMIYORUM


class Model:
    """Sayfa 8: "Mantıksal LM + Skillpack => hızlı adımlar ve yeterli çıktı".
    Sayfa 8: "İşi tek başına hiç kimse yapamaz; uygun alet olmadığı sürece süreç uzar": beceriler ve eşleştirici
    dışarıdan verilen aletlerdir; verilmeyen aletin yeri BILMIYORUM'dur."""

    def __init__(self, beceriler=None, eslestirici=None):
        beceriler = beceriler or {}
        self.beceriler = {b: beceriler.get(b, bilinmeyen_beceri) for b in BAKISLAR}
        self.eslestirici = eslestirici or bilinmeyen_eslestirici
        # Sayfa 3: "Dil yerine yapılan işi puanla"; "Hesaplanan şey: hata / iş".
        self.is_sayisi = 0
        self.hata_sayisi = 0
        # Sayfa 4: "Data => anlık çekilir => hafızada kullanılır"; "Kişi (kullanıcı) öz tanıtması tutulur".
        self.hafiza = {"data": {}, "kullanici": None}

    # ---- Sayfa 8: "Q => ne istiyor? => 4 vektör-beceri".
    # Sayfa 2: "Parça 1, 2, 3, 4 ... => model hedefi tanımlar"; "görevi eş zamanlı işleyebilir".
    # Sayfa 3: "Aynı anda, ama veri sırası yapılır <= adım 1 = adım 2 = adım 3": dört bakış aynı anda başlar,
    # sonuçlar bakış sırasıyla tutulur; öncelik yoktur.
    # Sayfa 6: "Her parça kendi işini yapar"; Sayfa 7: "Her parça alınan komuttan anlamını çözer".
    def q(self, komut):
        tanimlar = {}

        def calis(bakis):
            tanimlar[bakis] = self.beceriler[bakis](komut)

        kollar = [threading.Thread(target=calis, args=(b,)) for b in BAKISLAR]
        for k in kollar:
            k.start()
        for k in kollar:
            k.join()
        return [(b, tanimlar[b]) for b in BAKISLAR]

    # ---- Sayfa 8: "K => ne yapmalıyım? => Leibniz + Q".
    # Sayfa 9: "Eşleştirici -> data + 4 bakışı kural mimarisi ile eşleştirir".
    # Sayfa 4: "Bilmiyorum = konu hakkında olmayan datada iş yapılmaz".
    def k(self, tanimlar, data):
        if data is None:
            return BILMIYORUM
        return self.eslestirici(tanimlar, data)

    # ---- Sayfa 8: "V => nasıl sıralanacak? => Q + K = çıktı".
    # Sayfa 2: "Ana işlemde (toparlama) => birleştirilir"; Sayfa 6: "En son: Sentezleyerek".
    # Sayfa 7: "Sembol 1 + sembol 2 = anlam 1. Sembol 2 + sembol 1 = anlam 2": sıra anlamı değiştirir, bu yüzden
    # parçalar sırası bozulmadan birleştirilir. Birleştirmenin başka kuralı sayfalarda yazmıyor.
    def v(self, tanimlar, yapilacak):
        if yapilacak == BILMIYORUM or any(t == BILMIYORUM for _, t in tanimlar):
            return BILMIYORUM
        return [t for _, t in tanimlar] + [yapilacak]

    # ---- Sayfa 9: "Girdi => komuttur"; "Anlam => çıktıdır".
    # Sayfa 1: "x (girdi) => {parça 1, 2 ... x} -> dağıtık kod -> çıktı".
    def calistir(self, komut, data=None):
        self.is_sayisi += 1
        if data is not None:
            self.hafiza["data"][komut] = data
        # Sayfa 2: soru gramerdeyse cevap şekli gramerden gelir, X'i data doldurur; data yoksa iş yapılmaz (Sayfa 4).
        if komut in GRAMER:
            cikti = BILMIYORUM if data is None else GRAMER[komut].replace("X", str(data))
        else:
            tanimlar = self.q(komut)
            cikti = self.v(tanimlar, self.k(tanimlar, data))
        return cikti

    # ---- Sayfa 3: "Dil yerine yapılan işi puanla. Hesaplanan şey: hata / iş < 98,9. Çıktının doğruluğudur."
    # Hatayı neyin saydığı ve 98,9 sınırının yönü sayfalarda yazmıyor: hata dışarıdan bildirilir, sınır uygulanmaz.
    def hata_bildir(self):
        self.hata_sayisi += 1

    def puan(self):
        if self.is_sayisi == 0:
            return BILMIYORUM
        return {"hata": self.hata_sayisi, "is": self.is_sayisi}
