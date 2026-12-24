"""rar-baglanir: istenen parçalar sağlanan bütüne bağlanır mı?

Girdi : {"istenen": [parça, ...], "saglanan": [parça, ...]} (ikisi de sırasıyla; sağlanan en az bir parça)
Sonuç : {"baglanir": true | false, "eksik": [sağlananda sırasıyla bulunamayan ilk istenen parça] | []}
Kural : (RAR ilkesi: her parça 1, tek bağ yan yana gelme) istenen, parçalarının hepsi sağlananın içinde aynı
        sırayla geçiyorsa bağlanır; arada başka parça olabilir. Yinelenen parça, sağlananda o kadar kez ve o sırada
        geçmelidir. Parça yalnız tam eşitlikle tanınır; değer, ağırlık, sayı, yakınlık ya da kısmi bağlanma yoktur.
        Boş istenen her bütüne bağlanır.
        Not: bu karar, kaldırılan Leibniz bölünme kuralının (asal çarpımı böler VE sıra korunur) verdiği kararla
        aynıdır; sıra korunuyorsa çarpım zaten böler (rar/RAR.md).
"""


def _dizi(d, bos_olur):
    return isinstance(d, list) and (bos_olur or d) and all(isinstance(p, str) and p for p in d)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"istenen", "saglanan"} \
            or not _dizi(request["istenen"], True) or not _dizi(request["saglanan"], False):
        raise ValueError("istek")
    kalan = iter(request["saglanan"])
    for parca in request["istenen"]:
        if parca not in kalan:
            return {"baglanir": False, "eksik": [parca]}
    return {"baglanir": True, "eksik": []}
