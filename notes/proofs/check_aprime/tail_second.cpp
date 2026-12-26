// tail_second.cpp - independent second check of the finite "tail" statement.
// Written from the definitions only, without reading any other program here.
//
// Word y in {0,1}^L without 000: steps 0..L-1 form a path, letter 1 = one extra
// leaf on that step.  Labelling: a bijection to 0..S-1 on each colour class such that
// the n-1 edge sums are 0..n-2, once each.  Request (y, t, pi): last step on t,
// first step on some d = pi mod 2 with 1 <= d <= 6, d not extreme.
//
// Search: assign the first and last step, then repeatedly take the smallest or the
// largest missing sum (whichever has fewer ways to be made) and try each way, i.e.
// each unmade edge and each pair of free places with that sum, in random order.
// Randomised restarts with growing node limits.  Every labelling is re-tested by
// verify(), which uses only the word and the definition.
//
//   g++ -O3 -march=native -std=c++17 -fopenmp -o /tmp/tail_second tail_second.cpp
//   /tmp/tail_second N [seconds=95] [part=0] [parts=1]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
typedef uint64_t u64;

struct Rng { u64 s; u64 operator()() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; } };

// ---- the independent test, straight from the definition ----
// step[i] = place of step i, leaf[i] = place of the leaf of step i (if letter 1)
static bool verify(const string& y, const vector<int>& step, const vector<int>& leaf, int d, int t) {
    int L = y.size(), S[2] = {0, 0}, n = 0;
    for (int i = 0; i < L; i++) { S[i % 2]++; n++; if (y[i] == '1') { S[1 - i % 2]++; n++; } }
    vector<int> cnt[2] = {vector<int>(S[0], 0), vector<int>(S[1], 0)}, sums(n - 1, 0);
    auto node = [&](int side, int p) { if (p < 0 || p >= S[side]) return false; return ++cnt[side][p] == 1; };
    auto edge = [&](int a, int b) { int s = a + b; if (s < 0 || s > n - 2) return false; return ++sums[s] == 1; };
    for (int i = 0; i < L; i++) {
        if (!node(i % 2, step[i])) return false;
        if (y[i] == '1' && (!node(1 - i % 2, leaf[i]) || !edge(step[i], leaf[i]))) return false;
        if (i && !edge(step[i - 1], step[i])) return false;
    }
    for (int k = 0; k < 2; k++) for (int c : cnt[k]) if (c != 1) return false;
    for (int c : sums) if (c != 1) return false;
    return step[0] == d && step[L - 1] == t && d >= 1 && d <= 6 && d < S[0] - 1;
}

static bool excluded(const string& y, const int S[2], int t, int pi) {
    int L = y.size(), last = (L - 1) % 2, odd = 0;
    bool ext = (t == 0 || t == S[last] - 1);
    for (int i = 0; i < L; i++) {
        bool end = (i == 0 || i == L - 1);
        if (end != (y[i] == '1')) continue;               // not a two-node
        if (i == 0) odd += pi;
        else if (i == L - 1) odd += t % 2;
        else if (i == L - 2 && y[L - 1] == '0' && ext) odd += (t == 0 ? 0 : S[i % 2] - 1) % 2;
        else return false;                                // an unknown two-node
    }
    return (odd + (S[0] - 1) * (S[1] - 1)) % 2 == 1;
}

