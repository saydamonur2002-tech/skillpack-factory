/* SUAL-ARA: Turkce metinden suali bulur. Model yok, ogrenme yok: yalnizca bayt karsilastirma kurallari.
   Kural: emin degilse CEVAP VERME. Tanimadigi, belirsiz ya da celisen her sual "bilmiyorum" olur. */
#ifndef SUAL_H
#define SUAL_H
#include <string.h>
#include "kok_beceri.h"

enum { S_TAMAM = 0, S_TANINMADI, S_BELIRSIZ, S_SAYI_EKSIK, S_KAPSAM_DISI };
static const char *S_AD[] = {"tamam", "sual-taninmadi", "sual-belirsiz", "sayi-eksik-ya-da-fazla", "kapsam-disi"};

typedef struct { int durum, is; uint64_t a, b; int zanni; } Sual;
typedef struct { uint64_t deger; int negatif, kesirli, tasma, yonelme, binlik, sonraki; size_t bas, son; } Sayi;

/* HAFIZA: ustanin ekledigi bilgiler (dosyadan yuklenir). Program kendisi ekleyemez. */
#define HAFIZA_AZAMI 256
typedef struct { int is; uint64_t a, b; uint32_t adet; uint64_t v[32]; } Kayit;
static char H_SOZ[3][HAFIZA_AZAMI][48]; static int H_SOZ_N[3];
static char H_ENGEL[HAFIZA_AZAMI][48]; static int H_ENGEL_N;
static Kayit H_KAYIT[HAFIZA_AZAMI]; static int H_KAYIT_N;
/* anahtar: bir isi gosteren onayli ifade. sirali=1: ilk sayi bolunen, ikinci bolen. */
static char H_ANAHTAR[HAFIZA_AZAMI][96]; static int H_ANAHTAR_IS[HAFIZA_AZAMI], H_ANAHTAR_SIRALI[HAFIZA_AZAMI], H_ANAHTAR_N;

static int harf_mi(unsigned char c) { return (c >= 'a' && c <= 'z') || c >= 0x80; }

/* kucuk harfe indir (ASCII + Turkce buyuk harfler) */
static size_t duzle(const char *g, char *c, size_t azami) {
    size_t n = 0;
    for (const unsigned char *p = (const unsigned char *)g; *p && *p != '\n' && n + 3 < azami; p++) {
        if (*p >= 'A' && *p <= 'Z') c[n++] = (char)(*p + 32);
        else if (p[0] == 0xC3 && (p[1] == 0x87 || p[1] == 0x96 || p[1] == 0x9C)) { c[n++] = (char)0xC3; c[n++] = (char)(p[1] + 0x20); p++; }
        else if (p[0] == 0xC4 && p[1] == 0x9E) { c[n++] = (char)0xC4; c[n++] = (char)0x9F; p++; }
        else if (p[0] == 0xC5 && p[1] == 0x9E) { c[n++] = (char)0xC5; c[n++] = (char)0x9F; p++; }
        else if (p[0] == 0xC4 && p[1] == 0xB0) { c[n++] = 'i'; p++; }
        else if (p[0] == 0xC3 && p[1] == 0xB7) { c[n++] = '/'; p++; }                        /* bolme isareti */
        else if (p[0] == 0xE2 && p[1] == 0x80 && p[2] == 0x99) { c[n++] = '\''; p += 2; }   /* egik kesme */
        else if (p[0] == 0xE2 && p[1] == 0x88 && p[2] == 0x92) { c[n++] = '-'; p += 2; }    /* eksi isareti */
        else c[n++] = (char)*p;
    }
    c[n] = 0; return n;
}
static int var(const char *m, const char *k) { return strstr(m, k) != 0; }
/* k gecen ama hemen ardindan 'ek' gelmeyen bir yer var mi? (carp / carpan ayrimi icin) */
static int var_ama(const char *m, const char *k, const char *ek) {
    size_t kn = strlen(k), en = strlen(ek);
    for (const char *p = m; (p = strstr(p, k)); p += kn) if (strncmp(p + kn, ek, en)) return 1;
    return 0;
}

