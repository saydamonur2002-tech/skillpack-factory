/* sor_leibniz <sozluk.txt> <ilke.txt> [donut 0|1]: stdin'den satir satir sual okur (her dilde). LEIBNIZ okuyucu.
   Sozluk hafizadadir (hafiza/leibniz/sozluk.txt); program ona yazmaz, yalnizca usta ekler.
   Her ozellik bir asal sayidir. Sualdeki her bilinen ifade kendi ozelliklerini getirir;
   sualin sayisi L = bulunan ozelliklerin carpimidir. Bir is, kendi etiketi L'yi tam bolerse (etiket | L) tutar.
   Cevabi kok cekirdegi (kok_beceri.h, muhurlu, degismeden) uretir, dogrular, kapidan gecirir.
   Derece gizlenmez:  K = sozluk onayli ve sualdeki her sozcuk biliniyor
                      Z = taklit: sozluk onay bekliyor ya da sualde bilinmeyen sozcuk var (nedeni yazilir)
                      B = bilmiyorum (engel, is yok, birden cok is, sayi eksik/fazla, kapsam disi, antinomi)
   Model, ogrenme, olasilik yok; yalnizca bayt karsilastirma ve tam sayi carpma/bolme. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#include "sual.h"          /* yalnizca duzle(): kucuk harfe indirme. sual.h degismez. */

#define AZAMI 4096
/* tur: 0 soz (sozluk), 1 engel, 2 alan sozcugu (Weisgerber), 3 notr (alanda, isi degistirmez), 4 nesne (Heidegger),
   5 oznel durum (Merleau-Ponty: kavram "olumsuz" ya da "olumlu") */
typedef struct { char dil[8]; char ifade[160]; size_t n; uint64_t oz; int engel, tur, parca; char kavram[24]; } Giris;
/* YAPI (Wittgenstein): sayinin rolu kullanimdaki isaretinden. yer: 0 sonek (kesmeden sonraki ek), 1 once (sayidan hemen
   once gelen ifade), 2 sonra (sayidan hemen sonra gelen ifade). rol: 0 bolunen, 1 bolen. */
typedef struct { char dil[8]; int rol, yer; char ifade[64]; size_t n; } Rol;
static Rol R[512]; static int RN; static char NEGATIF = 0;
enum { P_HEPSI = 0, P_BOLUM, P_KALAN, P_ENBUYUK, P_ENKUCUK };
static const char *P_AD[] = {"", "bolum", "kalan", "enbuyuk", "enkucuk"};
static Giris G[AZAMI]; static int GN;
static char OZ_AD[64][24]; static uint64_t OZ_ASAL[64]; static int OZN;
static uint64_t IS_ETIKET[3]; static const char *IS_AD[3] = {"bolme", "ebob", "carpan"};
static char BITISIK[32][8]; static int BN;
typedef struct { int arti; char dil[8]; char cumle[400]; } Oneri; static Oneri ON[64]; static int ONN;
typedef struct { int duygu; char dil[8]; char cumle[400]; } NOneri; static NOneri NO[32]; static int NON;   /* noktalama onerileri */
static const char *DUYGU_AD[4] = {"vurgu", "soru", "tereddut", "saskinlik"};
static int OZ_EKSI, OZ_ARTI; static char KUME[8];   /* son okunan sualin oznel durumu ve kumesi (dili) */
static int ONAYLI = 1;   /* hafizadaki dort dosyanin hepsi "onaylandi" ise 1 */

static uint64_t ozellik(const char *ad) {
    for (int i = 0; i < OZN; i++) if (!strcmp(OZ_AD[i], ad)) return OZ_ASAL[i];
    return 0;
}
static int bitisik_mi(const char *dil) {
    for (int i = 0; i < BN; i++) if (!strcmp(BITISIK[i], dil)) return 1;
    return 0;
}