struct Solver {
    int L, n, S[2], ne;
    int side[40], nb[40][3], deg[40], leafOf[40], ea[40], eb[40]; // edge: ea on side 0
    int pos[40]; u64 used, all, freeP[2]; bool two[40]; int par;  // par = parity still owed by two-nodes
    long nodes, limit; bool hit; Rng rng;
    void init(const string& y) {
        L = y.size(); n = L; ne = 0; S[0] = S[1] = 0;
        for (int i = 0; i < 40; i++) deg[i] = 0, leafOf[i] = -1;
        auto add = [&](int a, int b) {
            nb[a][deg[a]++] = b; nb[b][deg[b]++] = a;
            if (side[a]) swap(a, b);
            ea[ne] = a; eb[ne++] = b;
        };
        for (int i = 0; i < L; i++) side[i] = i % 2;
        for (int i = 0; i < L; i++) {
            if (i) add(i - 1, i);
            if (y[i] == '1') { side[n] = 1 - i % 2; leafOf[i] = n; add(i, n); n++; }
        }
        for (int v = 0; v < n; v++) S[side[v]]++, two[v] = deg[v] == 2;
        all = (1ull << (n - 1)) - 1;
    }
    bool put(int v, int p) {                              // on failure nothing is changed
        if (!(freeP[side[v]] >> p & 1)) return false;
        u64 add = 0;
        for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) add |= 1ull << (p + pos[nb[v][k]]);
        if (add & used) return false;
        used |= add; pos[v] = p; freeP[side[v]] ^= 1ull << p; if (two[v]) par ^= p & 1;
        return true;
    }
    void take(int v) {
        int p = pos[v]; pos[v] = -1; freeP[side[v]] ^= 1ull << p; if (two[v]) par ^= p & 1;
        for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) used ^= 1ull << (p + pos[nb[v][k]]);
    }
    static u64 rev(u64 x) {
        x = (x >> 1 & 0x5555555555555555ull) | (x & 0x5555555555555555ull) << 1;
        x = (x >> 2 & 0x3333333333333333ull) | (x & 0x3333333333333333ull) << 2;
        x = (x >> 4 & 0x0f0f0f0f0f0f0f0full) | (x & 0x0f0f0f0f0f0f0f0full) << 4;
        return __builtin_bswap64(x);
    }
    bool rec() {
        if (used == all) return true;                     // every edge made, so every node placed
        if (++nodes > limit) { hit = true; return false; }
        u64 al[40], uni[2] = {0, 0}; int t2 = 0, w = -1;
        for (int v = 0; v < n; v++) {
            if (pos[v] >= 0) { al[v] = 1ull << pos[v]; continue; }
            u64 bad = 0;
            for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) bad |= used >> pos[nb[v][k]];
            al[v] = freeP[side[v]] & ~bad;
            if (two[v]) t2++, w = v;
        }
        // sum over v of (deg-1)*place is fixed, so the two-nodes' odd places have fixed parity
        if (t2 == 0 && par) return false;
        if (t2 == 1) al[w] &= par ? 0xaaaaaaaaaaaaaaaaull : 0x5555555555555555ull;
        for (int v = 0; v < n; v++) if (pos[v] < 0) { if (!al[v]) return false; uni[side[v]] |= al[v]; }
        if ((freeP[0] & ~uni[0]) | (freeP[1] & ~uni[1])) return false;
        u64 miss = all & ~used;
        int lo = __builtin_ctzll(miss), hi = 63 - __builtin_clzll(miss), cl = 0, ch = 0;
        u64 ml[40], mh[40];
        for (int e = 0; e < ne; e++) {
            int a = ea[e], b = eb[e];
            if (pos[a] >= 0 && pos[b] >= 0) { ml[e] = mh[e] = 0; continue; }
            u64 r = rev(al[b]);                           // bit 63-q for place q; want bit s-q
            ml[e] = al[a] & (r >> (63 - lo)); mh[e] = al[a] & (r >> (63 - hi));
            cl += __builtin_popcountll(ml[e]); ch += __builtin_popcountll(mh[e]);
        }
        if (!cl || !ch) return false;
        int s = lo, c = cl; u64* m = ml;
        if (ch < cl || (ch == cl && (rng() >> 20 & 1))) s = hi, c = ch, m = mh;
        vector<uint16_t>& op = buf[++depth]; op.clear();
        for (int e = 0; e < ne; e++) for (u64 x = m[e]; x; x &= x - 1) op.push_back(e << 6 | __builtin_ctzll(x));
        for (int i = 0; i < c; i++) {
            swap(op[i], op[i + (rng() >> 16) % (c - i)]);
            int e = op[i] >> 6, p = op[i] & 63, a = ea[e], b = eb[e];
            bool na = pos[a] < 0, nbb = pos[b] < 0;
            if (na && !put(a, p)) continue;
            if (nbb && !put(b, s - p)) { if (na) take(a); continue; }
            if (rec()) return true;
            if (nbb) take(b);
            if (na) take(a);
            if (hit) { depth--; return false; }
        }
        depth--;
        return false;
    }
    vector<uint16_t> buf[48]; int depth;
    int solve(int d, int t, long lim) {                   // 1 found, 0 none exists, -1 limit reached
        for (int v = 0; v < n; v++) pos[v] = -1;
        used = 0; freeP[0] = (1ull << S[0]) - 1; freeP[1] = (1ull << S[1]) - 1;
        par = (S[0] - 1) * (S[1] - 1) & 1; nodes = 0; limit = lim; hit = false; depth = 0;
        if (!put(0, d) || !put(L - 1, t)) return 0;
        if (rec()) return 1;
        return hit ? -1 : 0;
    }
};