static int sayilari_bul(const char *m, Sayi *s, int azami) {
    int n = 0; size_t i = 0, L = strlen(m);
    while (i < L) {
        if (m[i] < '0' || m[i] > '9') { i++; continue; }
        if (i && (harf_mi((unsigned char)m[i - 1]))) { while (i < L && m[i] >= '0' && m[i] <= '9') i++; continue; } /* "x2" gibi */
        Sayi y = {0}; y.bas = i;
        if (i && m[i - 1] == '-' && (i == 1 || m[i - 2] == ' ' || m[i - 2] == '(')) y.negatif = 1;
        while (i < L && m[i] >= '0' && m[i] <= '9') {
            uint64_t r = (uint64_t)(m[i] - '0');
            if (y.deger > (UINT64_MAX - r) / 10) y.tasma = 1; else y.deger = y.deger * 10 + r;
            i++;
        }
        /* binlik ayrac: 1-3 hane, sonra (.ddd)+  -> Turkce yazim geregi tam sayi; ZANNI sayilir */
        if (i - y.bas <= 3) {
            while (m[i] == '.' && m[i+1] >= '0' && m[i+1] <= '9' && m[i+2] >= '0' && m[i+2] <= '9' && m[i+3] >= '0' && m[i+3] <= '9'
                   && !(m[i+4] >= '0' && m[i+4] <= '9')) {
                for (int k = 1; k <= 3; k++) {
                    uint64_t r = (uint64_t)(m[i + k] - '0');
                    if (y.deger > (UINT64_MAX - r) / 10) y.tasma = 1; else y.deger = y.deger * 10 + r;
                }
                i += 4; y.binlik = 1;
            }
        }
        if (i + 1 < L && (m[i] == '.' || m[i] == ',') && m[i + 1] >= '0' && m[i + 1] <= '9') {
            y.kesirli = 1; i++; while (i < L && m[i] >= '0' && m[i] <= '9') i++;
        }
        y.son = i;
        /* yonelme eki: 5'e 5'a 5'ye 5'ya  ya da  "5 sayisina" */
        if (m[i] == '\'') {
            const char *e = m + i + 1; size_t k = 0; while (harf_mi((unsigned char)e[k])) k++;
            if ((k == 1 && (e[0] == 'e' || e[0] == 'a')) || (k == 2 && e[0] == 'y' && (e[1] == 'e' || e[1] == 'a'))) y.yonelme = 1;
        } else if (!strncmp(m + i, " say\xc4\xb1s\xc4\xb1na", 11)) y.yonelme = 1;
        /* sayidan sonraki sozcugun son harfi e/a ise yonelme BENZERI (yalnizca zanni yolda kullanilir) */
        {
            size_t j = i; if (m[j] == '\'') { j++; while (harf_mi((unsigned char)m[j])) j++; }
            if (m[j] == ' ') {
                size_t b = ++j; while (harf_mi((unsigned char)m[j]) || m[j] == '\'') j++;
                size_t u = j - b;
                int islev = (u == 3 && !memcmp(m + b, "ile", 3)) || (u == 2 && (!memcmp(m + b, "ve", 2) || !memcmp(m + b, "de", 2) || !memcmp(m + b, "da", 2) || !memcmp(m + b, "ne", 2)));
                if (u >= 2 && !islev && (m[j - 1] == 'e' || m[j - 1] == 'a')) y.sonraki = 1;
            }
        }
        if (n < azami) s[n] = y;
        n++;
    }
    return n;
}


/* KAPALI SOZLUK: sualdeki her sozcuk o isin onayli sozlugunde olmali. Bilinmeyen tek sozcuk -> cevap yok.
   (Sayiya ya da sozcuge kesme isaretiyle eklenen ekler sozcuk sayilmaz.) */
static const char *SOZ_ORTAK[] = {"ka\xc3\xa7", "ka\xc3\xa7t\xc4\xb1r", "nedir", "ne", "eder", "olur", "bul", "hesapla", "l\xc3\xbctfen",
    "say\xc4\xb1s\xc4\xb1", "say\xc4\xb1s\xc4\xb1n\xc4\xb1", "say\xc4\xb1s\xc4\xb1na", "say\xc4\xb1s\xc4\xb1n\xc4\xb1n", "sonu\xc3\xa7", "sonucu", "s\xc3\xb6yle", "bana", 0};
