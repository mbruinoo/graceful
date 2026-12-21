// word.cpp: prescribed final words. For every rooted (T, v) and leaves... : some chain whose last K dots placed are y_1, ..., y_K in this order.
// The y_i are taken off in the order y_K, ..., y_1, each a leaf (not v) of what is left (NEST = 1) or all leaves of T (NEST = 0, default).
// A two-leaf move may hold y_i, y_(i+1), or y_1 and any earlier dot. j = spares of v not in the word.   usage: ./word MAXN K [JMIN] [NEST]
#include "shard.h"
struct R { bool ok; int j; string t; };
static u64 hw(const VV& A, int c, int p, const int* mk) { u64 s = 0x1234567 + mk[c] * 0x9999991ULL; for (int y : A[c]) if (y != p) s += mix(hw(A, y, c, mk) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static string st(const VV& A, int c, int p, const int* mk) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(st(A, y, c, mk)); if (mk[c] && k.empty()) return string(1, '0' + mk[c]); sort(k.rbegin(), k.rend()); string s = mk[c] ? string(1, '0' + mk[c]) + "(" : "("; for (auto& x : k) s += x; return s + ")"; }
int main(int argc, char** argv) { int N = atoi(argv[1]), K = atoi(argv[2]), J0 = argc > 3 ? atoi(argv[3]) : 2; bool NEST = argc > 4 && atoi(argv[4]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT); static mutex mu;
    if (m >= K + 2) par([&](int s, int th) { VV A; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, A); int deg[MX], sp0 = 0; for (int i = 0; i < m; i++) deg[i] = A[i].size(); for (int y : A[0]) sp0 += deg[y] == 1; if (sp0 < J0) continue; int w[8], mk[MX] = {0}; map<int, bool> bld, gr; 
        auto G = [&](int mask) { auto i = gr.find(mask); if (i != gr.end()) return i->second; L z; int k = __builtin_popcount(mask); bool g = cut(x, m, mask, k, z); bld[mask] = g && S[m - k].find(z); return gr[mask] = g; }; auto B = [&](int mask) { G(mask); return bld[mask]; };
        function<bool(int, int)> can = [&](int mask, int k) -> bool { // word letters w[1..k] still to be taken off the line x minus mask
          if (k == 0) return !mask || B(mask); if (mask && !G(mask)) return false; int a = mask | 1 << w[k]; if (G(a) && can(a, k - 1)) return true;
          if (k >= 2) { bool hang = false; for (int q : A[w[k]]) hang |= q == w[k - 1]; if (hang) return false;   // a path is not a two-leaf move
            int b = a | 1 << w[k - 1]; if (G(b) && can(b, k - 2)) return true; } else for (int o = 1; o < m; o++) if (!(a >> o & 1)) { int d = 0; for (int q : A[o]) d += !(a >> q & 1); if (d == 1 && !G(a) && B(a | 1 << o)) return true; } return false; };
        function<void(int)> rec = [&](int k) { if (k == 0) { int j = 0; for (int y : A[0]) j += deg[y] == 1 && !mk[y]; if (j < J0) return; int M[MX]; for (int i = 0; i < m; i++) M[i] = mk[i]; auto& r = Q[th][hw(A, 0, -1, M)]; if (r.t.empty()) r = {false, j, st(A, 0, -1, M)}; if (!r.ok) r.ok = can(0, K); return; }
          for (int y = 1; y < m; y++) if (!mk[y]) { int d = deg[y]; if (NEST) for (int q : A[y]) d -= mk[q] > 0; if (d != 1) continue; w[k] = y; mk[y] = k; rec(k - 1); mk[y] = 0; } }; rec(K); } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else it->second.ok |= q.second.ok; }
    if (m >= K + 2) { array<long, 7> t{}, b{}; string ex[7]; for (auto& q : Q[0]) { int j = min(6, q.second.j); t[j]++; if (!q.second.ok) { b[j]++; if (b[j] <= 3) ex[j] += " " + q.second.t; } } printf("K=%d m=%d words by spares 0..6:", K, m); for (long x : t) printf(" %ld", x); printf("  missing:"); for (long x : b) printf(" %ld", x); for (int j = 1; j < 7; j++) if (b[j]) printf("  j%d%s", j, ex[j].c_str()); printf("\n"); fflush(stdout); }
    if (m < N) grow(S, m, N); if (m > K + 1) S[m - K - 1].clear(); } }
