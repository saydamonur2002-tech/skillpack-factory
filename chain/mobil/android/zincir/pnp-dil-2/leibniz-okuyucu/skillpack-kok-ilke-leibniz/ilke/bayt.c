/* bayt.c — 8 BIT (1 BAYT) SISTEM. Noron yok, agirlik yok, ondalik sayi yok: 0/1 girdi, kayit, tablo.
 *
 * Girdi 8 bittir (daha dar gorevlerde ust bitler 0). Olasi 256 girdi vardir.
 *   KUME    : yer degistirmesi iki kaydi celistirmeyen girdi konumlari bir kumedir; kume yalnizca
 *             "kac tane 1 var" degerini tasir (sirali bitler + ikili sayi). Dogrudan celiski kesin
 *             iptal; dolayli celiskide yalnizca olasi suclular askiya alinir.
 *   PARCA   : iki girisli 0/1 hucrelerden kurulan, en fazla 3 hucreli her sey. Parca ciktisiyla
 *             (256 girdideki 0/1 dizisiyle) tanilir; ayni ciktiyi veren semalar tek parcadir.
 *   CEVAP   : 1) Sorulan girdi (kume degeriyle) kayitta varsa cevap kayittan yazilir.
 *             2) Yoksa BUTUN kayitlara uyan parcalardan en basitinin dedigi yon (net 0 ya da 1).
 *             3) Hicbir parca butun kayitlara uymuyorsa kayitlar bir girdinin degerine gore iki
 *                kumeye ayrilir (o girdi 0 olanlar / 1 olanlar) ve her kumede ayri parca aranir.
 *                Gerekirse iki girdiye gore dort kumeye ayrilir. Yine en basit toplam secilir.
 *             4) O da olmazsa cevap cikmaz (0 sayilir ve ayrica raporlanir).
 * TEST: standart ayirma. Kayitlarin bir bolumu sisteme verilir, kalan girdiler sorulur.
 *       Test sirasinda onay/ret YOK (duzeltme kurali calismaz); sistem tek seferde cevap verir.
 * DENGE (istege bagli): her hucrenin tablosu esitlik noktasinda olmali (bir giris degisince ciktinin
 *       degisme beklentisi tam 1.0). FARKLI/ESIT tablolari (2.0) disarida kalir.
 * TEKRARLI TEST (A yuzdesi verilirse): A grubu sorulur, onay/retleri kayda gecer, ayni A yeniden sorulur.
 *       B grubu hic geri bildirim almaz; ogrenmenin sorulmamis girdilere yayilip yayilmadigini olcer.
 * TASIMA: daha once tam ogrenilmis 3 bitlik bir gorevin kayitlari verilirse, o gorevin kurali
 *       tek bir hucre (parca) olarak yeni gorevde kullanilir.
 * Kullanim: ./bayt <veri.txt> <kayit_yuzdesi> [kosu_sayisi] [denge 0|1] [A_yuzdesi] [tasinan_gorev.txt ...]
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint64_t w[4]; } V;
static V vand(V a, V b) { for (int i = 0; i < 4; i++) a.w[i] &= b.w[i]; return a; }
static V vxor(V a, V b) { for (int i = 0; i < 4; i++) a.w[i] ^= b.w[i]; return a; }
static V vnot(V a) { for (int i = 0; i < 4; i++) a.w[i] = ~a.w[i]; return a; }
static int vsifir(V a) { return !(a.w[0] | a.w[1] | a.w[2] | a.w[3]); }
static int vesit(V a, V b) { return a.w[0] == b.w[0] && a.w[1] == b.w[1] && a.w[2] == b.w[2] && a.w[3] == b.w[3]; }
static void vkur(V *a, int i) { a->w[i >> 6] |= 1ULL << (i & 63); }

static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

#define MAXP 6000000
#define HS (1u << 24)
#define INF 200
static V *PV; static uint8_t *PC; static int32_t *HT; static int np;
static V D;                                    /* gorevde var olan girdiler */
static int SEC, NADAY; static unsigned ADAY[8]; static long secim[9]; static const char *ADAYAD[8];
static int NLIB; static unsigned LIB[8];        /* tasinan kurallar: daha once ogrenilmis 3 girisli gorevlerin tablolari */
static int DENGE;                              /* 1: yalnizca esitlik noktasindaki tablolar (yayilma tam 1.0) */