static const char *SOZ_BOLME[] = {"b\xc3\xb6l", "b\xc3\xb6l\xc3\xbc", "b\xc3\xb6l\xc3\xbcm", "b\xc3\xb6l\xc3\xbcm\xc3\xbc", "b\xc3\xb6l\xc3\xbcm\xc3\xbcnden", "kalan", "kalan\xc4\xb1",
    "b\xc3\xb6l\xc3\xbcn\xc3\xbcrse", "b\xc3\xb6l\xc3\xbcnce", "b\xc3\xb6ld\xc3\xbc\xc4\x9f\xc3\xbcm\xc3\xbczde", "b\xc3\xb6lersek", "b\xc3\xb6lersem", "ve", 0};
static const char *SOZ_EBOB[] = {"ebob", "obeb", "ile", "ve", "en", "b\xc3\xbcy\xc3\xbck", "ortak", "b\xc3\xb6leni", "b\xc3\xb6lenini", "b\xc3\xb6len",
    "say\xc4\xb1lar\xc4\xb1n\xc4\xb1n", "i\xc3\xa7in", 0};
static const char *SOZ_CARPAN[] = {"asal", "\xc3\xa7" "arpanlar\xc4\xb1na", "\xc3\xa7" "arpanlar\xc4\xb1", "\xc3\xa7" "arpanlar\xc4\xb1n\xc4\xb1", "ay\xc4\xb1r", "ay\xc4\xb1r\xc4\xb1r",
    "m\xc4\xb1s\xc4\xb1n", "nelerdir", "yaz", 0};

static int listede(const char *soz, size_t n, const char **liste) {
    for (; *liste; liste++) if (strlen(*liste) == n && !memcmp(*liste, soz, n)) return 1;
    return 0;
}
static int sozluk_tamam(const char *m, int is) {
    const char **ozel = is == IS_BOLME ? SOZ_BOLME : is == IS_EBOB ? SOZ_EBOB : SOZ_CARPAN;
    size_t i = 0, L = strlen(m);
    while (i < L) {
        unsigned char c = (unsigned char)m[i];
        if (harf_mi(c)) {
            size_t b = i; while (i < L && harf_mi((unsigned char)m[i])) i++;
            if (b && m[b - 1] == '\'') continue;                                  /* ek */
            if (!listede(m + b, i - b, SOZ_ORTAK) && !listede(m + b, i - b, ozel)) {
                int buldu = 0;
                for (int k = 0; k < H_SOZ_N[is]; k++) if (strlen(H_SOZ[is][k]) == i - b && !memcmp(H_SOZ[is][k], m + b, i - b)) buldu = 1;
                if (!buldu) return 0;
            }
        } else if ((c >= '0' && c <= '9') || c == ' ' || c == '?' || c == '.' || c == ',' || c == '!' || c == ':' || c == '(' || c == ')' || c == '\'' || c == '/' || c == '-') i++;
        else return 0;                                                          /* bilinmeyen isaret */
    }
    return 1;
}

