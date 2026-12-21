// pairlast.cpp: two prescribed last leaves. For every (T, v, y1, y2), y1, y2 leaves other than v: some chain adds y1 last but one and y2 last (or both
// in one two-leaf move). j = spares of v other than y1, y2.   usage: ./pairlast MAXN
#include "shard.h"
struct R { bool ok; int j; string t; };
static u64 h2(const VV& A, int c, int p, int y1, int y2) { u64 s = 0x1234567 + (c == y1) * 0x9999991ULL + (c == y2) * 0x7777773331ULL; for (int y : A[c]) if (y != p) s += mix(h2(A, y, c, y1, y2) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static string st(const VV& A, int c, int p, int y1, int y2) { if (c == y1) return "1"; if (c == y2) return "2"; vector<string> k; for (int y : A[c]) if (y != p) k.push_back(st(A, y, c, y1, y2)); sort(k.rbegin(), k.rend()); string s = "("; for (auto& x : k) s += x; return s + ")"; }
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 4) par([&](int s, int th) { VV A; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, A); vector<int> lf; int sp = 0; for (int y = 1; y < m; y++) if (A[y].size() == 1) { lf.push_back(y); sp += A[y][0] == 0; }
        auto alone = [&](const L& x, int m, int y) { L z; return cut(x, m, 1 << y, 1, z) && S[m - 1].find(z); };
        for (int y2 : lf) { L z; bool a = cut(x, m, 1 << y2, 1, z) && S[m - 1].find(z); for (int y1 : lf) if (y1 != y2) { int j = sp - (A[y1][0] == 0) - (A[y2][0] == 0); if (j < 2) continue; auto& r = Q[th][h2(A, 0, -1, y1, y2)]; if (r.t.empty()) r = {false, j, st(A, 0, -1, y1, y2)}; if (r.ok) continue; L q, t; bool g = false;
            if (cut(x, m, 1 << y1 | 1 << y2, 2, q) && S[m - 2].find(q)) g = a || !cut(x, m, 1 << y1, 1, t);   // y1 then y2, or both at once
            if (!g && a) { int u1 = y1 - (y1 > y2); for (int o : lf) if (!g && o != y1 && o != y2) { int uo = o - (o > y2); if (cut(z, m - 1, 1 << u1 | 1 << uo, 2, q) && S[m - 3].find(q) && !cut(z, m - 1, 1 << u1, 1, t) && !cut(z, m - 1, 1 << uo, 1, t)) g = true; } }   // y1 inside a pair, then y2
            if (!g) for (int o : lf) if (!g && o != y1 && o != y2 && cut(x, m, 1 << o | 1 << y2, 2, z) && S[m - 2].find(z) && !cut(x, m, 1 << o, 1, t) && !a) { int u1 = y1 - (y1 > y2) - (y1 > o); if (alone(z, m - 2, u1)) g = true; }   // y1 alone, then the pair (y2, o)
            r.ok |= g; } } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else it->second.ok |= q.second.ok; }
    if (m >= 5) { array<long, 7> t{}, b{}; string ex[7]; for (auto& q : Q[0]) { int j = min(6, q.second.j); t[j]++; if (!q.second.ok) { b[j]++; if (ex[j].empty() || q.second.t < ex[j]) ex[j] = q.second.t; } } printf("m=%d (T, v, y1, y2) by spares 2..6:", m); for (int j = 2; j < 7; j++) printf(" %ld", t[j]); printf("  missing:"); for (int j = 2; j < 7; j++) printf(" %ld", b[j]); for (int j = 2; j < 7; j++) if (b[j]) printf("  j%d %s", j, ex[j].c_str()); printf("\n"); fflush(stdout); }
    if (m < N) grow(S, m, N); if (m >= 4) S[m - 3].clear(); } }