static void ekle(V f, int c) {
    uint64_t h = (f.w[0] * 0x9E3779B97F4A7C15ULL) ^ (f.w[1] * 0xBF58476D1CE4E5B9ULL) ^ (f.w[2] * 0x94D049BB133111EBULL) ^ (f.w[3] * 0xD6E8FEB86659FD93ULL);
    uint32_t i = (uint32_t)(h >> 40) & (HS - 1);
    while (HT[i] >= 0) { if (vesit(PV[HT[i]], f)) { if (c < PC[HT[i]]) PC[HT[i]] = (uint8_t)c; return; } i = (i + 1) & (HS - 1); }
    if (np >= MAXP) return;
    HT[i] = np; PV[np] = f; PC[np] = (uint8_t)c; np++;
}
static void birlestir(V a, V b, int c) {
    V r[4];
    for (int q = 0; q < 4; q++) r[q] = vand(vand((q & 1) ? a : vnot(a), (q & 2) ? b : vnot(b)), D);
    for (int t = 1; t < 15; t++) {             /* sabit tablolar (0 ve 15) bilgi tasimaz */
        if (DENGE && (t == 6 || t == 9)) continue;   /* FARKLI/ESIT: yayilma 2.0, kaos tarafi */
        V f = {{0, 0, 0, 0}};
        for (int q = 0; q < 4; q++) if (t >> q & 1) for (int i = 0; i < 4; i++) f.w[i] |= r[q].w[i];
        ekle(f, c);
    }
}

/* Ogrenilmis kurali (3 girisli tablo) tek hucre olarak uygula. */
static void lib_uygula(unsigned tab, V a, V b, V c, int cost) {
    V f = {{0, 0, 0, 0}};
    for (int q = 0; q < 8; q++) if (tab >> q & 1) {
        V r = vand(vand((q & 1) ? a : vnot(a), (q & 2) ? b : vnot(b)), (q & 4) ? c : vnot(c));
        for (int i = 0; i < 4; i++) f.w[i] |= r.w[i]; }
    f = vand(f, D);
    if (!vsifir(f) && !vesit(f, D)) ekle(f, cost);
}

static int NB;                                  /* gorevin gercek bit sayisi */
static int TI[28], TJ[28];
static int canon[256];

/* Kayitlardan kumeleri kur; canon[] her girdiyi kume icinde siralanmis haline goturur. Donus: deger araligi. */
static int kumeler(const int *ry, int *blok, int *nkume) {
    int canli[28], aktif[8];
    for (int i = 0; i < 8; i++) { int g0 = 0, g1 = 0; for (int z = 0; z < 256; z++) if (ry[z] >= 0) { if (z >> i & 1) g1 = 1; else g0 = 1; } aktif[i] = g0 && g1; }
    for (int q = 0; q < 28; q++) {
        canli[q] = aktif[TI[q]] && aktif[TJ[q]];
        for (int z = 0; z < 256 && canli[q]; z++) { if (ry[z] < 0) continue;
            int bi = z >> TI[q] & 1, bj = z >> TJ[q] & 1, w = (z & ~(1 << TI[q]) & ~(1 << TJ[q])) | bj << TI[q] | bi << TJ[q];
            if (ry[w] >= 0 && ry[w] != ry[z]) canli[q] = 0; }          /* dogrudan celiski: kesin iptal */
    }
    for (;;) {
        for (int i = 0; i < 8; i++) {
            blok[i] = i;
            for (int b = 0; b < i; b++) { int var = 0, uyar = 1;
                for (int m = 0; m < i; m++) if (blok[m] == b) { var = 1;
                    int q2 = -1; for (int q = 0; q < 28; q++) if (TI[q] == m && TJ[q] == i) q2 = q;
                    if (canli[q2] != 1) uyar = 0; }
                if (var && uyar) { blok[i] = b; break; } }
        }
        for (int z = 0; z < 256; z++) { int w = 0;
            for (int b = 0; b < 8; b++) { int say = 0; for (int i = 0; i < 8; i++) if (blok[i] == b && (z >> i & 1)) say++;
                for (int i = 0; i < 8 && say; i++) if (blok[i] == b) { w |= 1 << i; say--; } }
            canon[z] = w; }
        int cy[256], kim[256], z1 = -1, z2 = -1;
        for (int i = 0; i < 256; i++) cy[i] = -1;
        for (int z = 0; z < 256 && z1 < 0; z++) if (ry[z] >= 0) {
            if (cy[canon[z]] < 0) { cy[canon[z]] = ry[z]; kim[canon[z]] = z; }
            else if (cy[canon[z]] != ry[z]) { z1 = kim[canon[z]]; z2 = z; } }
        if (z1 < 0) break;
        int fark = z1 ^ z2, aski = 0;                                    /* dolayli celiski: olasi suclular askiya */
        for (int q = 0; q < 28; q++) if (canli[q] == 1 && blok[TI[q]] == blok[TJ[q]] && (fark >> TI[q] & 1) && (fark >> TJ[q] & 1)
            && ((z1 >> TI[q] & 1) != (z1 >> TJ[q] & 1))) { canli[q] = 2; aski++; }
        if (!aski) for (int q = 0; q < 28; q++) if (canli[q] == 1 && blok[TI[q]] == blok[TJ[q]] && ((fark >> TI[q] & 1) || (fark >> TJ[q] & 1))) canli[q] = 2;
    }
    int aralik = 1; *nkume = 0;
    for (int b = 0; b < 8; b++) { int m = 0; for (int i = 0; i < 8; i++) if (blok[i] == b && i < NB) m++; if (m) { (*nkume)++; aralik *= m + 1; } }
    return aralik;
}