static Sual sual_ara(const char *girdi) {
    char m[512]; Sual s = {S_TANINMADI, -1, 0, 0, 0}; Sayi y[4];
    if (strlen(girdi) > 400) return s;
    duzle(girdi, m, sizeof m);
    int n = sayilari_bul(m, y, 4);

    /* araya yazilan bolme: "A bolu B", "A / B", "A ÷ B" */
    int ara = 0;
    if (n == 2) {
        char orta[64]; size_t k = y[1].bas - y[0].son;
        if (k < sizeof orta) {
            memcpy(orta, m + y[0].son, k); orta[k] = 0;
            ara = !strcmp(orta, " b\xc3\xb6l\xc3\xbc ") || !strcmp(orta, " / ") || !strcmp(orta, "/") || !strcmp(orta, " \xc3\xb7 ");
        }
    }
    /* hafizadaki anahtar ifadeler: eslesen ifade isi belirler; ifadenin kendisi onayli sayilir (metinden silinir) */
    int h_is[3] = {0, 0, 0}, sirali = 0;
    for (int k = 0; k < H_ANAHTAR_N; k++) {
        char *p = strstr(m, H_ANAHTAR[k]);
        if (!p) continue;
        h_is[H_ANAHTAR_IS[k]] = 1; sirali |= H_ANAHTAR_SIRALI[k];
        memset(p, ' ', strlen(H_ANAHTAR[k]));
    }
    int ebob = h_is[IS_EBOB] || var(m, "ebob") || var(m, "obeb") || var(m, "en b\xc3\xbcy\xc3\xbck ortak b\xc3\xb6l");
    int carpan = h_is[IS_CARPAN] || var(m, "asal \xc3\xa7" "arpan") || (var(m, "\xc3\xa7" "arpan") && var(m, "ay\xc4\xb1r"));
    int bolme = h_is[IS_BOLME] || ara || var_ama(m, "b\xc3\xb6l", "en");            /* "bol..." ama "bolen" degil */
    /* suali baska bir ise ceviren sozcukler: varsa cevap verme */
    int engel = var(m, "topla") || var(m, "\xc3\xa7\xc4\xb1kar") || var(m, "ekle") || var(m, "fark") || var(m, "k\xc3\xb6k")
             || var(m, "kare") || var(m, "\xc3\xbcs") || var(m, "ekok") || var(m, "okek") || var(m, "ortak kat")
             || var_ama(m, "\xc3\xa7" "arp", "an") || var(m, "b\xc3\xb6lme") || var(m, "de\xc4\x9fil") || var(m, "hari\xc3\xa7")
             || var(m, "y\xc3\xbczde") || var(m, "%") || var(m, "ortalama") || var(m, "+") || var(m, "*");
    if (carpan && (var(m, "ka\xc3\xa7") || var(m, "say\xc4\xb1s\xc4\xb1 ka") || var(m, "en b\xc3\xbcy\xc3\xbck") || var(m, "en k\xc3\xbc\xc3\xa7\xc3\xbck") || var(m, "toplam"))) engel = 1;
    if (ebob && (var(m, "b\xc3\xb6l\xc3\xbcm") || var(m, "kalan"))) engel = 1;

    for (int k = 0; k < H_ENGEL_N; k++) if (var(m, H_ENGEL[k])) engel = 1;
    if (ebob + carpan + bolme == 0) return s;
    if (ebob + carpan + bolme > 1 || engel) { s.durum = S_BELIRSIZ; return s; }
    s.is = ebob ? IS_EBOB : carpan ? IS_CARPAN : IS_BOLME;
    if (!sozluk_tamam(m, s.is)) s.zanni = 1;          /* bilinmeyen sozcuk: sual BENZERLIKLE anlasildi */
    int gerek = s.is == IS_CARPAN ? 1 : 2;
    if (n != gerek) { s.durum = S_SAYI_EKSIK; return s; }
    for (int i = 0; i < n; i++) if (y[i].negatif || y[i].kesirli || y[i].tasma) { s.durum = S_KAPSAM_DISI; return s; }
    if (s.is == IS_BOLME) {
        if (ara || sirali) { s.a = y[0].deger; s.b = y[1].deger; }
        else if (y[0].yonelme != y[1].yonelme) { s.a = y[y[0].yonelme].deger; s.b = y[y[1].yonelme].deger; } /* yonelme eki alan bolendir */
        else if (y[0].sonraki != y[1].sonraki) { s.a = y[y[0].sonraki].deger; s.b = y[y[1].sonraki].deger; s.zanni = 1; }
        else { s.durum = S_BELIRSIZ; return s; }                 /* hangisi bolen belli degil: illet yok */
    } else { s.a = y[0].deger; s.b = n > 1 ? y[1].deger : 0; }
    for (int i = 0; i < n; i++) if (y[i].binlik) s.zanni = 1;
    s.durum = S_TAMAM; return s;
}
#endif
