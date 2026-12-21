// fwd.cpp: one line that takes every next leaf. For (S, v) with j spares: is there ONE class-A line on which every dot w other than v, up to symmetry,
// can take a new leaf  FP: at a port;  FS: at a port, or in a two-leaf move whose other leaf goes on v.   Also P1: the same with one line per w.
// usage: ./fwd MAXN
#include "shard.h"
struct R { int f = 0, j = 0; string t; set<u64> need, p, s; long n = 0, c[2] = {0, 0}; };
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); u64 rt = T.dfsh(0, -1); u64 mk[MX]; set<u64> need, P, Q2; int sp = 0; for (int w = 1; w < m; w++) { mk[w] = T.marked(w); need.insert(mk[w]); sp += T.AD[w].size() == 1 && T.AD[w][0] == 0; }
        moves(x, m, [&](const L& y, int, int sz, int s0, int s1) { if (s0 == 0) return; auto un = [&](int q) { if (sz == 1) return q - (q > s0); return q - (q > s0) - (q > s1); }; auto pa = [&](int q) { for (int d = 1; d < m + sz; d++) { if (y.a[d] == q) return y.a[d] + d; if (y.a[d] + d == q) return int(y.a[d]); } return -1; };
          if (sz == 1) { int p = pa(s0); if (p) { P.insert(mk[un(p)]); Q2.insert(mk[un(p)]); } } else { int p = pa(s0), q = pa(s1); if (p == 0 && q) Q2.insert(mk[un(q)]); if (q == 0 && p) Q2.insert(mk[un(p)]); } });
        auto& r = Q[th][rt]; if (r.t.empty()) { r.t = T.mstr(0, -1, -1); r.j = sp; r.need = need; } r.n++; if (P.size() == need.size()) { r.f |= 1; r.c[0]++; } if (Q2.size() == need.size()) { r.f |= 2; r.c[1]++; } r.p.insert(P.begin(), P.end()); r.s.insert(Q2.begin(), Q2.end()); } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { auto& a = it->second; a.f |= q.second.f; a.n += q.second.n; a.c[0] += q.second.c[0]; a.c[1] += q.second.c[1]; a.p.insert(q.second.p.begin(), q.second.p.end()); a.s.insert(q.second.s.begin(), q.second.s.end()); } }
    const char* FN[] = {"FP one line, ports", "FS one line, port or with a spare", "ports, a line per w", "port or with a spare, a line per w"}; if (m >= 4) { array<long, 7> tj{}; for (auto& q : Q[0]) { auto& r = q.second; tj[min(6, r.j)]++; if (r.p == r.need) r.f |= 4; if (r.s == r.need) r.f |= 8; } printf("m=%d (S, v) by spares 0..6:", m); for (long t : tj) printf(" %ld", t); printf("\n");
      for (int i = 0; i < 4; i++) { array<long, 7> b{}; string ex[7]; for (auto& q : Q[0]) if (!(q.second.f >> i & 1)) { int j = min(6, q.second.j); b[j]++; if (ex[j].empty() || q.second.t < ex[j]) ex[j] = q.second.t; } printf("   %-36s missing:", FN[i]); for (long t : b) printf(" %ld", t); for (int j = 1; j < 5; j++) if (b[j]) printf("  j%d %s", j, ex[j].c_str()); printf("\n"); } fflush(stdout); }
    if (m < N) grow(S, m, N); if (m >= 2) S[m].clear(); } }