/* Parcalar: girdi sinyalleri (0 hucre), sonra 1, 2 ve 3 hucreli butun birlesimler. */
static void parcalari_kur(const int *blok) {
    np = 0; memset(HT, 0xFF, HS * sizeof(int32_t));
    V F[24]; int nf = 0;
    for (int j = 0; j < 8; j++) { V f = {{0, 0, 0, 0}}; for (int z = 0; z < 256; z++) if (canon[z] >> j & 1) vkur(&f, z); F[nf++] = vand(f, D); }
    for (int b = 0; b < 8; b++) { int m = 0; for (int i = 0; i < 8; i++) if (blok[i] == b) m++;
        if (m < 2) continue;
        int nbit = m <= 3 ? 2 : m <= 7 ? 3 : 4;
        for (int k = 0; k < nbit; k++) { V f = {{0, 0, 0, 0}};
            for (int z = 0; z < 256; z++) { int say = 0; for (int i = 0; i < 8; i++) if (blok[i] == b && (z >> i & 1)) say++; if (say >> k & 1) vkur(&f, z); }
            F[nf++] = vand(f, D); } }
    for (int j = 0; j < nf; j++) if (!vsifir(F[j]) && !vesit(F[j], D)) ekle(F[j], 0);
    int n0 = np;
    for (int i = 0; i < n0; i++) for (int j = i; j < n0; j++) birlestir(PV[i], PV[j], 1);
    int nA = np;                                 /* [n0,nA): iki girisli 1 hucreli parcalar */
    for (int l = 0; l < NLIB; l++)               /* tasinan kural, girdilerin her uclusune: 1 hucre */
        for (int i = 0; i < n0; i++) for (int j = 0; j < n0; j++) for (int k = 0; k < n0; k++) lib_uygula(LIB[l], PV[i], PV[j], PV[k], 1);
    int n1 = np;                                 /* [nA,n1): tasinan kuralla kurulan 1 hucreli parcalar */
    for (int l = 0; l < NLIB; l++) {
        for (int p = n0; p < n1; p++) for (int i = 0; i < n0; i++) for (int j = 0; j < n0; j++) {      /* 2 hucre */
            lib_uygula(LIB[l], PV[p], PV[i], PV[j], 2); lib_uygula(LIB[l], PV[i], PV[p], PV[j], 2); lib_uygula(LIB[l], PV[i], PV[j], PV[p], 2); }
        for (int i = 0; i < n0; i++) for (int p = nA; p < n1; p++) for (int q = nA; q < n1; q++) {     /* 3 hucre: tasinan kuralin ic ice hali */
            lib_uygula(LIB[l], PV[i], PV[p], PV[q], 3); lib_uygula(LIB[l], PV[p], PV[i], PV[q], 3); lib_uygula(LIB[l], PV[p], PV[q], PV[i], 3); }
    }
    for (int i = 0; i < n0; i++) for (int j = n0; j < n1; j++) birlestir(PV[i], PV[j], 2);
    for (int i = n0; i < n1; i++) for (int j = i; j < n1; j++) birlestir(PV[i], PV[j], 3);
}

