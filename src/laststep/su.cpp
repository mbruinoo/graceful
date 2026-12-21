// su.cpp: SU lines. v on slot 0; every leaf other than the spares of v peels ALONE (rule T1). Per rooted tree, over all class-A lines (field "built")
// Rows by number of spares. `simple`: trees where every dot but v carries at most one leaf.   usage: ./su MAXN
#include "shard.h"
static const char* FN[] = {"SU: every non-spare leaf alone", "SU and every spare alone", "all but one leaf-carrying dot", "SU, far end a spare"}; static const int NF = 4;
struct R { int f, j; bool simple; string t; array<long, NF> c; };
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 4) par([&](int s, int th) { Tr T; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); u64 rt = T.dfsh(0, -1); int sp = 0, bad = 0, bads = 0; bool simple = true; set<int> bw; set<int> sw;
        for (int y = 1; y < m; y++) if (T.AD[y].size() == 1) { L z; int w = T.AD[y][0]; bool g = cut(x, m, 1 << y, 1, z); if (w == 0) { sp++; bads += !g; } else { bad += !g; if (!g) bw.insert(w); if (!sw.insert(w).second) simple = false; } }
        int f = (bad == 0) | (bad + bads == 0) << 1 | (bw.size() <= 1) << 2 | (bad == 0 && T.AD[m - 1].size() == 1 && T.AD[m - 1][0] == 0) << 3;
        auto& r = Q[th][rt]; if (r.t.empty()) { r.t = T.mstr(0, -1, -1); r.j = sp; r.f = 0; r.c.fill(0); r.simple = simple; } for (int i = 0; i < NF; i++) if (f >> i & 1) { r.f |= 1 << i; r.c[i]++; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { it->second.f |= q.second.f; for (int k = 0; k < NF; k++) it->second.c[k] += q.second.c[k]; } }
    if (m >= 4) { array<long, 8> tj{}, ts{}; for (auto& q : Q[0]) { tj[min(7, q.second.j)]++; if (q.second.simple) ts[min(7, q.second.j)]++; } printf("m=%d lines %zu rooted trees by spares 0..7: ", m, S[m].size()); for (long t : tj) printf(" %ld", t); printf("  simple:"); for (long t : ts) printf(" %ld", t); printf("\n");
      for (int i = 0; i < NF; i++) for (int sm = 0; sm < 2; sm++) { array<long, 8> bj{}, mn; mn.fill(1L << 40); string ex[8]; for (auto& q : Q[0]) { if (sm && !q.second.simple) continue; int j = min(7, q.second.j); mn[j] = min(mn[j], q.second.c[i]); if (!(q.second.f >> i & 1)) { bj[j]++; if (ex[j].empty() || q.second.t < ex[j]) ex[j] = q.second.t; } }
        printf("   %-32s%s missing by spares 0..7:", FN[i], sm ? " simple" : "       "); for (long t : bj) printf(" %ld", t); printf("  fewest lines:"); for (long t : mn) if (t < 1L << 40) printf(" %ld", t); else printf(" -"); for (int j = 2; j < 8; j++) if (bj[j]) printf("  j%d %s", j, ex[j].c_str()); printf("\n"); } fflush(stdout); }
    S[m - 1].clear(); if (m < N) grow(S, m, N); } }
