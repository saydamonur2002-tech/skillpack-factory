/* Kok beceri: URET -> DOGRULA -> KAPI. Karekok yok. Uc is, her biri kendi bagimsiz dogrulayicisiyla.
   Dogrulanmayan hicbir sonuc kapidan gecmez. Yalnizca tam sayi / bit islemi; kayan nokta, tablo, model yok. */
#ifndef KOK_BECERI_H
#define KOK_BECERI_H
#include <stdint.h>
typedef unsigned __int128 u128;
typedef __int128 i128;

enum { IS_BOLME = 0, IS_EBOB = 1, IS_CARPAN = 2 };
enum { TURETILDI = 0, ANTINOMI = 1, KAPSAM_DISI = 2 };

typedef struct {
    uint32_t durum, adet;          /* adet: carpan sayisi */
    uint64_t c[4];                 /* bolme: bolum, kalan | ebob: g, s, t (isaretli) */
    uint32_t carpan[32];
} Sonuc;

static inline uint64_t karistir(uint64_t z) {
    z += 0x9E3779B97F4A7C15ull;
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return z ^ (z >> 31);
}

/* ---------- 1) BOLME: 64 bit, kaydir-cikar (64 adim) ---------- */
static inline void bolme_uret(uint64_t x, uint64_t d, uint64_t *q, uint64_t *r) {
    uint64_t bolum = 0, kalan = 0;
    for (int i = 63; i >= 0; i--) {
        uint64_t tasma = kalan >> 63;
        kalan = (kalan << 1) | ((x >> i) & 1);
        if (tasma || kalan >= d) { kalan -= d; bolum |= (uint64_t)1 << i; }
    }
    *q = bolum; *r = kalan;
}
/* dogrulayici: carpma ile. q*d + r = x ve r < d (128 bit, tasmasiz) */
static inline int bolme_dogrula(uint64_t x, uint64_t d, uint64_t q, uint64_t r) {
    return r < d && (u128)q * d + r == (u128)x;
}

/* ---------- 2) EBOB: 32 bit, genisletilmis Oklid (bolme_uret ile); sertifika: s*a + t*b = g ---------- */
static inline void ebob_uret(uint64_t a, uint64_t b, uint64_t *g, int64_t *s, int64_t *t) {
    int64_t r0 = (int64_t)a, r1 = (int64_t)b, s0 = 1, s1 = 0, t0 = 0, t1 = 1;
    while (r1 != 0) {
        uint64_t q, r; bolme_uret((uint64_t)r0, (uint64_t)r1, &q, &r);
        int64_t n;
        r0 = r1; r1 = (int64_t)r;
        n = s0 - (int64_t)q * s1; s0 = s1; s1 = n;
        n = t0 - (int64_t)q * t1; t0 = t1; t1 = n;
    }
    *g = (uint64_t)r0; *s = s0; *t = t0;
}
/* dogrulayici: g ikisini de boler (islemcinin kendi bolmesiyle) ve Bezout esitligi tutar.
   g|a, g|b  => g ortak bolen;  s*a + t*b = g  => her ortak bolen g'yi boler  => g = EBOB. */
static inline int ebob_dogrula(uint64_t a, uint64_t b, uint64_t g, int64_t s, int64_t t) {
    if (g == 0) return 0;
    return a % g == 0 && b % g == 0 && (i128)s * (i128)a + (i128)t * (i128)b == (i128)g;
}