static V ZB[8];                                 /* i. biti 1 olan girdiler */
static int mn(int a, int b) { return a < b ? a : b; }

/* Donus: cevap (0/1). *kaynak: 1 parca, 2 tek bolme, 3 cift bolme, 4 cevap cikmadi. */
static int sor(V M, V T, int x, int *kaynak, int *esit) {
    int b0 = INF, b1 = INF, s0[8], s1[8], o[8], gec[8]; V SIDE[8];
    for (int i = 0; i < 8; i++) { s0[i] = s1[i] = o[i] = INF; SIDE[i] = (x >> i & 1) ? ZB[i] : vnot(ZB[i]);
        gec[i] = i < NB && !vsifir(vand(M, SIDE[i])) && !vsifir(vand(M, vnot(SIDE[i]))); }
    int xw = x >> 6; uint64_t xm = 1ULL << (x & 63);
    for (int p = 0; p < np; p++) {
        V d = vand(vxor(PV[p], T), M); int c = PC[p], v = (PV[p].w[xw] & xm) != 0;
        if (vsifir(d)) { if (v) b1 = mn(b1, c); else b0 = mn(b0, c); }
        for (int i = 0; i < NB; i++) if (gec[i]) {
            if (vsifir(vand(d, SIDE[i]))) { if (v) s1[i] = mn(s1[i], c); else s0[i] = mn(s0[i], c); }
            if (vsifir(vand(d, vnot(SIDE[i])))) o[i] = mn(o[i], c); }
    }
    int t0 = b0, t1 = b1, k0 = 1, k1 = 1;
    for (int i = 0; i < NB; i++) if (gec[i] && o[i] < INF) {
        if (s0[i] < INF && s0[i] + o[i] + 1 < t0) { t0 = s0[i] + o[i] + 1; k0 = 2; }
        if (s1[i] < INF && s1[i] + o[i] + 1 < t1) { t1 = s1[i] + o[i] + 1; k1 = 2; } }
    if (t0 >= INF && t1 >= INF) {                                         /* iki girdiye gore dort kume */
        static int q0[28], q1[28], qo[28][3]; static V Q[28][4]; int ok[28], npair = 0, PI[28], PJ[28];
        for (int i = 0; i < NB; i++) for (int j = i + 1; j < NB; j++) { PI[npair] = i; PJ[npair] = j; npair++; }
        for (int q = 0; q < npair; q++) { q0[q] = q1[q] = INF; ok[q] = 1;
            Q[q][0] = vand(SIDE[PI[q]], SIDE[PJ[q]]); Q[q][1] = vand(vnot(SIDE[PI[q]]), SIDE[PJ[q]]);
            Q[q][2] = vand(SIDE[PI[q]], vnot(SIDE[PJ[q]])); Q[q][3] = vand(vnot(SIDE[PI[q]]), vnot(SIDE[PJ[q]]));
            if (vsifir(vand(M, Q[q][0]))) ok[q] = 0;
            for (int k = 0; k < 3; k++) qo[q][k] = INF; }
        for (int p = 0; p < np; p++) {
            V d = vand(vxor(PV[p], T), M); int c = PC[p], v = (PV[p].w[xw] & xm) != 0;
            for (int q = 0; q < npair; q++) if (ok[q]) {
                if (vsifir(vand(d, Q[q][0]))) { if (v) q1[q] = mn(q1[q], c); else q0[q] = mn(q0[q], c); }
                for (int k = 0; k < 3; k++) if (c < qo[q][k] && vsifir(vand(d, Q[q][k + 1]))) qo[q][k] = c; }
        }
        for (int q = 0; q < npair; q++) if (ok[q] && qo[q][0] < INF && qo[q][1] < INF && qo[q][2] < INF) {
            int ot = qo[q][0] + qo[q][1] + qo[q][2] + 3;
            if (q0[q] < INF && q0[q] + ot < t0) { t0 = q0[q] + ot; k0 = 3; }
            if (q1[q] < INF && q1[q] + ot < t1) { t1 = q1[q] + ot; k1 = 3; } }
    }
    if (t0 >= INF && t1 >= INF) { *kaynak = 4; return 0; }
    if (t0 == t1) (*esit)++;
    if (t1 < t0) { *kaynak = k1; return 1; }
    *kaynak = k0; return 0;
}

