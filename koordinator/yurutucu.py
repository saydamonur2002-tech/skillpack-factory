"""§10 akış yürütücüsü ve BİLMİYORUM kapısı.

İş yapmaz: eşleştiriciden aday zincirleri alır, her adımı Skill Runner ile çağırır, örneklerle
doğrular. Hata, eksik girdi veya geçersiz başvurudan sonra sonraki adımı çalıştırmaz.
Emin olamadığında tahmin etmez: Bilmiyorum yükseltir.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent
RUNNER = [str(KOK / ".dogrulayici/bin/python"), str(KOK / "runner/skill_runner.py"), "run"]


def runner_ortami(mod):
    ortam = {"SKILL_RUNNER_MOD": mod}
    if "SKILL_RUNNER_PYTHON" in os.environ:
        ortam["SKILL_RUNNER_PYTHON"] = os.environ["SKILL_RUNNER_PYTHON"]
    return ortam


class Bilmiyorum(Exception):
    pass


class AdimHatasi(Exception):
    pass


def jcs(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class Yurutucu:
    def __init__(self, mod="yayin", eslestirici="skillpack-eslestirici"):
        self.mod = mod
        katalog = json.loads((KOK / "katalog/katalog.json").read_text("utf-8"))
        p = next((p for p in katalog["paketler"] if p["name"] == eslestirici), None)
        if p is None:
            raise Bilmiyorum("eşleştirici paketi katalogda yok")
        self.eslestirici = (p["name"], p["version"], p["archive_sha256"])   # sürüm + özetle sabit
        self.cagri_sayisi = 0
        self.onbellek = {}

    def cagir(self, ad, surum, ozet, girdi, onbellek=True):
        """Skill Runner çağrısı. Yalnız kod 0 + başarı gövdesi birlikte gelirse result kullanılır."""
        anahtar = (ad, surum, ozet, jcs(girdi))
        if onbellek and anahtar in self.onbellek:      # §6 belirlenimcilik: aynı girdi aynı bayt
            return self.onbellek[anahtar]
        self.cagri_sayisi += 1
        r = subprocess.run(RUNNER + [ad, surum, ozet], input=jcs(girdi).encode("utf-8"),
                           capture_output=True, env=runner_ortami(self.mod), timeout=30)
        try:
            yanit = json.loads(r.stdout)
        except Exception:
            raise AdimHatasi(f"{ad}: okunamayan yanıt")
        if r.returncode != 0 or yanit.get("ok") is not True:
            raise AdimHatasi(f"{ad}@{surum}: çıkış {r.returncode} {yanit.get('error', {}).get('code')}")
        if onbellek:
            self.onbellek[anahtar] = yanit["result"]
        return yanit["result"]

    def calistir(self, dugum, baslangic, iz, onbellek=True):
        if "baslangic" in dugum:
            if dugum["baslangic"] not in baslangic:
                raise AdimHatasi(f"eksik başlangıç verisi: {dugum['baslangic']}")
            return baslangic[dugum["baslangic"]]
        a = dugum["adim"]
        girdi = {alan: self.calistir(alt, baslangic, iz, onbellek) for alan, alt in sorted(a["girdiler"].items())}
        iz.append(a["paket"])
        sonuc = self.cagir(a["paket"], a["surum"], a["archive_sha256"], girdi, onbellek)
        if a["cikti_alani"] not in sonuc:
            raise AdimHatasi(f"{a['paket']}: çıktı alanı yok: {a['cikti_alani']}")
        return sonuc[a["cikti_alani"]]

    @staticmethod
    def yaz(d):
        if "baslangic" in d:
            return d["baslangic"]
        a = d["adim"]
        ic = ", ".join(f"{k}={Yurutucu.yaz(v)}" for k, v in sorted(a["girdiler"].items()))
        return f"{a['paket']}({ic}).{a['cikti_alani']}"

    def coz(self, uygulama, girdiler, cikti, ornekler, maks_derinlik=4, maks_aday=50, rapor=None):
        """ornekler: [{"girdi": {alan: değer}, "beklenen": değer}, ...]"""
        rapor = rapor if rapor is not None else []
        if not ornekler:
            raise Bilmiyorum("örnek yok: zincir doğrulanamaz, tahmin edilmez")
        try:
            plan = self.cagir(*self.eslestirici, {
                "uygulama": uygulama, "girdiler": girdiler, "cikti": cikti, "maks_derinlik": maks_derinlik,
                "maks_aday": maks_aday, "kabul": "gelistirme" if self.mod == "aday" else "yayin"})
        except AdimHatasi as e:
            raise Bilmiyorum(f"eşleştirici çağrılamadı ({e})")
        if not plan["adaylar"]:
            raise Bilmiyorum(f"'{uygulama}' içinde {girdiler} -> {cikti} zinciri yok")
        gecenler = []
        for aday in plan["adaylar"]:
            durum = "GEÇTİ"
            for o in ornekler:
                try:
                    if self.calistir(aday["plan"], o["girdi"], []) != o["beklenen"]:
                        durum = "kaldı"
                        break
                except AdimHatasi as e:
                    durum = f"durdu ({e})"
                    break
            rapor.append((aday["adim_sayisi"], self.yaz(aday["plan"]), durum))
            if durum == "GEÇTİ":
                gecenler.append(aday)
        if not gecenler:
            ek = " (aday listesi kesildi; daha derin arama gerekebilir)" if plan["kesildi"] else ""
            raise Bilmiyorum(f"{len(plan['adaylar'])} aday zincir bulundu, hiçbiri örneklerle doğrulanmadı{ek}")
        en_kisa = [a for a in gecenler if a["adim_sayisi"] == gecenler[0]["adim_sayisi"]]
        if len(en_kisa) > 1:
            raise Bilmiyorum("belirsiz: eşit uzunlukta birden çok zincir örnekleri geçiyor: "
                             + "; ".join(self.yaz(a["plan"]) for a in en_kisa) + " -> ayırt edici örnek ekleyin")
        secilen = en_kisa[0]
        # §10: hata sonrası durma testi. Başlangıç verisi geçersiz (null) verilir; ilk adım
        # INVALID_INPUT ile durmalı, sonraki hiçbir adım çağrılmamalı.
        iz = []
        once = self.cagri_sayisi
        try:
            self.calistir(secilen["plan"], {k: None for k in girdiler}, iz, onbellek=False)
            raise Bilmiyorum("durma testi: geçersiz başlangıç verisi hata üretmedi")
        except AdimHatasi:
            pass
        if self.cagri_sayisi - once != 1:
            raise Bilmiyorum(f"durma testi: hatadan sonra {self.cagri_sayisi - once - 1} adım daha çalıştı")
        return secilen, {"ornek_sayisi": len(ornekler), "durma_testi": f"ilk adım ({iz[0]}) hatasında durdu"}


def zincir_eseri(secilen, uygulama, girdiler, cikti, dogrulama):
    """Paketler arası zincir ayrı eserdir: adımlar sürüm ve özetle sabit (§10)."""
    adimlar = []

    def topla(d):
        if "adim" in d:
            for alt in d["adim"]["girdiler"].values():
                topla(alt)
            a = d["adim"]
            adimlar.append({"paket": a["paket"], "surum": a["surum"], "archive_sha256": a["archive_sha256"]})
    topla(secilen["plan"])
    return {"tur": "skillpack-zinciri", "durum": "taslak (zincir standardı henüz tanımlı değil)",
            "uygulama": uygulama, "girdiler": girdiler, "cikti": cikti, "plan": secilen["plan"],
            "sabit_adimlar": adimlar, "dogrulama": dogrulama}
