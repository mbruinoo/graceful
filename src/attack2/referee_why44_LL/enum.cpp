// Referee LL: independent exhaustive enumerator of valid deals of the spider (L,2,1)
// (centre label 0; leaf a; 2-leg 0->b->c with e=|c-b|<b; long leg lengths =
// {1..m} \ {a,b,e} in decreasing order, signs searched; first step up).
// For every deal it tests the intermediate claims of why44/PROOF.md §1-§2 and
// (for alternating deals) Lemma 3.2.  Prints per-L counts and any violation.
//
// Usage: ./enum L0 L1 [dumpfile]   (dumpfile: every alternating deal "m a b c")
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <set>
using namespace std;

static int m, L, A, B, C, E;
static vector<int> d;       // d[1..L]
static vector<int> p;       // p[0..L]
static vector<char> used;   // label used
static long long ndeals, nonalt, viol, nodes;
static int maxDturn = 0;
static FILE* dump = nullptr;
static long long checkedPrefixes = 0;

static void V(const char* what, int k) {
    viol++;
    if (viol < 50) {
        fprintf(stderr, "VIOLATION %s: L=%d m=%d a=%d b=%d c=%d k=%d leg:", what, L, m, A, B, C, k);
        for (int i = 0; i <= L; i++) fprintf(stderr, " %d", p[i]);
        fprintf(stderr, "\n");
    }
}

static bool predFail(int L) {
    int r = L % 45;
    return (r == 5 || r == 14 || r == 35 || r == 44) && L % 7 != 1 && L % 11 != 3 && L % 11 != 5 &&
           L % 11 != 8 && L % 13 != 4 && L % 13 != 9;
}