/* Butun kayitlari aciklayan en basit kurulusun hucre sayisi (parca, tek bolme ya da cift bolme). */
static int aciklama(V M, V T) {
    int best = INF, o0[8], o1[8], gec[8];
    for (int i = 0; i < 8; i++) { o0[i] = o1[i] = INF; gec[i] = i < NB && !vsifir(vand(M, ZB[i])) && !vsifir(vand(M, vnot(ZB[i]))); }
    for (int p = 0; p < np; p++) {
        V d = vand(vxor(PV[p], T), M); int c = PC[p];
        if (vsifir(d)) best = mn(best, c);
        for (int i = 0; i < NB; i++) if (gec[i]) {
            if (c < o1[i] && vsifir(vand(d, ZB[i]))) o1[i] = c;
            if (c < o0[i] && vsifir(vand(d, vnot(ZB[i])))) o0[i] = c; }
    }
    for (int i = 0; i < NB; i++) if (gec[i] && o0[i] < INF && o1[i] < INF) best = mn(best, o0[i] + o1[i] + 1);
    if (best < INF) return best;
    for (int i = 0; i < NB; i++) for (int j = i + 1; j < NB; j++) {
        V Q[4]; int qc[4] = {INF, INF, INF, INF};
        Q[0] = vand(ZB[i], ZB[j]); Q[1] = vand(vnot(ZB[i]), ZB[j]); Q[2] = vand(ZB[i], vnot(ZB[j])); Q[3] = vand(vnot(ZB[i]), vnot(ZB[j]));
        for (int p = 0; p < np; p++) { V d = vand(vxor(PV[p], T), M); int c = PC[p];
            for (int k = 0; k < 4; k++) if (c < qc[k] && vsifir(vand(d, Q[k]))) qc[k] = c; }
        if (qc[0] < INF && qc[1] < INF && qc[2] < INF && qc[3] < INF) best = mn(best, qc[0] + qc[1] + qc[2] + qc[3] + 3);
    }
    return best;
}