static void gen(string& y, int n, vector<string>& out) {   // n = nodes still to place
    if (n == 0) { out.push_back(y); return; }
    int l = y.size();
    if (!(l >= 2 && y[l - 1] == '0' && y[l - 2] == '0')) { y.push_back('0'); gen(y, n - 1, out); y.pop_back(); }
    if (n >= 2) { y.push_back('1'); gen(y, n - 2, out); y.pop_back(); }
}

int main(int argc, char** argv) {
    int N = argc > 1 ? atoi(argv[1]) : 25; double T = argc > 2 ? atof(argv[2]) : 95;
    int part = argc > 3 ? atoi(argv[3]) : 0, parts = argc > 4 ? atoi(argv[4]) : 1;
    vector<string> W, X; string y; gen(y, N, W);
    if (N >= 30) {
        for (auto& w : W) { bool ok = true; for (int i = 4; i <= (int)w.size() - 3; i++) ok &= w[i] == '1'; if (ok) X.push_back(w); }
        W.swap(X);
    }
    size_t total = W.size(); X.clear();
    for (size_t i = part; i < W.size(); i += parts) X.push_back(W[i]);
    W.swap(X);
    long req = 0, exc = 0, found = 0, wrong = 0, open = 0, none = 0, skipped = 0, tn = 0, hard = 0;
    vector<string> lines; double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 4) reduction(+:req,exc,found,wrong,open,none,skipped,tn,hard)
    for (size_t i = 0; i < W.size(); i++) {
        static thread_local Solver s;
        s.init(W[i]); s.rng.s = 0x9e3779b97f4a7c15ull * (i * 64 + part + 1) | 1;
        int SL = s.S[(s.L - 1) % 2];
        for (int t = 0; t < SL; t++) for (int pi = 0; pi < 2; pi++) {
            if (excluded(W[i], s.S, t, pi)) { exc++; continue; }
            req++;
            vector<int> ds;
            for (int d = 1; d <= 6; d++) if (d % 2 == pi && d < s.S[0] - 1 && !(s.L % 2 == 1 && d == t)) ds.push_back(d);
            bool ok = false, tried = false; long lim = 200, spent = 0;
            for (int round = 0; !ok && !ds.empty(); round++) {
                if (omp_get_wtime() - t0 > T) break;
                tried = true;
                for (size_t k = ds.size(); k > 1; k--) swap(ds[k - 1], ds[(s.rng() >> 16) % k]);
                for (size_t k = 0; k < ds.size() && !ok;) {
                    int r = s.solve(ds[k], t, lim); spent += s.nodes;
                    if (r == 0) { ds.erase(ds.begin() + k); continue; }
                    if (r == 1) {
                        vector<int> st(s.L), lf(s.L, -1);
                        for (int j = 0; j < s.L; j++) { st[j] = s.pos[j]; if (s.leafOf[j] >= 0) lf[j] = s.pos[s.leafOf[j]]; }
                        if (verify(W[i], st, lf, ds[k], t)) ok = true; else { wrong++; }
                    }
                    k++;
                }
                if (round % 4 == 3) lim *= 2;
                if (lim > 2000000) break;
            }
            tn += spent; if (spent > 100000) hard++;
            if (ok) { found++; continue; }
            char b[160];
            const char* st = ds.empty() ? "NONE-EXISTS" : tried ? "open" : "not-tried";
            if (ds.empty()) none++; else { open++; if (!tried) skipped++; }
            snprintf(b, 160, "%s %s t=%d pi=%d spent=%ld", st, W[i].c_str(), t, pi, spent);
            #pragma omp critical
            if (tried || ds.empty() || lines.size() < 5) lines.push_back(b);
        }
    }
    printf("n=%d part %d/%d words=%zu (of %zu) requests=%ld excluded=%ld found=%ld open=%ld (never tried %ld) none-exists=%ld wrong=%ld searchnodes=%ld hard=%ld time=%.1f\n",
           N, part, parts, W.size(), total, req, exc, found, open, skipped, none, wrong, tn, hard, omp_get_wtime() - t0);
    for (size_t i = 0; i < lines.size() && i < 30; i++) puts(lines[i].c_str());
}