// window-lemma checks at an alternating prefix k (first k steps alternate)
static void windowChecks(int k, bool firstTurn) {
    checkedPrefixes++;
    int lo = min(p[k - 1], p[k]), hi = max(p[k - 1], p[k]), D = d[k];
    if (hi - lo != D) V("D!=hi-lo", k);
    // (a)
    for (int i = 0; i <= k - 2; i++)
        if (p[i] >= lo && p[i] <= hi) V("(a)", k);
    vector<char> vis(m + 1, 0);
    for (int i = 0; i <= k; i++) vis[p[i]] = 1;
    vector<int> U;
    for (int u = 0; u <= m; u++)
        if ((u < lo || u > hi) && !vis[u]) U.push_back(u);
    int S[3] = {A, B, E};
    set<int> SD;
    for (int x : S)
        if (x > D) SD.insert(x);
    int s = SD.size();
    if (SD.count(D)) V("D in S", k);
    if ((int)U.size() != s) V("(b)|U|!=s", k);
    auto cntU = [&](int x0, int x1) {  // |U ∩ [x0,x1]|
        int c = 0;
        for (int u : U)
            if (u >= x0 && u <= x1) c++;
        return c;
    };
    set<int> img;
    int Ulo = 0, Uhi = 0;
    for (int u : U) {
        int sig = -1, delta = 0;
        if (u < lo) {
            Ulo++;
            int i = -1;
            for (int ii = 0; 2 * ii + 2 <= k; ii++)
                if (p[2 * ii] < u && u < p[2 * ii + 2]) i = ii;
            if (i < 0) { V("(b) low u not enclosed", k); continue; }
            sig = p[2 * i + 1] - u;
            delta = 1 + cntU(0, u - 1) - cntU(p[2 * i + 1] + 1, m);
            if (sig != m - 2 * u + delta) V("(d) formula", k);
            if (delta < -1 || delta > 3) V("(d) range", k);
        } else {
            Uhi++;
            int i = -1;
            if (u > p[1]) i = 0;
            for (int ii = 1; 2 * ii + 1 <= k; ii++)
                if (p[2 * ii + 1] < u && u < p[2 * ii - 1]) i = ii;
            if (i < 0) { V("(b) high u not enclosed", k); continue; }
            sig = u - p[2 * i];
            delta = cntU(u + 1, m) - cntU(0, p[2 * i] - 1);
            if (sig != 2 * u - m + delta) V("(d') formula", k);
            if (delta < -2 || delta > 2) V("(d') range", k);
        }
        img.insert(sig);
    }
    if (img != SD) V("(b) image != S∩(D,m]", k);
    if (lo + hi - m != Ulo - Uhi + (k % 2 == 0 ? 1 : 0)) V("(c)", k);
    if (lo + hi - m < -3 || lo + hi - m > 4) V("(c) range", k);
    // (1): L-k = D+s-4; also t+f=s
    set<int> later;
    for (int i = k + 1; i <= L; i++) later.insert(p[i]);
    int f = 0, t = 0;
    for (int u : U) {
        if (later.count(u)) f++;
        else if (u == A || u == B || u == C) t++;
        else V("U member neither visited nor hole", k);
    }
    if (t + f != s) V("t+f!=s", k);
    if (L - k != D + s - 4) V("(1)", k);
    for (int i = k + 1; i <= L; i++)
        if (!(p[i] > lo && p[i] < hi) && !(find(U.begin(), U.end(), p[i]) != U.end())) V("later pos not in W°∪U", k);
    if (!firstTurn) return;
    // ---- first-turn analysis (step k+1 same direction as step k) ----
    int sumu = 0;
    for (int x : S)
        if (x < D) sumu++;
    // (2) : sum of u_j = number of short lengths in (d_L, D) <= |S∩[1,D)|
    int su = 0;
    for (int x : S)
        if (x < D && x > d[L]) su++;
    if (su > sumu || sumu != 3 - s) V("(2)", k);
    maxDturn = max(maxDturn, D);
    if (D >= 12) V("turn with D>=12", k);
    if (D > 7) V("turn with D>7", k);
    bool atLo = (k % 2 == 0);
    int q = p[k + 1];
    if (atLo ? !(q < lo) : !(q > hi)) V("q side", k);
    if (f < 1 || f > 2) V("(F2) f not in 1..2", k);
    // (F1)
    if (k + 2 <= L) {
        int y = p[k + 2];
        if (atLo ? !(y < lo) : !(y > hi)) V("(F1)", k);
    }
    // (ii) free labels within 2D-2 of W and shadow <= 5D+2
    for (int u : U)
        if (later.count(u)) {
            int dist = u < lo ? lo - u : u - hi;
            if (dist > 2 * D - 2) V("(ii) distance", k);
        }
    // shadows of free labels: recompute
    for (int u : U)
        if (later.count(u)) {
            int sig;
            if (u < lo) {
                int i = -1;
                for (int ii = 0; 2 * ii + 2 <= k; ii++)
                    if (p[2 * ii] < u && u < p[2 * ii + 2]) i = ii;
                sig = p[2 * i + 1] - u;
            } else {
                int i = -1;
                if (u > p[1]) i = 0;
                for (int ii = 1; 2 * ii + 1 <= k; ii++)
                    if (p[2 * ii + 1] < u && u < p[2 * ii - 1]) i = ii;
                sig = u - p[2 * i];
            }
            if (sig > 5 * D + 2) V("(ii) shadow bound", k);
        }
    // (i)
    if (D <= 11 && (2 * lo < m - 14 || 2 * hi > m + 15)) V("2.4(i)", k);
    // sigma(q) when q encloses next to p_k: q faces the other end -> D + d_{k+1}
    // (used in 2.2 step 5 and 2.4(vii)); test whenever q is adjacent interval
    {
        int sigq;
        if (atLo) {
            if (k >= 2 && p[k - 2] < q) { sigq = hi - q; if (sigq != D + d[k + 1]) V("sigma(q)", k); }
        } else {
            if (k == 1 || p[k - 2] > q) { sigq = q - lo; if (sigq != D + d[k + 1]) V("sigma(q) hi", k); }
        }
    }
}