/* Eldeki kayitlarla sistemi kur ve sira[a..b) girdilerini sor. Donus: dogru sayisi. */
static int tur(const int *ry, const int *gx, const int *gy, const int *sira, int a, int b) {
    int blok[8], nkume, cy[256], esit = 0, d = 0; V M, T; memset(&M, 0, sizeof M); memset(&T, 0, sizeof T);
    for (int z = 0; z < 256; z++) if (ry[z] >= 0) { vkur(&M, z); if (ry[z]) vkur(&T, z); }
    kumeler(ry, blok, &nkume); parcalari_kur(blok);
    for (int i = 0; i < 256; i++) cy[i] = -1;
    for (int z = 0; z < 256; z++) if (ry[z] >= 0) cy[canon[z]] = ry[z];
    for (int i = a; i < b; i++) { int x = gx[sira[i]], kaynak = 0;
        int cevap = cy[canon[x]] >= 0 ? cy[canon[x]] : sor(M, T, x, &kaynak, &esit);
        d += (cevap == gy[sira[i]]); }
    return d;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "kullanim: ./bayt <veri.txt> <kayit_yuzdesi> [kosu]\n"); return 1; }
    int yuzde = atoi(argv[2]), KOSU = argc > 3 ? atoi(argv[3]) : 20;
    DENGE = argc > 4 ? atoi(argv[4]) : 0;
    int gx[256], gy[256], n = 0; char satir[64]; int etiket;
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("veri"); return 1; }
    while (fscanf(f, "%63s %d", satir, &etiket) == 2 && n < 256) {
        NB = (int)strlen(satir); if (NB > 8) { fprintf(stderr, "gorev 8 bitten genis\n"); return 1; }
        int x = 0; for (int j = 0; j < NB; j++) if (satir[j] == '1') x |= 1 << j;
        gx[n] = x; gy[n] = etiket; n++;
    }
    fclose(f);
    PV = malloc((size_t)MAXP * sizeof(V)); PC = malloc(MAXP); HT = malloc(HS * sizeof(int32_t));
    { int q = 0; for (int i = 0; i < 8; i++) for (int j = i + 1; j < 8; j++) { TI[q] = i; TJ[q] = j; q++; } }
    memset(&D, 0, sizeof D); for (int i = 0; i < n; i++) vkur(&D, gx[i]);
    for (int i = 0; i < 8; i++) { memset(&ZB[i], 0, sizeof(V)); for (int z = 0; z < 256; z++) if (z >> i & 1) vkur(&ZB[i], z); }

    int ayuzde = argc > 5 ? atoi(argv[5]) : 0;
    if (argc > 6 && !strcmp(argv[6], "sec")) SEC = 1;
    for (int a = 6 + SEC; a < argc && NLIB < 8; a++) {   /* onceden ogrenilmis basit gorevler: kayitlarindan tablo cikar, parca olarak tasi */
        FILE *lf = fopen(argv[a], "r"); if (!lf) { perror("tasinan gorev"); return 1; }
        unsigned tab = 0; char ls[64]; int ly, adet = 0;
        while (fscanf(lf, "%63s %d", ls, &ly) == 2) { if (strlen(ls) != 3) { fprintf(stderr, "tasinan gorev 3 bit olmali\n"); return 1; }
            int q = (ls[0] == '1') | (ls[1] == '1') << 1 | (ls[2] == '1') << 2; if (ly) tab |= 1u << q; adet++; }
        fclose(lf);
        if (adet != 8) { fprintf(stderr, "tasinan gorev tam ogrenilmemis (8 kayit gerekli)\n"); return 1; }
        ADAYAD[NLIB] = argv[a]; LIB[NLIB++] = tab; printf("%s kural: %s (tablo %02x)\n", SEC ? "aday" : "tasinan", argv[a], tab);
    }
    if (ayuzde) {   /* TEKRARLI TEST: A grubu iki kez sorulur; arada A'nin onay/retleri kayda gecer. B hic geri bildirim almaz. */
        int nk0 = (n * yuzde + 99) / 100, na = (n * ayuzde + 99) / 100, nb = n - nk0 - na;
        long a1 = 0, a2 = 0, b1 = 0, b2 = 0, ret = 0;
        rs = 0x1234567ULL * (uint64_t)(n + 7 * NB + yuzde) + 0x9E3779B97F4A7C15ULL;
        for (int r = 0; r < KOSU; r++) {
            int sira[256], ry[256]; for (int i = 0; i < n; i++) sira[i] = i;
            for (int i = n - 1; i > 0; i--) { int j = (int)(rnd() % (uint64_t)(i + 1)); int t = sira[i]; sira[i] = sira[j]; sira[j] = t; }
            for (int i = 0; i < 256; i++) ry[i] = -1;
            for (int i = 0; i < nk0; i++) ry[gx[sira[i]]] = gy[sira[i]];
            int d = tur(ry, gx, gy, sira, nk0, nk0 + na); a1 += d; ret += na - d;
            b1 += tur(ry, gx, gy, sira, nk0 + na, n);
            for (int i = nk0; i < nk0 + na; i++) ry[gx[sira[i]]] = gy[sira[i]];      /* onay da ret de dogru ciktiyi kayda gecirir */
            a2 += tur(ry, gx, gy, sira, nk0, nk0 + na);
            b2 += tur(ry, gx, gy, sira, nk0 + na, n);
        }
        printf("gorev=%s denge=%s: baslangic kaydi %d, A grubu %d soru, B grubu %d soru, %d kosu\n", argv[1], DENGE ? "VAR" : "YOK", nk0, na, nb, KOSU);
        printf("  A (ayni test)      1. tur %%%.1f  ->  2. tur %%%.1f   (1. turda kosu basina %.1f ret)\n", 100.0 * a1 / (na * KOSU), 100.0 * a2 / (na * KOSU), (double)ret / KOSU);
        printf("  B (hic sorulmamis) once   %%%.1f  ->  sonra  %%%.1f\n", 100.0 * b1 / (nb * KOSU), 100.0 * b2 / (nb * KOSU));
        return 0;
    }
    if (SEC) { NADAY = NLIB; for (int l = 0; l < NLIB; l++) ADAY[l] = LIB[l]; NLIB = 0; }
    int nk = (n * yuzde + 99) / 100, nt = n - nk;
    long dogru = 0, toplam = 0, kay[5] = {0}, kayd[5] = {0}, esit = 0, taban = 0, parca_top = 0, aralik_top = 0, kume_top = 0;
    rs = 0x1234567ULL * (uint64_t)(n + 7 * NB + yuzde) + 0x9E3779B97F4A7C15ULL;
    for (int r = 0; r < KOSU; r++) {
        int sira[256]; for (int i = 0; i < n; i++) sira[i] = i;
        for (int i = n - 1; i > 0; i--) { int j = (int)(rnd() % (uint64_t)(i + 1)); int t = sira[i]; sira[i] = sira[j]; sira[j] = t; }
        int ry[256], blok[8], nkume, bir = 0; V M, T; memset(&M, 0, sizeof M); memset(&T, 0, sizeof T);
        for (int i = 0; i < 256; i++) ry[i] = -1;
        for (int i = 0; i < nk; i++) { int x = gx[sira[i]], y = gy[sira[i]]; ry[x] = y; vkur(&M, x); if (y) vkur(&T, x); bir += y; }
        aralik_top += kumeler(ry, blok, &nkume); kume_top += nkume;
        if (SEC) {   /* SISTEM KENDI SECER: her aday kuralla kayitlari aciklamanin kac hucre tuttuguna bakar; en basiti kalir */
            int enk, secilen = -1;
            NLIB = 0; parcalari_kur(blok); enk = aciklama(M, T);
            for (int l = 0; l < NADAY; l++) { NLIB = 1; LIB[0] = ADAY[l]; parcalari_kur(blok);
                int c = aciklama(M, T); if (c < enk) { enk = c; secilen = l; } }   /* esitlikte tasima yok: daha az varsayim */
            secim[secilen + 1]++;
            if (secilen < 0) NLIB = 0; else { NLIB = 1; LIB[0] = ADAY[secilen]; }
        }
        parcalari_kur(blok); parca_top += np;
        int cy[256]; for (int i = 0; i < 256; i++) cy[i] = -1;
        for (int z = 0; z < 256; z++) if (ry[z] >= 0) cy[canon[z]] = ry[z];
        int cogunluk = 2 * bir >= nk;
        for (int i = nk; i < n; i++) {
            int x = gx[sira[i]], y = gy[sira[i]], cevap, kaynak = 0;
            if (cy[canon[x]] >= 0) cevap = cy[canon[x]];
            else cevap = sor(M, T, x, &kaynak, (int *)&esit);
            kay[kaynak]++; if (cevap == y) { dogru++; kayd[kaynak]++; }
            toplam++; taban += (cogunluk == y);
        }
    }
    printf("gorev=%s bit=%d tekil_girdi=%d kayit=%d soru=%d kosu=%d denge=%s\n", argv[1], NB, n, nk, nt, KOSU, DENGE ? "VAR" : "YOK");
    printf("  DOGRU %%%.1f   (hep cogunluk sinifini soyleyen: %%%.1f)\n", 100.0 * dogru / toplam, 100.0 * taban / toplam);
    const char *ad[5] = {"kayittan", "parcadan", "tek bolmeyle", "cift bolmeyle", "cevap cikmadi"};
    for (int k = 0; k < 5; k++) if (kay[k]) printf("  %-14s %5ld soru, dogru %%%.1f\n", ad[k], kay[k], 100.0 * kayd[k] / kay[k]);
    printf("  kosu basina: kume %.1f, deger araligi %.1f (2^%d=%d yerine), parca %ld; esit kalan %ld\n",
           (double)kume_top / KOSU, (double)aralik_top / KOSU, NB, 1 << NB, parca_top / KOSU, esit);
    if (SEC) { printf("  sistemin secimi (%d kosuda): tasima yok %ld", KOSU, secim[0]); for (int l = 0; l < NADAY; l++) printf(", %s %ld", ADAYAD[l], secim[l + 1]); printf("\n"); }
    return 0;
}