/* UTF-8 kod noktasi */
static uint32_t kn(const unsigned char *p, int *u) {
    if (p[0] < 0x80) { *u = 1; return p[0]; }
    if ((p[0] & 0xE0) == 0xC0 && p[1]) { *u = 2; return ((p[0] & 0x1F) << 6) | (p[1] & 0x3F); }
    if ((p[0] & 0xF0) == 0xE0 && p[1] && p[2]) { *u = 3; return ((p[0] & 0x0F) << 12) | ((p[1] & 0x3F) << 6) | (p[2] & 0x3F); }
    if ((p[0] & 0xF8) == 0xF0 && p[1] && p[2] && p[3]) { *u = 4; return ((p[0] & 0x07) << 18) | ((p[1] & 0x3F) << 12) | ((p[2] & 0x3F) << 6) | (p[3] & 0x3F); }
    *u = 1; return p[0];
}
/* rakam: ASCII, Arap-Hint, Fars, Devanagari, Bengal, Tay */
static int rakam(uint32_t c) {
    static const uint32_t bas[] = {'0', 0x660, 0x6F0, 0x966, 0x9E6, 0xE50};
    for (int i = 0; i < 6; i++) if (c >= bas[i] && c <= bas[i] + 9) return (int)(c - bas[i]);
    return -1;
}
static int imi(uint32_t c) {   /* bosluk ve noktalama */
    if (c < 0x80) return !((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) && rakam(c) < 0;
    return c == 0xA0 || c == 0x60C || c == 0x61B || c == 0x61F || c == 0x964 || c == 0x965 || c == 0x2019
        || (c >= 0x2000 && c <= 0x206F) || (c >= 0x3000 && c <= 0x303F) || (c >= 0xFF01 && c <= 0xFF0F)
        || (c >= 0xFF1A && c <= 0xFF20) || c == 0x37E || c == 0x387;
}
static int harf(uint32_t c) { return !imi(c) && rakam(c) < 0; }
static uint32_t onceki(const unsigned char *m, size_t i) {
    if (i == 0) return ' ';
    size_t j = i - 1; while (j > 0 && (m[j] & 0xC0) == 0x80) j--;
    int u; return kn(m + j, &u);
}

/* ---------- OYUN (Wittgenstein, Onur 19 Ara: "terim basit ornekler ile aktarilir / dilin bir cok kullanim bicimi
   amaclanir. yani kavram tumceye gore ayri isleve yonelir / buna dilin oyunu denir. dil herseyi soylemez. aktarilan isi
   oyunlastirir"). Bir oyun = tumcenin kalibi: sozcukler, isaretler ve sayi yerleri sirasiyla ("#" ekli sayi "#'").
   Oyunun islevi (is, sorulan parca) ve sayi yerlerinin rolu (bolunen, bolen) onayli orneklerden cikarilir:
   ornegin cevabini kok cekirdegi hangi is, sira ve parcayla uretiyorsa oyunun anlami odur; ayni oyunun ornekleri
   kesistirilir. Rol, sayi yerinin ekiyle birlikte ogrenilir (ayni ek baska oyunda baska rol olabilir).
   SECIM (benim): kalip tam esit olmali; yeni kalip bilmiyorum. ---------- */
#define OYUN_AZAMI 1024
typedef struct { int yuva; char ek[16]; int rol; } OyunEk;           /* rol 0 bolunen, 1 bolen, -2 celiski */
typedef struct { char dil[8]; char sekil[640]; unsigned anlam; int ornek, uretilen; OyunEk ek[64]; int en; } Oyun;
typedef struct { int oyun; char ek[2][16]; unsigned sira[5]; } OrnekKayit;   /* bolme icin parca basina eslesen siralar */
static Oyun OY[OYUN_AZAMI]; static int OYN; static OrnekKayit OK_[4096]; static int OKN; static int ORNEK_TOP, ORNEK_RET, ORNEK_KAPSAM;
static char OYUN_DIL[16][8]; static int ODN;

/* tumcenin kalibi: sayi -> "#" ya da "#'" (kesmeden sonra ek varsa), harf dizisi -> sozcuk (ic kesme dahil),
   oteki her isaret tek. Bosluk ayirir. */
static void sekil_cikar(const char *m, size_t n, char *sk, size_t skn, uint64_t *sayi, char ek[][16], int *ns, int *tas) {
    const unsigned char *u8 = (const unsigned char *)m; size_t w = 0; *ns = 0; *tas = 0; sk[0] = 0;
    for (size_t i = 0; i < n; ) {
        int u; uint32_t c = kn(u8 + i, &u);
        if (c == ' ' || c == '\t') { i += u; continue; }
        if (w && w + 1 < skn) sk[w++] = ' ';
        if (rakam(c) >= 0) {
            uint64_t v = 0; int t = 0;
            while (i < n) { c = kn(u8 + i, &u); int d = rakam(c); if (d < 0) break; if (v > (UINT64_MAX - d) / 10) t = 1; v = v * 10 + d; i += u; }
            char e[16] = ""; size_t en_ = 0;
            if (i + 1 < n && m[i] == '\'' && harf(kn(u8 + i + 1, &u))) {
                i++; while (i < n) { c = kn(u8 + i, &u); if (!harf(c)) break; if (en_ + u < sizeof e) { memcpy(e + en_, m + i, u); en_ += u; e[en_] = 0; } i += u; }
            }
            if (*ns < 8 && !t) { sayi[*ns] = v; strcpy(ek[*ns], e); (*ns)++; } else *tas = 1;
            const char *tk = en_ ? "#'" : "#"; size_t l = strlen(tk); if (w + l < skn) { memcpy(sk + w, tk, l); w += l; }
        } else if (harf(c)) {
            while (i < n) {
                c = kn(u8 + i, &u);
                if (harf(c)) { if (w + u < skn) { memcpy(sk + w, m + i, u); w += u; } i += u; continue; }
                if (m[i] == '\'' && i + 1 < n && harf(kn(u8 + i + 1, &u))) { if (w + 1 < skn) sk[w++] = '\''; i++; continue; }
                break;
            }
        } else {
            /* NOKTALAMA kalipta sayilmaz (Onur 19 Ara: "olur"): duygu yukleyen dizi (! , ikinci ?, ..., ?!) ve tumcenin
               sonundaki tek isaret kaliptan cikar; sayi icindeki nokta (3.069) ve tumce ortasindaki tek ? ya da . kalir. */
            size_t j = i; int ue = 0, us = 0, nk = 0, el = 0;
            while (j < n) {
                if (m[j] == '!') ue++; else if (m[j] == '?') us++; else if (m[j] == '.') nk++;
                else if (j + 2 < n && u8[j] == 0xE2 && u8[j + 1] == 0x80 && u8[j + 2] == 0xA6) { el++; j += 3; continue; }
                else break;
                j++;
            }
            if (j > i) {
                int sayi_ici = !ue && !us && !el && nk == 1 && i > 0 && j < n && rakam(onceki(u8, i)) >= 0 && rakam(kn(u8 + j, &u)) >= 0;
                size_t k = j; while (k < n && (m[k] == ' ' || m[k] == '\t')) k++;
                int duygu = ue || us > 1 || el || nk >= 3;
                if (!sayi_ici && (duygu || k >= n)) { if (w && sk[w - 1] == ' ') w--; i = j; continue; }
                for (size_t t = i; t < j; t++) { if (t > i && w + 1 < skn) sk[w++] = ' '; if (w + 1 < skn) sk[w++] = m[t]; }
                i = j; continue;
            }
            if (w + u < skn) { memcpy(sk + w, m + i, u); w += u; } i += u;
        }
    }
    sk[w < skn ? w : skn - 1] = 0;
}
/* bir isin bir parcasinin degerleri, kok cekirdeginin sonucundan */
static void degerler(int is, int parca, const Sonuc *s, char *o, size_t on) {
    size_t w = 0; o[0] = 0;
    if (is == IS_BOLME && parca == P_BOLUM) snprintf(o, on, "%" PRIu64, s->c[0]);
    else if (is == IS_BOLME && parca == P_KALAN) snprintf(o, on, "%" PRIu64, s->c[1]);
    else if (is == IS_BOLME) snprintf(o, on, "%" PRIu64 " %" PRIu64, s->c[0], s->c[1]);
    else if (is == IS_EBOB) snprintf(o, on, "%" PRIu64, s->c[0]);
    else if (parca == P_ENBUYUK) snprintf(o, on, "%u", s->carpan[s->adet - 1]);
    else if (parca == P_ENKUCUK) snprintf(o, on, "%u", s->carpan[0]);
    else for (uint32_t k = 0; k < s->adet && w < on; k++) w += snprintf(o + w, on - w, k ? " %u" : "%u", s->carpan[k]);
}
static const int ADAY_PARCA[3][3] = {{P_HEPSI, P_BOLUM, P_KALAN}, {P_HEPSI, -1, -1}, {P_HEPSI, P_ENBUYUK, P_ENKUCUK}};
static void oyun_ornek(const char *dil, const char *cevap, const char *sual) {
    char m[4096], sk[640], ek[8][16]; uint64_t sayi[8]; int ns, tas; ORNEK_TOP++;
    size_t n = duzle(sual, m, sizeof m); sekil_cikar(m, n, sk, sizeof sk, sayi, ek, &ns, &tas);
    unsigned bit = 0, sira[5] = {0}; int turetti = 0;
    if (!tas && (ns == 1 || ns == 2)) for (int is = 0; is < 3; is++) {
        if ((is == IS_CARPAN) != (ns == 1)) continue;
        for (int r = 0; r < (is == IS_BOLME ? 2 : 1); r++) {
            uint64_t a = sayi[0], b = ns == 2 ? sayi[1] : 0; if (r) { uint64_t z = a; a = b; b = z; }
            Sonuc s = kok_beceri(is, a, b, 0); if (s.durum != TURETILDI) continue; turetti = 1;
            for (int q = 0; q < 3; q++) { int p = ADAY_PARCA[is][q]; if (p < 0) continue;
                char o[512]; degerler(is, p, &s, o, sizeof o);
                if (!strcmp(o, cevap)) { bit |= 1u << (is * 5 + p); if (is == IS_BOLME) sira[p] |= 1u << r; } }
        }
    }
    if (!bit && !turetti) { ORNEK_KAPSAM++; return; }   /* kokun kapsami disinda (ornegin 32 biti asan sayi): ornek ne kurar ne bozar */
    if (!bit) ORNEK_RET++;     /* kok baska bir cevap uretiyor: karsi ornek, oyunun anlami kesisimle bosalir */
    int g = -1; for (int i = 0; i < OYN; i++) if (!strcmp(OY[i].dil, dil) && !strcmp(OY[i].sekil, sk)) g = i;
    if (g < 0) { if (OYN >= OYUN_AZAMI) return; g = OYN++; memset(&OY[g], 0, sizeof OY[g]); snprintf(OY[g].dil, 8, "%.7s", dil); strcpy(OY[g].sekil, sk); OY[g].anlam = ~0u; }
    OY[g].anlam &= bit; OY[g].ornek++; OY[g].uretilen += bit != 0;
    if (OKN < 4096) { OK_[OKN].oyun = g; strcpy(OK_[OKN].ek[0], ek[0]); strcpy(OK_[OKN].ek[1], ns == 2 ? ek[1] : ""); memcpy(OK_[OKN].sira, sira, sizeof sira); OKN++; }
}
static void oyun_ek_koy(Oyun *o, int yuva, const char *ek, int rol) {
    for (int i = 0; i < o->en; i++) if (o->ek[i].yuva == yuva && !strcmp(o->ek[i].ek, ek)) { if (o->ek[i].rol != rol) o->ek[i].rol = -2; return; }
    if (o->en < 64) { o->ek[o->en].yuva = yuva; strcpy(o->ek[o->en].ek, ek); o->ek[o->en++].rol = rol; }
}
static int oyun_rol(const Oyun *o, int yuva, const char *ek) {
    for (int i = 0; i < o->en; i++) if (o->ek[i].yuva == yuva && !strcmp(o->ek[i].ek, ek)) return o->ek[i].rol;
    return -1;
}
static void oyun_hazirla(void) {                          /* rolleri, kesisen anlamla ornekten cikar */
    for (int k = 0; k < OKN; k++) {
        Oyun *o = &OY[OK_[k].oyun]; unsigned s = 0;
        for (int p = 0; p < 5; p++) if (o->anlam & (1u << (IS_BOLME * 5 + p))) s |= OK_[k].sira[p];
        if (s != 1 && s != 2) continue;                   /* sira belirsiz ya da bolme degil */
        oyun_ek_koy(o, 0, OK_[k].ek[0], s == 1 ? 0 : 1); oyun_ek_koy(o, 1, OK_[k].ek[1], s == 1 ? 1 : 0);
    }
    for (int g = 0; g < OYN; g++) if (OY[g].anlam) {
        int v = 0; for (int i = 0; i < ODN; i++) if (!strcmp(OYUN_DIL[i], OY[g].dil)) v = 1;
        if (!v && ODN < 16) strcpy(OYUN_DIL[ODN++], OY[g].dil);
    }
}
static void sozluk_yukle(const char *yol) {
    FILE *f = fopen(yol, "r"); if (!f) { fprintf(stderr, "sozluk acilamadi: %s\n", yol); exit(2); }
    char s[2048], a[64], b[160]; int ilk = 1;
    while (fgets(s, sizeof s, f)) {
        s[strcspn(s, "\r\n")] = 0;
        if (!s[0] || s[0] == '#') continue;
        if (ilk) { if (strcmp(s, "onaylandi")) ONAYLI = 0; ilk = 0; continue; }
        uint64_t p; int n = 0;
        if (sscanf(s, "ozellik %23s %" SCNu64, a, &p) == 2 && OZN < 64) { strcpy(OZ_AD[OZN], a); OZ_ASAL[OZN++] = p; }
        else if (!strncmp(s, "is ", 3) && sscanf(s + 3, "%15s %n", a, &n) == 1) {
            for (int k = 0; k < 3; k++) if (!strcmp(a, IS_AD[k])) {
                uint64_t e = 1; char *t = strtok(s + 3 + n, " ");
                for (; t; t = strtok(0, " ")) { uint64_t q = ozellik(t); if (q) e *= q; }
                IS_ETIKET[k] = e;
            }
        }
        else if (!strncmp(s, "ornek ", 6)) {                         /* ornek <dil> <cevap>\t<sual> (Wittgenstein: dil oyunu) */
            char *t = strchr(s, '\t'); int k = 0; if (!t || sscanf(s + 6, "%7s %n", a, &k) != 1) continue;
            *t = 0; oyun_ornek(a, s + 6 + k, t + 1);
        }
        else if (sscanf(s, "bitisik %7s", a) == 1 && BN < 32) strcpy(BITISIK[BN++], a);
        else if (sscanf(s, "negatif %c", &NEGATIF) == 1) ;
        else if (!strncmp(s, "rol ", 4) && RN < 512) {                     /* rol <dil> <bolunen|bolen> <sonek|once|sonra> <ifade> */
            Rol r = {0}; char rl[16], yr[16];
            if (sscanf(s + 4, "%7s %15s %15s %n", r.dil, rl, yr, &n) != 3) continue;
            r.rol = !strcmp(rl, "bolen"); r.yer = !strcmp(yr, "sonek") ? 0 : !strcmp(yr, "once") ? 1 : 2;
            if (strlen(s + 4 + n) >= 64) continue;
            strcpy(b, s + 4 + n); r.n = duzle(b, r.ifade, sizeof r.ifade);
            if (r.n) R[RN++] = r;
        }
        else if (!strncmp(s, "oneri ", 6)) {                         /* oneri <olumsuz|olumlu|vurgu|soru|tereddut|saskinlik> <dil> <cumle> */
            char yon[16], dl[8]; int k = 0, d = -1;
            if (sscanf(s + 6, "%15s %7s %n", yon, dl, &k) == 2) for (int x = 0; x < 4; x++) if (!strcmp(yon, DUYGU_AD[x])) d = x;
            if (d >= 0) { if (NON < 32) { NO[NON].duygu = d; strcpy(NO[NON].dil, dl); snprintf(NO[NON].cumle, sizeof NO[NON].cumle, "%s", s + 6 + k); NON++; } continue; }
            if (sscanf(s + 6, "%15s %7s %n", yon, dl, &k) == 2 && ONN < 64) { ON[ONN].arti = !strcmp(yon, "olumlu"); strcpy(ON[ONN].dil, dl); snprintf(ON[ONN].cumle, sizeof ON[ONN].cumle, "%s", s + 6 + k); ONN++; }
        }
        else if (!strncmp(s, "oznel ", 6) && GN < AZAMI) {           /* oznel <dil> <olumsuz|olumlu> <ifade> */
            Giris g = {0}; char yon[16];
            if (sscanf(s + 6, "%7s %15s %n", g.dil, yon, &n) != 2) continue;
            g.tur = 5; g.oz = 1; snprintf(g.kavram, sizeof g.kavram, "%s", yon);
            if (strlen(s + 6 + n) >= sizeof b) continue;
            strcpy(b, s + 6 + n); g.n = duzle(b, g.ifade, sizeof g.ifade);
            if (g.n) G[GN++] = g;
        }
        else if ((!strncmp(s, "alansoz ", 8) || !strncmp(s, "nesne ", 6)) && GN < AZAMI) {
            /* alansoz <dil> <alan> <kavram|notr> <ifade>      nesne <dil> <ozellik[,..]|-> <parca> <ifade> */
            Giris g = {0}; char x[64], y[64];
            if (s[0] == 'a') {
                if (sscanf(s + 8, "%7s %63s %23s %n", g.dil, x, g.kavram, &n) != 3) continue;
                g.tur = strcmp(g.kavram, "notr") ? 2 : 3; g.oz = 1; n += 8;
            } else {
                if (sscanf(s + 6, "%7s %63s %63s %n", g.dil, x, y, &n) != 3) continue;
                g.tur = 4; g.oz = 1; n += 6;
                if (strcmp(x, "-")) { char *t = strtok(x, ","); for (; t; t = strtok(0, ",")) { uint64_t q = ozellik(t); if (q && g.oz % q) g.oz *= q; } }
                for (int k = 1; k < 5; k++) if (!strcmp(y, P_AD[k])) g.parca = k;
                if (!g.parca) continue;
            }
            if (strlen(s + n) >= sizeof b) continue;
            strcpy(b, s + n); g.n = duzle(b, g.ifade, sizeof g.ifade);
            if (g.n) G[GN++] = g;
        }
        else if ((!strncmp(s, "soz ", 4) || !strncmp(s, "engel ", 6)) && GN < AZAMI) {
            int eng = s[0] == 'e'; char *r = s + (eng ? 6 : 4); Giris g = {0}; g.engel = eng;
            if (eng) { if (sscanf(r, "%7s %n", g.dil, &n) != 1) continue; }
            else {
                if (sscanf(r, "%7s %63s %n", g.dil, a, &n) != 2) continue;
                g.oz = 1; char *t = strtok(a, ",");
                for (; t; t = strtok(0, ",")) { uint64_t q = ozellik(t); if (q && g.oz % q) g.oz *= q; }
            }
            if (strlen(r + n) >= sizeof b) continue;
            strcpy(b, r + n); g.n = duzle(b, g.ifade, sizeof g.ifade);
            if (g.n) G[GN++] = g;
        }
    }
    fclose(f);
}
static int uzun_once(const void *x, const void *y) {
    const Giris *a = x, *b = y;
    return a->n != b->n ? (b->n > a->n ? 1 : -1) : strcmp(a->ifade, b->ifade);
}

/* ---------- ILKE: koordinattaki yanlislar (Onur 16 Ara: "Ilke hafizasi koordinattaki yanlislari kaydeder";
   "0.00011 dogru 0.0001 ise yanlis"; "Dogru>yanlissa sil. Yanlis>dogru kalsin"; "dogru soru yazilmaz").
   Dosya satiri: "agirlik <koordinat> <dogru> <yanlis>" (birim 0,00001) ve "ilke <koordinat>". Koordinat = "L=<L>,is=<is>". */
#define DOGRU_PUAN 11
#define YANLIS_PUAN 10
typedef struct { char k[64]; long d, y; } Agirlik;
static Agirlik AG[AZAMI]; static int AGN; static char ILKE[AZAMI][64]; static int IN;
static void ilke_yukle(const char *yol) {
    FILE *f = fopen(yol, "r"); if (!f) return;            /* dosya yoksa ilke bostur */
    char s[256], k[64]; long d, y;
    while (fgets(s, sizeof s, f)) {
        if (sscanf(s, "agirlik %63s %ld %ld", k, &d, &y) == 3 && AGN < AZAMI) { strcpy(AG[AGN].k, k); AG[AGN].d = d; AG[AGN++].y = y; }
        else if (sscanf(s, "ilke %63s", k) == 1 && IN < AZAMI) strcpy(ILKE[IN++], k);
    }
    fclose(f);
}
static int ilkede(const char *k);
static int ilkede(const char *k) { for (int i = 0; i < IN; i++) if (!strcmp(ILKE[i], k)) return 1; return 0; }
/* GERIYE DONUK (Onur 19 Ara: "parca 1 ve parca 2 geriye donuk. bilgi degisirse dilin agirliklari ve yanlis degisir. bu da
   ilkedeki yazimi degistirecek"): ilke her yazimda agirliklardan bastan kurulur. Yanlis = yanlis puani dogrudan buyuk olan
   koordinat. Parca 1 butun ilke uzerinde yeniden uygulanir: ayni L ve isin iki sirasi da yanlissa ikisi tek kisa yanlis olur;
   biri silinince kisa yanlis kendiliginden yeniden acilir. Parca 2 (kavramlar) ilke_yaz icinde ayni ilkeden yeniden kurulur. */
static int KISA_N;
static void ilke_yeniden(void) {
    IN = 0; KISA_N = 0;
    for (int i = 0; i < AGN; i++) if (AG[i].y > AG[i].d && IN < AZAMI) strcpy(ILKE[IN++], AG[i].k);
    for (int i = 0; i < IN; i++) {
        char *q = strstr(ILKE[i], ",sira=0"); if (!q) continue;
        char obur[64]; strcpy(obur, ILKE[i]); obur[strlen(obur) - 1] = '1';
        for (int j = 0; j < IN; j++) if (!strcmp(ILKE[j], obur)) {
            *q = 0;                                           /* ILKE[i] kisa yanlis olur */
            memmove(ILKE[j], ILKE[j + 1], (size_t)(IN - j - 1) * 64); IN--; KISA_N++;
            if (j < i) i--;
            break;
        }
    }
}
static void ilke_yaz(const char *yol) {
    char gec[1024]; snprintf(gec, sizeof gec, "%s.yeni", yol);
    FILE *f = fopen(gec, "w"); if (!f) { fprintf(stderr, "ilke yazilamadi: %s\n", yol); exit(2); }
    fprintf(f, "# ilke: koordinattaki yanlislar. Yalnizca donut yazar (0: yanlis +10, 1: dogru +11; dogru>yanlis ise ilkeden silinir).\n");
    for (int i = 0; i < AGN; i++) fprintf(f, "agirlik %s %ld %ld\n", AG[i].k, AG[i].d, AG[i].y);
    /* Parca 2 (kavram: "yeni kavram tanimlayan cikarim"): iki ya da daha cok yanlista ortak olan "L=..,is=.." on eki
       yeni kavram olur ve o yanlislar kavramla yazilir. Yalniz yeniden adlandirma; okumanin kestigi yeri degistirmez.
       SECIM (benim): kavram = ortak on ek, en az 2 yanlis. */
    int kv = 0;
    for (int i = 0; i < IN; i++) {
        char on[64]; strcpy(on, ILKE[i]); char *q = strstr(on, ",sira="); if (!q) continue; *q = 0;
        int adet = 0, ilk = -1; for (int j = 0; j < IN; j++) if (!strncmp(ILKE[j], on, strlen(on)) && ILKE[j][strlen(on)] == ',') { adet++; if (ilk < 0) ilk = j; }
        if (adet >= 2 && ilk == i) fprintf(f, "kavram k%d %s\n", ++kv, on);
    }
    for (int i = 0; i < IN; i++) fprintf(f, "ilke %s\n", ILKE[i]);
    fclose(f); rename(gec, yol);
}

/* ---------- OKU: bir suali okur, sonucu tek satir olarak yazar; koordinati verir ---------- */
static uint64_t KAZ_A, KAZ_B; static int KAZ_P, KAZ_IS;
static int oku_ic(const char *ham, char *satir, size_t sn_, char *koord) {
    char m[4096]; unsigned char ort[4096]; koord[0] = 0;
    size_t n = duzle(ham, m, sizeof m); const unsigned char *u8 = (const unsigned char *)m;
    memset(ort, 0, n + 1);
    uint64_t sayi[8]; int sn = 0, fazla = 0, negatif = 0; size_t sbas[8], sson[8], sek[8];
    for (size_t i = 0; i < n; ) {                     /* sayilar; sayidan sonraki kesme ve eki sozcuk sayilmaz */
        int u; uint32_t c = kn(u8 + i, &u);
        if (rakam(c) < 0) { i += u; continue; }
        if (NEGATIF && i > 0 && m[i - 1] == NEGATIF && (i < 2 || rakam(onceki(u8, i - 1)) < 0)) negatif = 1;
        uint64_t v = 0; int tas = 0; size_t bas = i;
        while (i < n) {
            c = kn(u8 + i, &u); int d = rakam(c); if (d < 0) break;
            if (v > (UINT64_MAX - d) / 10) tas = 1;
            v = v * 10 + d; memset(ort + i, 1, u); i += u;
        }
        size_t son = i;
        if (i < n && m[i] == '\'') while (i < n) { c = kn(u8 + i, &u); if (c != '\'' && !harf(c)) break; memset(ort + i, 1, u); i += u; }
        if (sn < 8 && !tas) { sbas[sn] = bas; sson[sn] = son; sek[sn] = i; sayi[sn++] = v; } else fazla = 1;
    }
    uint64_t L = 1; int engel = 0, parca = 0, parca_cak = 0; char yabanci[24] = ""; char isdil[4][8]; int idn = 0;
    /* KUME (Onur 19 Ara: "basit kume mimarisi => yani dili ayri kumelere koy"; Weisgerber: "evrensel bir norm yoktur").
       Her dil ayri bir kumedir. Sual tek bir kumede okunur: sualin baytlarini en cok ortulen dilin kumesi (esitse oyunu olan,
       sonra alfabe). Oteki dillerin sozcukleri bu sualde bilinmeyen sayilir. SECIM (benim): secim bayt ortusuyle. */
    { char kd[64][8]; size_t ko[64]; int kn_ = 0;
      for (int g = 0; g < GN; g++) for (const char *p = m; (p = strstr(p, G[g].ifade)); p++) {
          size_t i = (size_t)(p - m), j = i + G[g].n; int u;
          if (!(bitisik_mi(G[g].dil) || (!harf(onceki(u8, i)) && (j >= n || !harf(kn(u8 + j, &u)))))) continue;
          int x = -1; for (int k = 0; k < kn_; k++) if (!strcmp(kd[k], G[g].dil)) x = k;
          if (x < 0 && kn_ < 64) { x = kn_++; strcpy(kd[x], G[g].dil); ko[x] = 0; }
          if (x >= 0) ko[x] += G[g].n;
      }
      KUME[0] = 0; size_t en = 0; int eo = 0;
      for (int k = 0; k < kn_; k++) {
          int o = 0; for (int i = 0; i < ODN; i++) if (!strcmp(OYUN_DIL[i], kd[k])) o = 1;
          if (ko[k] > en || (ko[k] == en && (o > eo || (o == eo && strcmp(kd[k], KUME) < 0)))) { en = ko[k]; eo = o; strcpy(KUME, kd[k]); }
      } }
    char m2[4096]; memcpy(m2, m, n + 1);              /* oznel ifadeler cikarilmis tumce (oyun kalibi icin) */
    OZ_EKSI = OZ_ARTI = 0;
    for (int g = 0; g < GN; g++) {                    /* uzun ifade once: ortulen bayt ikinci kez sayilmaz */
        if (KUME[0] && strcmp(G[g].dil, KUME)) continue;   /* yalniz sualin kumesi */
        const char *p = m;
        while ((p = strstr(p, G[g].ifade))) {
            size_t i = (size_t)(p - m), j = i + G[g].n; int bos = 1, u;
            for (size_t k = i; k < j; k++) if (ort[k]) bos = 0;
            int sinir = bitisik_mi(G[g].dil) || (!harf(onceki(u8, i)) && (j >= n || !harf(kn(u8 + j, &u))));
            if (bos && sinir) {
                memset(ort + i, 1, G[g].n);
                if (G[g].engel) engel = 1;
                else if (G[g].tur == 5) {                                                    /* oznel: nedensellik disi */
                    if (!strcmp(G[g].kavram, "olumsuz")) OZ_EKSI = 1; else OZ_ARTI = 1;
                    memset(m2 + i, ' ', G[g].n);
                }
                else if (G[g].tur == 2) { if (!yabanci[0]) strcpy(yabanci, G[g].kavram); }   /* alanda yabanci kavram */
                else if (G[g].tur == 3) ;                                                    /* notr: ortulur, etkisiz */
                else {
                    if (G[g].tur == 4) { if (parca && parca != G[g].parca) parca_cak = 1; parca = G[g].parca; }
                    for (int k = 0; k < OZN; k++) if (G[g].oz % OZ_ASAL[k] == 0 && L % OZ_ASAL[k]) L *= OZ_ASAL[k];
                    if (G[g].oz > 1 && idn < 4) strcpy(isdil[idn++], G[g].dil);
                }
            }
            p++;
        }
    }
    int bilinmeyen = 0;
    for (size_t i = 0; i < n; ) {
        int u; uint32_t c = kn(u8 + i, &u);
        if (!ort[i] && harf(c)) { bilinmeyen++; while (i < n) { c = kn(u8 + i, &u); if (ort[i] || !harf(c)) break; i += u; } }
        else i += u;
    }
    /* OYUN once (Wittgenstein): sualin kalibi onayli bir oyunsa islevi oyun verir; sozcuklerin tek tek anlami degil. */
    int oyun_gerek = 0;
    for (int d = 0; d < idn; d++) for (int i = 0; i < ODN; i++) if (!strcmp(isdil[d], OYUN_DIL[i])) oyun_gerek = 1;
    {
        char sk[640], yek[8][16]; uint64_t ys[8]; int yn, ytas, og = -1;
        sekil_cikar(m2, n, sk, sizeof sk, ys, yek, &yn, &ytas);
        for (int g = 0; g < OYN; g++) if (!strcmp(OY[g].sekil, sk) && !strcmp(OY[g].dil, KUME)) { og = g; break; }
        if (og < 0 && !KUME[0])            /* hicbir kumenin sozcugu yok: kumeyi tumcenin kalibi (oyun) belirler */
            for (int g = 0; g < OYN; g++) if (!strcmp(OY[g].sekil, sk)) { og = g; strcpy(KUME, OY[g].dil); break; }
        if (og >= 0) {
            const Oyun *o = &OY[og];
            if (!o->anlam) { snprintf(satir, sn_, "B %s | oyun=o%d L=%" PRIu64, o->uretilen ? "oyun-celiski" : "oyun-beceri-yok", og + 1, L); return 0; }
            if (ytas) { snprintf(satir, sn_, "B sayi-kapsam-disi | oyun=o%d", og + 1); return 0; }
            char ilk[512] = "", ilk_k[64] = ""; int ilk_is = -1, ilk_p = 0, kabul = 0, farkli = 0, takilan = 0, rolsorun = 0, aday = 0; uint64_t ia = 0, ib = 0;
            for (int is = 0; is < 3; is++) for (int p = 0; p < 5; p++) if (o->anlam & (1u << (is * 5 + p))) {
                aday++; int sira = 0;
                if (is == IS_BOLME) {
                    int r0 = oyun_rol(o, 0, yek[0]), r1 = oyun_rol(o, 1, yek[1]);
                    if (r0 == -1 || r1 == -1) { rolsorun |= 1; continue; }
                    if (r0 == -2 || r1 == -2 || r0 == r1) { rolsorun |= 2; continue; }
                    sira = r0 == 0 ? 0 : 1;
                }
                char k2[64], k1[64]; snprintf(k2, 64, "oyun=o%d,sira=%d", og + 1, sira); snprintf(k1, 64, "oyun=o%d", og + 1);
                if (ilkede(k2) || ilkede(k1)) { takilan++; continue; }
                uint64_t a1 = ys[0], b1 = yn == 2 ? ys[1] : 0; if (sira) { uint64_t z = a1; a1 = b1; b1 = z; }
                Sonuc s = kok_beceri(is, a1, b1, 0); if (s.durum != TURETILDI) continue;
                char v[512]; degerler(is, p, &s, v, sizeof v);
                if (!kabul) { strcpy(ilk, v); strcpy(ilk_k, k2); ilk_is = is; ilk_p = p; ia = a1; ib = b1; } else if (strcmp(ilk, v)) farkli = 1;
                kabul++;
            }
            if (!kabul) {
                if (rolsorun & 2) snprintf(satir, sn_, "B oyun-rol-celiski | oyun=o%d", og + 1);
                else if (rolsorun) snprintf(satir, sn_, "B oyun-ek-ogretilmedi | oyun=o%d ek=%s,%s", og + 1, yek[0], yek[1]);
                else if (takilan) snprintf(satir, sn_, "B ilke-yanlis | oyun=o%d ilkede=%d", og + 1, takilan);
                else snprintf(satir, sn_, "B kapsam-disi | oyun=o%d", og + 1);
                return 0;
            }
            if (farkli) { snprintf(satir, sn_, "B oyun-belirsiz | oyun=o%d aday=%d", og + 1, kabul); return 0; }
            /* ICERIK (Onur 19 Ara: "anlam+islev => icerik temel kural"; Weisgerber: anlam "baglama (gramere) gore degisir").
               Islev = oyunun isi (yapi). Anlam = sualin kendi kumesindeki sozcuklerin kavramlari (L) ve alan sozcukleri.
               Icerik ancak ikisi birlikteyse vardir: anlamda isin kavramlarindan en az biri olmali (dil her seyi soylemez,
               eksigini oyun tamamlar) ve anlamda isi degistiren yabanci bir alan kavrami olmamali.
               SECIM (benim): "en az bir ortak kavram" olcusu. */
            { uint64_t e = IS_ETIKET[ilk_is], ort_ = 0;
              for (int k = 0; k < OZN; k++) if (e % OZ_ASAL[k] == 0 && L % OZ_ASAL[k] == 0) ort_ = 1;
              if (parca && ((ilk_is == IS_BOLME) == (parca == P_BOLUM || parca == P_KALAN))) ort_ = 1;   /* adlanan nesne de anlamdir (Heidegger) */
              if (yabanci[0]) { snprintf(satir, sn_, "B icerik-celiski anlam=%s islev=%s | oyun=o%d L=%" PRIu64, yabanci, IS_AD[ilk_is], og + 1, L); return 0; }
              if (!ort_) { snprintf(satir, sn_, "B icerik-eksik anlam-yok islev=%s | oyun=o%d L=%" PRIu64, IS_AD[ilk_is], og + 1, L); return 0; } }
            /* OZNE-NESNE (Heidegger, Onur 19 Ara: "sual hangi nesneyi istiyorsa o verilir"): sual kendi kumesinde bir nesne
               adliyorsa (iliski.txt) oyunun verdigi parca o nesne olmali; iki nesne adliyorsa cevap yok. */
            if (parca_cak) { snprintf(satir, sn_, "B nesne-celiski | oyun=o%d", og + 1); return 0; }
            if (parca && parca != ilk_p) { snprintf(satir, sn_, "B nesne-uymaz istenen=%s oyun=%s | oyun=o%d", P_AD[parca], ilk_p ? P_AD[ilk_p] : "hepsi", og + 1); return 0; }
            strcpy(koord, ilk_k); KAZ_A = ia; KAZ_B = ib; KAZ_P = ilk_p; KAZ_IS = ilk_is;
            /* YANSIMA (Heidegger: "karsit olarak aktarilan konut geri yansitilir. dil varligi yansitir"; "konut" = komut okundu):
               okuyucu anladigi komutu geri yazar: is, sayilarin rolu, istenen nesne. */
            char yans[160];
            if (ilk_is == IS_BOLME) snprintf(yans, sizeof yans, "yansima=%s:bolunen=%" PRIu64 ",bolen=%" PRIu64 ",nesne=%s", KUME, ia, ib, ilk_p ? P_AD[ilk_p] : "bolum+kalan");
            else if (ilk_is == IS_EBOB) snprintf(yans, sizeof yans, "yansima=%s:ebob(%" PRIu64 ",%" PRIu64 ")", KUME, ia, ib);
            else snprintf(yans, sizeof yans, "yansima=%s:asal-carpanlar(%" PRIu64 "),nesne=%s", KUME, ia, ilk_p ? P_AD[ilk_p] : "hepsi");
            snprintf(satir, sn_, "%c %s%s%s %s | %s L=%" PRIu64 " aday=%d v0 adim=1 %s%s%s", ONAYLI ? 'K' : 'Z', IS_AD[ilk_is], ilk_p ? "." : "", P_AD[ilk_p], ilk,
                     koord, L, aday, yans, takilan ? " ilkede" : "", ONAYLI ? "" : " onay-bekliyor");
            return 1;
        }
    }
    if (engel) { snprintf(satir, sn_, "B engel | L=%" PRIu64, L); return 0; }
    if (negatif) { snprintf(satir, sn_, "B yapi-negatif | L=%" PRIu64, L); return 0; }
    /* ANLAM (Weisgerber): sozcugun anlami alanindaki oteki sozcuklerle iliskisinden. Islem alaninda isin kavrami disinda
       bir kavram (kac, yuvarla, twice, topla ...) varsa is degismistir: cevap verilmez. SECIM (benim): alan sozcukleri. */
    if (yabanci[0]) { snprintf(satir, sn_, "B alan-degisti %s | L=%" PRIu64, yabanci, L); return 0; }
    /* OZNE-NESNE (Heidegger): sualin istedigi nesne (kalan, bolum, en buyuk carpan). Iki farkli nesne: cevap yok. */
    if (parca_cak) { snprintf(satir, sn_, "B nesne-celiski | L=%" PRIu64, L); return 0; }
    /* ---- ARAMA: zincir dogrulayici 6.2.2-b (19 Ara) kurallari. Her kuralin yaninda Onur'un sozu ve SECIM (benim) notu. ----
       Degiskenler: is (etiketi L'yi bolen isler) ve sira (bolmede hangi sayi bolunen). Aday = (is, sira). */
    if (oyun_gerek) { snprintf(satir, sn_, "B oyun-yok | L=%" PRIu64, L); return 0; }
    int isler[3], in_ = 0;
    for (int k = 0; k < 3; k++) if (IS_ETIKET[k] > 1 && L % IS_ETIKET[k] == 0) isler[in_++] = k;   /* etiket | L (esestirici) */
    if (in_ == 0) { snprintf(satir, sn_, "B sual-taninmadi | L=%" PRIu64, L); return 0; }
    if (in_ > 1) { snprintf(satir, sn_, "B alan-celiski | L=%" PRIu64, L); return 0; }   /* ayni alanda iki is (Weisgerber) */
    /* YAPI (Wittgenstein): bolmede her sayinin rolu kendi isaretinden okunur. Isin sozcugunun dilinde rol kurali varsa
       iki sayinin da rolu bulunmali ve farkli olmali; yoksa cevap verilmez. Rol kurali olmayan dilde eski davranis (iki sira). */
    int sira_sabit = -1;
    if (isler[0] == IS_BOLME && sn == 2 && !fazla) {
        int kurali = 0;
        for (int r = 0; r < RN; r++) for (int d = 0; d < idn; d++) if (!strcmp(R[r].dil, isdil[d]) || !strcmp(R[r].dil, "*")) kurali = 1;
        if (kurali) {
            int rol[2] = {-1, -1};
            for (int x = 0; x < 2; x++) for (int r = 0; r < RN && rol[x] < 0; r++) {
                const Rol *q = &R[r];
                if (q->yer == 0) {                                    /* sonek: kesmeden sonraki ek tam olarak bu */
                    size_t e0 = sson[x]; if (e0 < n && m[e0] == '\'') e0++;
                    if (sek[x] - e0 == q->n && !memcmp(m + e0, q->ifade, q->n)) rol[x] = q->rol;
                } else if (q->yer == 1) {                             /* once: sayidan hemen once (bosluk atlanir) */
                    size_t e = sbas[x]; while (e > 0 && m[e - 1] == ' ') e--;
                    if (e >= q->n && !memcmp(m + e - q->n, q->ifade, q->n) && (e == q->n || !harf(onceki(u8, e - q->n)) || !harf((unsigned char)q->ifade[0]))) rol[x] = q->rol;
                } else {                                              /* sonra: sayidan (ve ekinden) hemen sonra */
                    size_t e = sek[x]; while (e < n && m[e] == ' ') e++; int u;
                    if (e + q->n <= n && !memcmp(m + e, q->ifade, q->n) && (e + q->n == n || !harf(kn(u8 + e + q->n, &u)) || !harf((unsigned char)q->ifade[q->n - 1]))) rol[x] = q->rol;
                }
            }
            if (rol[0] < 0 || rol[1] < 0) { snprintf(satir, sn_, "B yapi-eksik | L=%" PRIu64 " rol=%d,%d", L, rol[0], rol[1]); return 0; }
            if (rol[0] == rol[1]) { snprintf(satir, sn_, "B yapi-celiski | L=%" PRIu64 " rol=%d,%d", L, rol[0], rol[1]); return 0; }
            sira_sabit = rol[0] == 0 ? 0 : 1;                      /* sira 0: ilk sayi bolunen */
        }
    }
    /* Birim yayilim ("Hesaplanan degisken birime zorunlu kilinabilir mi?"): tek is tutuyorsa is zorunludur.
       SECIM (benim): sayi adedi de bir tumce: isin istedigi sayi adedi tutmayan is elenir; kalan tek ise zorunlu. */
    int kalan[3], kn_ = 0;
    for (int a = 0; a < in_; a++) if (sn == (isler[a] == IS_CARPAN ? 1 : 2) && !fazla) kalan[kn_++] = isler[a];
    if (kn_ == 0) { snprintf(satir, sn_, "B sayi-eksik-ya-da-fazla | L=%" PRIu64 " sayi=%d", L, sn); return 0; }
    /* SP ("Sp sabitini sabit yapmayalim. o da degissin"): sezilen deger yalniz siralar, kilitlemez.
       SECIM (benim): isin SP'si = etiketindeki asal sayisi (sualin ne kadarini acikladigi); siranin SP'si = sualdeki sira once. */
    typedef struct { int is, sira; } Aday;
    Aday ad[8]; int an = 0;
    for (int a = 0; a < kn_; a++) for (int r = 0; r < (kalan[a] == IS_CARPAN ? 1 : 2); r++) {
        if (sira_sabit >= 0 && kalan[a] == IS_BOLME && r != sira_sabit) continue;   /* yapi sirayi belirledi */
        ad[an].is = kalan[a]; ad[an].sira = r; an++; }
    for (int a = 0; a < an; a++) for (int b = a + 1; b < an; b++) {
        int sa = 0, sb = 0; for (int k = 0; k < OZN; k++) { sa += IS_ETIKET[ad[a].is] % OZ_ASAL[k] == 0; sb += IS_ETIKET[ad[b].is] % OZ_ASAL[k] == 0; }
        if (sb > sa || (sb == sa && ad[b].sira < ad[a].sira)) { Aday t = ad[a]; ad[a] = ad[b]; ad[b] = t; }
    }
    /* 4 vektor ("4 vektor ayni anda, ilk ulasan kabul"). SECIM (benim): v0 SP sirasi, v1 is sirasi ters, v2 sira ters, v3 ikisi ters.
       Tek islemcide sirayla adim adim yurur; "ilk ulasan" = en az adimda kabul edilen, esitse kucuk vektor. Gercekte ayni anda degil.
       Kume kendisi bakar ("Kumenin kendisi?"): aday, kok cekirdegi uretip dogrulayip kapidan gecirirse ve ilkede yanlis degilse kabul.
       Yon hafizasi ("Baslangic-son. fazlasi yok"): kazanan vektorun ilk ve son adayi yazilir; ilkeye takilan vektor o yondan kacar
       (SECIM: takilan vektor bir sonraki adaya gecer). 26 adim: toplam adim 26'yi gecerse bilmiyorum. */
    int en_iyi = -1, en_adim = 1 << 30, kaz_son = -1, adim_top = 0, takilan = 0; Sonuc kaz = {0};
    for (int v = 0; v < 4; v++) {
        for (int t = 0; t < an; t++) {
            int x = t;
            if (v == 1 || v == 3) { /* is sirasi ters: ayni isin adaylari blok olarak tersine */ x = an - 1 - t; }
            Aday c = ad[x];
            if (v >= 2 && c.is != IS_CARPAN && sira_sabit < 0) c.sira = 1 - c.sira;
            if (++adim_top > 26) break;
            char k2[64]; snprintf(k2, 64, "L=%" PRIu64 ",is=%s,sira=%d", L, IS_AD[c.is], c.sira);
            char k1[64]; snprintf(k1, 64, "L=%" PRIu64 ",is=%s", L, IS_AD[c.is]);
            if (ilkede(k2) || ilkede(k1)) { takilan++; continue; }            /* "Kural=>tekrar yok"; takilan yondan kac */
            uint64_t a1 = sayi[0], b1 = sn == 2 ? sayi[1] : 0;
            if (c.sira == 1 && c.is != IS_CARPAN) { uint64_t z = a1; a1 = b1; b1 = z; }
            Sonuc s = kok_beceri(c.is, a1, b1, 0);                            /* uret -> dogrula -> kapi */
            if (s.durum != TURETILDI) continue;
            if (t + 1 < en_adim) { en_adim = t + 1; en_iyi = v; kaz_son = x; kaz = s; ad[7] = c; strcpy(koord, k2); KAZ_A = a1; KAZ_B = b1; }
            break;
        }
    }
    if (adim_top > 26 && en_iyi < 0) { snprintf(satir, sn_, "B bilmiyorum-26-adim | L=%" PRIu64, L); return 0; }
    if (en_iyi < 0) { snprintf(satir, sn_, "B %s | L=%" PRIu64 " aday=%d ilkede=%d", takilan ? "ilke-yanlis" : "kapsam-disi", L, an, takilan); return 0; }
    Aday c = ad[7];
    int kesin = ONAYLI && !bilinmeyen && kn_ == 1 && an == 1; size_t w = 0;  /* SECIM: birden cok aday varsa kesin degil */
    if (parca && ((c.is == IS_BOLME) != (parca == P_BOLUM || parca == P_KALAN))) { snprintf(satir, sn_, "B nesne-uymaz %s | %s", P_AD[parca], koord); return 0; }
    w += snprintf(satir + w, sn_ - w, "%c %s%s%s", kesin ? 'K' : 'Z', IS_AD[c.is], parca ? "." : "", P_AD[parca]);
    if (c.is == IS_BOLME && parca == P_BOLUM) w += snprintf(satir + w, sn_ - w, " %" PRIu64, kaz.c[0]);
    else if (c.is == IS_BOLME && parca == P_KALAN) w += snprintf(satir + w, sn_ - w, " %" PRIu64, kaz.c[1]);
    else if (c.is == IS_BOLME) w += snprintf(satir + w, sn_ - w, " %" PRIu64 " %" PRIu64, kaz.c[0], kaz.c[1]);
    else if (c.is == IS_EBOB) w += snprintf(satir + w, sn_ - w, " %" PRIu64, kaz.c[0]);
    else if (parca == P_ENBUYUK) w += snprintf(satir + w, sn_ - w, " %u", kaz.carpan[kaz.adet - 1]);
    else if (parca == P_ENKUCUK) w += snprintf(satir + w, sn_ - w, " %u", kaz.carpan[0]);
    else for (uint32_t k = 0; k < kaz.adet; k++) w += snprintf(satir + w, sn_ - w, " %u", kaz.carpan[k]);
    KAZ_P = parca; KAZ_IS = c.is; (void)kaz_son;
    w += snprintf(satir + w, sn_ - w, " | %s aday=%d v%d adim=%d", koord, an, en_iyi, en_adim);
    if (c.is == IS_BOLME) w += snprintf(satir + w, sn_ - w, " yansima=%s:bolunen=%" PRIu64 ",bolen=%" PRIu64 ",nesne=%s", KUME, KAZ_A, KAZ_B, parca ? P_AD[parca] : "bolum+kalan");
    else if (c.is == IS_EBOB) w += snprintf(satir + w, sn_ - w, " yansima=%s:ebob(%" PRIu64 ",%" PRIu64 ")", KUME, KAZ_A, KAZ_B);
    else w += snprintf(satir + w, sn_ - w, " yansima=%s:asal-carpanlar(%" PRIu64 "),nesne=%s", KUME, KAZ_A, parca ? P_AD[parca] : "hepsi");
    if (takilan) w += snprintf(satir + w, sn_ - w, " ilkede=%d", takilan);
    if (!ONAYLI) w += snprintf(satir + w, sn_ - w, " onay-bekliyor");
    if (bilinmeyen) snprintf(satir + w, sn_ - w, " bilinmeyen=%d", bilinmeyen);
    return 1;
}

/* OZNEL (Merleau-Ponty, Onur 19 Ara: "subjektif durum bildiren kavramlar nedensellik disi tutulur. fenomen dunya gorusu
   olumsuz kavrama giderse saglik onerisi sunulur (kural). olumlu kavrama giderse karsit oneri sunulur (suphe)").
   Oznel ifade ise girmez (L'ye, oyuna, isin zincirine katilmaz); cevabin yanina oznel.txt'deki sabit oneri eklenir.
   Oneriler genel cumlelerdir: tani, tedavi, ilac ya da doz yoktur. Olumsuz ve olumlu birlikteyse olumsuzun onerisi. */
/* NOKTALAMA (Onur 19 Ara: "noktalamanin dile nasil duygu yukledigini tanimlasin. ve nesnel olarak olcsun. bu sayede o anlik
   surecte salt olgusal bir oneri sunabilsin"). Olcum noktalama.txt'deki tanima gore; cevabi ve oyun kalibini degistirmez. */
static void noktalama_olc(const char *ham, int say[4], int *dizi, int *soz) {
    char m[4096]; size_t n = duzle(ham, m, sizeof m); const unsigned char *u = (const unsigned char *)m;
    memset(say, 0, 4 * sizeof(int)); *dizi = 0; *soz = 0; int soru_ilk = 0;
    for (size_t i = 0; i < n; ) {
        if (m[i] != ' ' && (i == 0 || m[i - 1] == ' ')) (*soz)++;
        int ue = 0, us = 0, nk = 0, el = 0, uz = 0; size_t j = i;
        while (j < n) {
            if (m[j] == '!') ue++; else if (m[j] == '?') us++; else if (m[j] == '.') nk++;
            else if (j + 2 < n && u[j] == 0xE2 && u[j + 1] == 0x80 && u[j + 2] == 0xA6) { el++; j += 3; uz++; continue; }
            else break;
            j++; uz++;
        }
        if (!uz) { i++; continue; }
        int sayi_ici = nk == uz && i > 0 && j < n && m[i - 1] >= '0' && m[i - 1] <= '9' && m[j] >= '0' && m[j] <= '9';
        if (!sayi_ici) {
            if (uz > *dizi) *dizi = uz;
            if (ue && us) say[3]++;
            else { say[0] += ue; if (us) { int fazla = soru_ilk ? us : us - 1; soru_ilk = 1; say[1] += fazla; } }
            say[2] += el + nk / 3;
        }
        i = j;
    }
}
static int oku(const char *ham, char *satir, size_t sn_, char *koord) {
    int c = oku_ic(ham, satir, sn_, koord);
    {   int say[4], dizi, soz; noktalama_olc(ham, say, &dizi, &soz);
        int yuk = say[0] + say[1] + say[2] + say[3];
        if (yuk && NON) {
            static const int ONCE[4] = {3, 2, 0, 1}; int en = ONCE[0];
            for (int x = 1; x < 4; x++) if (say[ONCE[x]] > say[en]) en = ONCE[x];
            const char *cm = 0; for (int i = 0; i < NON && !cm; i++) if (NO[i].duygu == en && !strcmp(NO[i].dil, KUME)) cm = NO[i].cumle;
            for (int i = 0; i < NON && !cm; i++) if (NO[i].duygu == en && !strcmp(NO[i].dil, "tr")) cm = NO[i].cumle;
            size_t w = strlen(satir);
            w += snprintf(satir + w, sn_ - w, "%s noktalama=vurgu:%d,soru:%d,tereddut:%d,saskinlik:%d dizi=%d yuk=%d/%d", strchr(satir, '|') ? "" : " |",
                          say[0], say[1], say[2], say[3], dizi, yuk, soz);
            if (cm) {
                char o[600]; size_t k = 0;
                for (const char *p = cm; *p && k + 12 < sizeof o; ) {
                    if (!strncmp(p, "{sayi}", 6)) { k += snprintf(o + k, sizeof o - k, "%d", say[en]); p += 6; }
                    else if (!strncmp(p, "{dizi}", 6)) { k += snprintf(o + k, sizeof o - k, "%d", dizi); p += 6; }
                    else o[k++] = *p++;
                }
                o[k] = 0; w += snprintf(satir + w, sn_ - w, " oneri-noktalama(%s): %s", DUYGU_AD[en], o);
            }
        }
    }
    if (OZ_EKSI || OZ_ARTI) {
        int arti = !OZ_EKSI; const char *cm = 0;
        for (int i = 0; i < ONN && !cm; i++) if (ON[i].arti == arti && !strcmp(ON[i].dil, KUME)) cm = ON[i].cumle;
        for (int i = 0; i < ONN && !cm; i++) if (ON[i].arti == arti && !strcmp(ON[i].dil, "tr")) cm = ON[i].cumle;
        size_t w = strlen(satir);
        if (cm) snprintf(satir + w, sn_ - w, "%s oneri-%s: %s", strchr(satir, '|') ? "" : " |", arti ? "olumlu(suphe)" : "olumsuz(saglik)", cm);
    }
    return c;
}

/* kullanim:  sor_leibniz <sozluk.txt> <ilke.txt>                 < sualler   (okur)
              sor_leibniz <sozluk.txt> <ilke.txt> donut <0|1>      < sual      (0/1 donut ilkeye yazar)
              sor_leibniz <sozluk.txt> x                                       (sozluk ozeti) */
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "kullanim: sor_leibniz <sozluk.txt> <ilke.txt> [donut 0|1] | <sozluk.txt> x\n"); return 1; }
    sozluk_yukle(argv[1]);
    {   /* sozlugun yanindaki katmanlar: yapi.txt (Wittgenstein), alan.txt (Weisgerber), iliski.txt (Heidegger) */
        const char *ad3[6] = {"yapi.txt", "ornek.txt", "alan.txt", "iliski.txt", "oznel.txt", "noktalama.txt"}; char yol[1024];
        const char *bol = strrchr(argv[1], '/'); size_t k = bol ? (size_t)(bol - argv[1] + 1) : 0;
        for (int i = 0; i < 6; i++) { snprintf(yol, sizeof yol, "%.*s%s", (int)k, argv[1], ad3[i]); FILE *f = fopen(yol, "r"); if (f) { fclose(f); sozluk_yukle(yol); } }
    }
    qsort(G, GN, sizeof G[0], uzun_once); oyun_hazirla();
    if (!strcmp(argv[2], "x")) {                      /* sozluk ozeti: dil sayisi, ifade sayisi, cakismalar */
        char diller[128][8]; int dn = 0, cak = 0, eng = 0;
        for (int i = 0; i < GN; i++) {
            int v = 0; for (int k = 0; k < dn; k++) if (!strcmp(diller[k], G[i].dil)) v = 1;
            if (!v && dn < 128) strcpy(diller[dn++], G[i].dil);
            eng += G[i].engel;
            for (int j = i + 1; j < GN && G[j].n == G[i].n; j++)
                if (!strcmp(G[i].ifade, G[j].ifade) && (G[i].oz != G[j].oz || G[i].engel != G[j].engel)) {
                    printf("cakisma: \"%s\" %s/%s\n", G[i].ifade, G[i].dil, G[j].dil); cak++;
                }
        }
        printf("sozluk %s, ozellik %d, dil %d, ifade %d (engel %d), cakisma %d, is etiketi bolme=%" PRIu64 " ebob=%" PRIu64 " carpan=%" PRIu64 "\n",
               ONAYLI ? "onaylandi" : "onay-bekliyor", OZN, dn, GN, eng, cak, IS_ETIKET[0], IS_ETIKET[1], IS_ETIKET[2]);
        int cel = 0, ekn = 0, bey = 0; for (int g = 0; g < OYN; g++) { cel += !OY[g].anlam && OY[g].uretilen; bey += !OY[g].uretilen; ekn += OY[g].en; }
        printf("oyun %d (ornek %d, kokun baska cevap urettigi ornek %d, kokun kapsami disindaki ornek %d; anlami celisen oyun %d, kokte becerisi olmayan oyun %d; ogrenilen ek-rol %d), oyun dili:", OYN, ORNEK_TOP, ORNEK_RET, ORNEK_KAPSAM, cel, bey, ekn);
        for (int i = 0; i < ODN; i++) printf(" %s", OYUN_DIL[i]);
        printf("\n");
        if (argc > 3 && !strcmp(argv[3], "oyunlar")) for (int g = 0; g < OYN; g++) {
            printf("o%d %s ornek=%d anlam=", g + 1, OY[g].dil, OY[g].ornek);
            int v = 0; for (int is = 0; is < 3; is++) for (int p = 0; p < 5; p++) if (OY[g].anlam & (1u << (is * 5 + p))) printf("%s%s%s%s", v++ ? "," : "", IS_AD[is], p ? "." : "", P_AD[p]);
            if (!v) printf(OY[g].uretilen ? "CELISKI" : "BECERI-YOK");
            for (int i = 0; i < OY[g].en; i++) printf(" [%d:%s=%s]", OY[g].ek[i].yuva, OY[g].ek[i].ek[0] ? OY[g].ek[i].ek : "-", OY[g].ek[i].rol == 0 ? "bolunen" : OY[g].ek[i].rol == 1 ? "bolen" : "celiski");
            printf("  | %s\n", OY[g].sekil);
        }
        return 0;
    }
    ilke_yukle(argv[2]); ilke_yeniden();
    int donut = argc >= 5 && !strcmp(argv[3], "donut") ? (argv[4][0] == '1' ? 1 : argv[4][0] == '0' ? 0 : -1) : -2;
    if (donut == -1) { fprintf(stderr, "donut 0 ya da 1 olmali\n"); return 1; }
    FILE *tablo = 0;                                  /* test <tablo>: satir "sual<TAB>beklenen" (beklenen "-" ise bilmiyorum) */
    if (argc >= 5 && !strcmp(argv[3], "test")) { tablo = fopen(argv[4], "r"); if (!tablo) { fprintf(stderr, "tablo acilamadi\n"); return 2; } donut = 2; }
    /* OTURUM HAFIZASI (yon hafizasinin yerine; Onur 19 Ara: "standart bir chatta 440 kelimelik bir sohbetin o anki yaziminda
       bilginin ve gramerin uyumlulugu denetlenmesi lazim"). Bir calisma bir sohbettir, en cok 440 sozcuk; asilinca yeni sohbet.
       Her sual yazildigi anda: ayni is ve ayni sayilarla bu sohbette once verilen cevap simdikinden farkliysa B uyumsuz.
       Ilkedeki yanliş zaten okumada denetlenir. SECIM (benim): sozcuk = bosluklarla ayrilan parca; anahtar = is, nesne, sayilar. */
    static char OT_K[512][96], OT_C[512][160]; int OTN = 0, soz = 0, sohbet = 1;
    long t_dogru = 0, t_yanlis = 0, t_bil = 0, t_bilyanlis = 0, t_uyum = 0;
    char ham[4096], satir[2048], koord[64], bek[256];
    if (donut == 2) printf("--- sohbet %d\n", sohbet);
    for (;;) {
        if (tablo) {
            char t[4400]; if (!fgets(t, sizeof t, tablo)) break;
            t[strcspn(t, "\r\n")] = 0; char *sek = strchr(t, '\t'); if (!sek) continue; *sek = 0;
            snprintf(ham, sizeof ham, "%s\n", t); snprintf(bek, sizeof bek, "%s", sek + 1);
        } else if (!fgets(ham, sizeof ham, stdin)) break;
        int ws = 0; for (const char *p = ham; *p; ) { while (*p == ' ' || *p == '\t' || *p == '\n') p++; if (*p) { ws++; while (*p && *p != ' ' && *p != '\t' && *p != '\n') p++; } }
        if (soz + ws > 440) { soz = 0; OTN = 0; sohbet++; if (donut == 2) printf("--- sohbet %d\n", sohbet); }
        soz += ws;
        int cevap = oku(ham, satir, sizeof satir, koord);
        if (cevap) {                                  /* oturum hafizasi: bilgi (onceki cevap) ile simdiki okuma uyumlu mu */
            char anahtar[96], govde[160]; snprintf(anahtar, sizeof anahtar, "is=%s,p=%d,%" PRIu64 ",%" PRIu64, IS_AD[KAZ_IS], KAZ_P, KAZ_A, KAZ_B);
            size_t g = strcspn(satir + 2, "|"); snprintf(govde, sizeof govde, "%.*s", (int)g, satir + 2);
            int bul = -1; for (int i = 0; i < OTN; i++) if (!strcmp(OT_K[i], anahtar)) bul = i;
            if (bul >= 0 && strcmp(OT_C[bul], govde)) { snprintf(satir, sizeof satir, "B uyumsuz | sohbette once: %s", OT_C[bul]); cevap = 0; t_uyum++; }
            else if (bul < 0 && OTN < 512) { strcpy(OT_K[OTN], anahtar); strcpy(OT_C[OTN++], govde); }
        }
        if (donut == -2) { printf("%s\n", satir); continue; }
        int dn = donut;
        if (donut == 2) {                             /* test: donutu kod kendisi verir (ilke-test gibi), bilgi = beklenen */
            char *ham_sual = ham; ham_sual[strcspn(ham_sual, "\n")] = 0;
            if (!cevap) { if (!strcmp(bek, "-")) t_bil++; else t_bilyanlis++; printf("%s\t%s\tbeklenen=%s\n", ham_sual, satir, bek); continue; }
            size_t g = strcspn(satir + 2, "|"); char govde[160]; snprintf(govde, sizeof govde, "%.*s", (int)g, satir + 2);
            while (g && govde[g - 1] == ' ') govde[--g] = 0;
            dn = strcmp(bek, "-") && !strcmp(govde, bek) ? 1 : 0;
            if (dn) t_dogru++; else t_yanlis++;
            printf("%s\t%s\tbeklenen=%s\tdonut=%d\n", ham_sual, satir, bek, dn);
        }
        if (!koord[0]) { printf("donut yok (koordinat yok): %s\n", satir); continue; }
        int a = -1; for (int i = 0; i < AGN; i++) if (!strcmp(AG[i].k, koord)) a = i;
        if (dn == 1) {
            if (a < 0) { if (donut != 2) printf("dogru, kayit yok: %s\n", koord); continue; }   /* dogru soru yazilmaz */
            AG[a].d += DOGRU_PUAN;
        } else {
            if (a < 0 && AGN < AZAMI) { a = AGN++; strcpy(AG[a].k, koord); AG[a].d = 0; AG[a].y = 0; }
            AG[a].y += YANLIS_PUAN;
        }
        ilke_yeniden();                               /* geriye donuk: agirlik degisti, ilke ve parca 1 bastan */
        if (donut != 2) printf("%s: %s dogru=%ld yanlis=%ld %s\n", dn ? "dogru" : "yanlis", koord, AG[a].d, AG[a].y, ilkede(koord) ? "ilkede" : "ilkede degil");
        ilke_yaz(argv[2]);
    }
    if (donut == 2) printf("OZET sohbet %d, cevap dogru %ld, cevap YANLIS %ld, bilmiyorum (beklenen bilmiyorum) %ld, bilmiyorum (cevap vardi) %ld, uyumsuz %ld, ilke yanlis %d (kisa %d), agirlik %d\n",
                           sohbet, t_dogru, t_yanlis, t_bil, t_bilyanlis, t_uyum, IN, KISA_N, AGN);
    return 0;
}
