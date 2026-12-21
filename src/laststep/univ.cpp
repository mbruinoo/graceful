// univ.cpp: universal lines. For every rooted tree (T, v), v on slot 0: is there ONE class-A line whose last move can be made to add any leaf?
// usage: ./univ MAXN
#include "shard.h"
static const char* FN[] = {"orb: every leaf orbit", "par: every leaf-carrying dot", "all: every leaf", "H: par, hereditary", "C: chain of par lines", "H1: H with single inserts only", "parS: par, single or with a spare", "HS: H, single or with a spare", "Hall: every leaf, hereditary"}; static const int NF = 9;
struct R { int f; int j; string t; L l[NF]; array<long, NF> c; long n; };
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8; vector<unordered_map<L, unsigned short, H>> dummy;
  // flag byte: bit3 buildable, bit0 H, bit1 C, bit2 H1, bit4 HS, bit5 Hall
  S[2].h[SSet::sh(e)][e] = 8 | 1 | 2 | 4 | 16 | 32;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); u64 rt = T.dfsh(0, -1); vector<int> lf; int sp = 0, spm = 0; for (int y = 1; y < m; y++) if (T.AD[y].size() == 1) { lf.push_back(y); if (T.AD[y][0] == 0) { sp++; spm |= 1 << y; } }
        u32 g[MX] = {0}; bool Cpre = false;   // g[y]: bits of reachable predecessors
        for (int y : lf) { L z; if (cut(x, m, 1 << y, 1, z)) if (auto p = S[m - 1].find(z)) { u32 b = 1 | 1 << 9; if (*p & 1) b |= 2; if (*p & 4) b |= 4; if (*p & 16) b |= 16; if (*p & 32) b |= 32; g[y] |= b; if (*p & 2) Cpre = true; } }
        for (size_t a = 0; a < lf.size(); a++) for (size_t b = a + 1; b < lf.size(); b++) { L z; int y = lf[a], q = lf[b]; if (!cut(x, m, 1 << y | 1 << q, 2, z)) continue; auto p = S[m - 2].find(z); if (!p) continue; L t; if (cut(x, m, 1 << y, 1, t) || cut(x, m, 1 << q, 1, t)) continue;
            if (*p & 2) Cpre = true; for (int o = 0; o < 2; o++) { int u = o ? q : y, w = o ? y : q; bool sw = spm >> w & 1; g[u] |= 1; if (*p & 1) g[u] |= 2; if (*p & 32) g[u] |= 32; if (sw) { g[u] |= 1 << 9; if (*p & 16) g[u] |= 16; } } }
        set<u64> orbA, orbO; map<int, u32> pa; u32 every = ~0u; for (int y : lf) if (!(spm >> y & 1)) { u64 h = T.marked(y); orbA.insert(h); if (g[y] & 1) orbO.insert(h); pa[T.AD[y][0]] |= g[y]; every &= g[y]; }
        u32 al = ~0u; for (auto& p : pa) al &= p.second; int f = 0; if (orbA.size() == orbO.size()) f |= 1; if (al & 1) f |= 2; if (every & 1) f |= 4; if (al & 2) f |= 8; if ((al & 1) && (Cpre || m == 3)) f |= 16; if (al & 4) f |= 32; if (al >> 9 & 1) f |= 64; if (al & 16) f |= 128; if (every & 32) f |= 256;
        if (pa.empty()) f = (1 << NF) - 1;   // a star
        it.second = 8 | (f >> 3 & 1) | (f >> 4 & 1) << 1 | (f >> 5 & 1) << 2 | (f >> 7 & 1) << 4 | (f >> 8 & 1) << 5;
        auto& r = Q[th][rt]; if (r.t.empty()) { r.t = T.mstr(0, -1, -1); r.j = sp; r.f = 0; r.n = 0; r.c.fill(0); } r.n++; for (int i = 0; i < NF; i++) if (f >> i & 1) { r.f |= 1 << i; r.c[i]++; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { it->second.f |= q.second.f; it->second.n += q.second.n; for (int k = 0; k < NF; k++) it->second.c[k] += q.second.c[k]; } }
    if (m >= 5) { array<long, 7> tj{}; for (auto& q : Q[0]) tj[min(6, q.second.j)]++; printf("m=%d lines %zu rooted trees with a line, by spares 0..6: ", m, S[m].size()); for (long t : tj) printf(" %ld", t); printf("\n");
      for (int i = 0; i < NF; i++) { array<long, 7> bj{}; string ex[7]; double fr = 0; long nf = 0; for (auto& q : Q[0]) { int j = min(6, q.second.j); if (!(q.second.f >> i & 1)) { bj[j]++; if (ex[j].empty() || q.second.t < ex[j]) ex[j] = q.second.t; } if (j >= 2) { fr += double(q.second.c[i]) / q.second.n; nf++; } }
        printf("   %-36s missing by spares 0..6:", FN[i]); for (long t : bj) printf(" %ld", t); printf("  mean share of lines (j>=2) %.3f", nf ? fr / nf : 0.); for (int j = 1; j < 7; j++) if (bj[j]) printf("  j%d %s", j, ex[j].c_str()); printf("\n"); } fflush(stdout); }
    if (m < N) grow(S, m, N); if (m >= 4) S[m - 2].clear(); } }