// Lemma 3.2 on an alternating deal: sides, facing, shadow, delta
static void lemma32() {
    int H[3] = {A, B, C};
    vector<int> X;
    for (int x = 0; x <= m; x++)
        if (x != A && x != B && x != C) X.push_back(x);
    int nlo = (m - 2 + 1) / 2;  // ceil((m-2)/2)
    if ((int)X.size() != m - 2) V("|X|", -1);
    int maxLo = X[nlo - 1], minHi = X[nlo];
    // spiral check against actual leg
    {
        vector<int> sp;
        int i = 0, j = X.size() - 1;
        sp.push_back(X[i++]);
        bool up = true;
        while (i <= j) { sp.push_back(up ? X[j--] : X[i++]); up = !up; }
        for (int t = 0; t <= L; t++)
            if (sp[t] != p[t]) { V("Lemma 3.1 spiral", -1); break; }
    }
    vector<int> sh;
    for (int h : H) {
        int below = 0, above = 0;
        for (int g : H) { if (g < h) below++; if (g > h) above++; }
        int r = h - below;  // #X < h
        int side = (r < nlo) ? -1 : (r > nlo ? 1 : 0);
        int realside = (h < maxLo) ? -1 : (h > minHi ? 1 : 0);
        if (side != realside) V("Lemma3.2 side criterion", -1);
        int f, shadow, delta;
        if (side < 0) {
            int jj = r;  // #Lo below h
            f = X[X.size() - jj];
            shadow = f - h;
            int ab = 0;
            for (int g : H) if (g > f) ab++;
            delta = 1 + below - ab;
            if (shadow != m - 2 * h + delta) V("3.2 low formula", -1);
            if (delta < -1 || delta > 3) V("3.2 low range", -1);
        } else if (side > 0) {
            int jj = (int)X.size() - r;
            f = X[jj];
            shadow = h - f;
            int bl = 0;
            for (int g : H) if (g < f) bl++;
            delta = above - bl;
            if (shadow != 2 * h - m + delta) V("3.2 high formula", -1);
            if (delta < -2 || delta > 2) V("3.2 high range", -1);
        } else {
            f = maxLo;
            shadow = h - f;
            if (2 * h - m < -2 || 2 * h - m > 3) V("3.2 core position", -1);
            if (shadow > 3) V("3.2 core shadow", -1);
        }
        sh.push_back(shadow);
    }
    vector<int> w = {A, B, E};
    sort(sh.begin(), sh.end());
    sort(w.begin(), w.end());
    if (sh != w) V("shadows != {a,b,e}", -1);
}

static void onDeal() {
    ndeals++;
    // first turn
    int k = -1;
    for (int i = 1; i < L; i++) {
        bool u1 = p[i] > p[i - 1], u2 = p[i + 1] > p[i];
        if (u1 == u2) { k = i; break; }
    }
    int K = (k < 0) ? L : k;
    for (int kk = 1; kk <= K; kk++) windowChecks(kk, kk == k);
    if (k >= 0) nonalt++;
    else {
        lemma32();
        if (dump) fprintf(dump, "%d %d %d %d\n", m, A, B, C);
    }
}

static void dfs(int i) {  // place p[i]
    nodes++;
    if (i > L) { onDeal(); return; }
    int x = p[i - 1] + d[i];
    if (x <= m && !used[x]) { used[x] = 1; p[i] = x; dfs(i + 1); used[x] = 0; }
    if (i == 1) return;  // first step up
    x = p[i - 1] - d[i];
    if (x >= 0 && !used[x]) { used[x] = 1; p[i] = x; dfs(i + 1); used[x] = 0; }
}

int main(int argc, char** argv) {
    int L0 = atoi(argv[1]), L1 = atoi(argv[2]);
    if (argc > 3) dump = fopen(argv[3], "w");
    long long totdeals = 0, totnonalt = 0;
    int mism = 0, nfail = 0, lastNonalt = -1;
    for (L = L0; L <= L1; L++) {
        m = L + 3;
        ndeals = nonalt = nodes = 0;
        d.assign(L + 1, 0);
        p.assign(L + 1, 0);
        used.assign(m + 1, 0);
        for (A = 1; A <= m; A++)
            for (B = 1; B <= m; B++) {
                if (B == A) continue;
                for (E = 1; E < B; E++) {
                    if (E == A) continue;
                    // long-leg lengths
                    int t = 1;
                    for (int x = m; x >= 1; x--)
                        if (x != A && x != B && x != E) d[t++] = x;
                    for (int sgn = -1; sgn <= 1; sgn += 2) {
                        C = B + sgn * E;
                        if (C < 1 || C > m || C == A) continue;
                        used[0] = used[A] = used[B] = used[C] = 1;
                        p[0] = 0;
                        dfs(1);
                        used[0] = used[A] = used[B] = used[C] = 0;
                    }
                }
            }
        bool fail = ndeals == 0;
        if (fail) nfail++;
        if (fail != predFail(L)) mism++;
        if (nonalt) lastNonalt = L;
        totdeals += ndeals;
        totnonalt += nonalt;
        printf("%d %d %lld %lld\n", L, m, ndeals, nonalt);
        fflush(stdout);
    }
    printf("# L %d..%d: deals %lld, non-alternating %lld (last L=%d), max D at first turn %d, "
           "no-deal L count %d, mismatches with formula %d, prefixes checked %lld, violations %lld\n",
           L0, L1, totdeals, totnonalt, lastNonalt, maxDturn, nfail, mism, checkedPrefixes, viol);
    if (dump) fclose(dump);
}