/* ---------- 3) ASAL CARPANLARA AYIRMA: 32 bit, deneme bolmesi ---------- */
static inline uint32_t carpan_uret(uint32_t x, uint32_t *c) {
    uint32_t n = 0;
    while ((x & 1) == 0) { c[n++] = 2; x >>= 1; }
    for (uint64_t p = 3; p * p <= x; p += 2)
        while (x % p == 0) { c[n++] = (uint32_t)p; x /= (uint32_t)p; }
    if (x > 1) c[n++] = x;
    return n;
}
static inline uint64_t us_mod(uint64_t t, uint64_t u, uint64_t m) {
    uint64_t s = 1; t %= m;
    while (u) { if (u & 1) s = s * t % m; t = t * t % m; u >>= 1; }
    return s;
}
/* asallik: Miller-Rabin, tabanlar 2, 7, 61 (32 bit icin kesin sonuc verir; deneme bolmesinden bagimsiz) */
static inline int asal_mi(uint32_t n) {
    if (n < 2) return 0;
    if (n == 2 || n == 7 || n == 61) return 1;
    if ((n & 1) == 0) return 0;
    uint32_t d = n - 1; int r = 0;
    while ((d & 1) == 0) { d >>= 1; r++; }
    static const uint32_t taban[3] = {2, 7, 61};
    for (int i = 0; i < 3; i++) {
        uint64_t y = us_mod(taban[i], d, n);
        if (y == 1 || y == n - 1) continue;
        int gecti = 0;
        for (int j = 1; j < r; j++) { y = y * y % n; if (y == n - 1) { gecti = 1; break; } }
        if (!gecti) return 0;
    }
    return 1;
}
/* dogrulayici: carpanlarin carpimi x eder, her carpan asal, sira azalmayan */
static inline int carpan_dogrula(uint32_t x, const uint32_t *c, uint32_t n) {
    if (n == 0 || n > 32) return 0;
    u128 carpim = 1;
    for (uint32_t i = 0; i < n; i++) {
        if (!asal_mi(c[i]) || (i && c[i] < c[i - 1])) return 0;
        carpim *= c[i];
        if (carpim > 0xFFFFFFFFu) return 0;
    }
    return carpim == x;
}

/* ---------- KAPI: yalnizca dogrulanan sonuc gecer. boz != 0: uretici kasitli bozulur ---------- */
static inline Sonuc kok_beceri(int is, uint64_t a, uint64_t b, int boz) {
    Sonuc s = {0};
    if (is == IS_BOLME) {
        if (b == 0) { s.durum = KAPSAM_DISI; return s; }
        uint64_t q, r; bolme_uret(a, b, &q, &r);
        if (boz == 1) q ^= 1; else if (boz == 2) r += 1;
        if (!bolme_dogrula(a, b, q, r)) { s.durum = ANTINOMI; return s; }
        s.c[0] = q; s.c[1] = r;
    } else if (is == IS_EBOB) {
        if ((a == 0 && b == 0) || (a >> 32) || (b >> 32)) { s.durum = KAPSAM_DISI; return s; }
        uint64_t g; int64_t x, y; ebob_uret(a, b, &g, &x, &y);
        if (boz == 1) g += 1; else if (boz == 2) x += 1;
        if (!ebob_dogrula(a, b, g, x, y)) { s.durum = ANTINOMI; return s; }
        s.c[0] = g; s.c[1] = (uint64_t)x; s.c[2] = (uint64_t)y;
    } else {
        if (a < 2 || (a >> 32)) { s.durum = KAPSAM_DISI; return s; }
        uint32_t c[32]; uint32_t n = carpan_uret((uint32_t)a, c);
        if (boz == 1) c[0] += 1; else if (boz == 2) { c[n - 1] = 1; }
        if (!carpan_dogrula((uint32_t)a, c, n)) { s.durum = ANTINOMI; return s; }
        s.adet = n; for (uint32_t i = 0; i < n; i++) s.carpan[i] = c[i];
    }
    return s;
}

/* belirlenimli girdi: i. is */
static inline void girdi_uret(uint64_t i, int *is, uint64_t *a, uint64_t *b) {
    uint64_t r1 = karistir(i), r2 = karistir(r1), r3 = karistir(r2);
    *is = (int)(i % 3);
    if (*is == IS_BOLME) { *a = r1 >> (r3 & 63); *b = r2 >> ((r3 >> 8) & 63); }
    else if (*is == IS_EBOB) { uint64_t k = (r3 >> 40) & 0xFFF; *a = ((r1 >> 44) * (k + 1)) & 0xFFFFFFFFull; *b = ((r2 >> 44) * (k + 1)) & 0xFFFFFFFFull; }
    else { *a = (uint32_t)(r1 >> (32 + (r3 & 31))); *b = 0; }
}
static inline uint64_t ozet_kat(uint64_t karma, uint64_t i, const Sonuc *s) {
    uint64_t h = karistir(i ^ ((uint64_t)s->durum << 60) ^ s->adet);
    for (int k = 0; k < 4; k++) h = karistir(h ^ s->c[k]);
    for (uint32_t k = 0; k < s->adet; k++) h = karistir(h ^ s->carpan[k]);
    return karma ^ h;
}
#endif
