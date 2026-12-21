// edge.cpp: universal lines with both ends fixed. v on slot 0, its neighbour u on the last slot, last moves strictly inside (u stays).
// For every (T, v, u): is there a line from which every leaf orbit (of (T, v, u); spares of v and u left out) peels last?   usage: ./edge MAXN
#include "shard.h"
struct R { bool U = false; int j = 0, br = 0, mx = 0; string t; u64 rt = 0; long n = 0, nU = 0; double best = 0; bool A1 = false, any = false; }; struct P { u64 T; long tot = 0, ok = 0; };
static u64 hw(const VV& A, int c, int p, const int* mk) { u64 s = 0x1234567 + mk[c] * 0x9999991ULL; for (int y : A[c]) if (y != p) s += mix(hw(A, y, c, mk) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static string st(const VV& A, int c, int p, int u) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(st(A, y, c, u)); sort(k.rbegin(), k.rend()); string s = c == u ? "{" : "("; for (auto& x : k) s += x; return s + (c == u ? "}" : ")"); }
static int sz(const VV& A, int c, int p) { int s = 1; for (int y : A[c]) if (y != p) s += sz(A, y, c); return s; }
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8 | 1;
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { VV A; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, A); int F = m - 1, mk[MX] = {0}; mk[F] = 1; vector<int> lf; int sp = 0; for (int y = 1; y < m; y++) if (A[y].size() == 1) { sp += A[y][0] == 0; if (y != F) lf.push_back(y); }
        u32 g = 0; L z, t; for (int y : lf) if (cut(x, m, 1 << y, 1, z) && S[m - 1].find(z)) g |= 1u << y; for (int y : lf) for (int q : lf) if (y < q && !((g >> y & 1) && (g >> q & 1)) && cut(x, m, 1 << y | 1 << q, 2, z) && S[m - 2].find(z) && !cut(x, m, 1 << y, 1, t) && !cut(x, m, 1 << q, 1, t)) g |= 1u << y | 1u << q;
        set<u64> W, O; for (int y : lf) if (A[y][0]) { mk[y] = 2; u64 h = hw(A, 0, -1, mk); mk[y] = 0; W.insert(h); if (g >> y & 1) O.insert(h); } bool U = W.size() == O.size(); it.second = 8 | U;
        auto& r = Q[th][hw(A, 0, -1, mk)]; if (r.t.empty()) { r.t = st(A, 0, -1, F); r.j = sp; r.br = sz(A, F, 0); for (int y : A[0]) r.mx = max(r.mx, sz(A, y, 0)); mk[F] = 0; r.rt = hw(A, 0, -1, mk); r.any = !W.empty(); } r.n++; if (U) { r.U = true; r.nU++; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { it->second.U |= q.second.U; it->second.n += q.second.n; it->second.nU += q.second.nU; } }
    vector<unordered_map<u64, P>> W(NT);   // A1 with both ends fixed
    if (m >= 4) par([&](int s, int th) { VV A0, A; for (auto& it : S[m - 1].h[s]) if (it.second & 1) { map<u64, pair<u64, bool>> got; adj(it.first, m - 1, A0); for (int w = 1; w < m - 1; w++) { A = A0; A.push_back({w}); A[w].push_back(m - 1); int mk[MX] = {0}; mk[m - 2] = 1; u64 r = hw(A, 0, -1, mk); mk[m - 1] = 2; got.insert({hw(A, 0, -1, mk), {r, false}}); }
          moves(it.first, m - 1, [&](const L& y, int, int sz1, int s0, int) { if (sz1 != 1 || s0 == 0 || s0 == m - 1) return; auto p = S[m].find(y); if (!p || !(*p & 1)) return; adj(y, m, A); int mk[MX] = {0}; mk[m - 1] = 1; mk[s0] = 2; auto i = got.find(hw(A, 0, -1, mk)); if (i != got.end()) i->second.second = true; });
          for (auto& q : got) { auto& p = W[th][q.first]; p.T = q.second.first; p.tot++; p.ok += q.second.second; } } });
    for (int i = 1; i < NT; i++) for (auto& q : W[i]) { auto& p = W[0][q.first]; p.T = q.second.T; p.tot += q.second.tot; p.ok += q.second.ok; }
    for (auto& w : W[0]) { auto q = Q[0].find(w.second.T); if (q == Q[0].end()) continue; if (w.second.ok == w.second.tot) q->second.A1 = true; q->second.best = max(q->second.best, double(w.second.ok) / w.second.tot); }
    if (m < 5) { if (m < N) grow(S, m, N); continue; }
    map<u64, array<int, 4>> T; map<u64, string> nm; long tot = 0, us = 0, un = 0, ub = 0, bs = 0, bn = 0, bb = 0, a1 = 0, na = 0; double av = 0; string e1, e2, e3; auto mn = [](string& a, const string& b) { if (a.empty() || b < a) a = b; };
    for (auto& q : Q[0]) { auto& r = q.second; if (r.j < 2) continue; tot++; auto& t = T[r.rt]; nm[r.rt] = r.t; t[0] |= r.U; if (r.br == 1) { us++; if (!r.U) { bs++; mn(e1, r.t); } } else { un++; if (!r.U) { bn++; mn(e2, r.t); } } if (r.br == r.mx) { ub++; if (!r.U) { bb++; mn(e3, r.t); } } if (r.any) { na++; a1 += !r.A1; av += r.best; } }
    long bad = 0; string e4; for (auto& t : T) if (!t.second[0]) { bad++; mn(e4, nm[t.first]); }
    printf("m=%d j>=2: edge-rooted with a line %ld | no IU line: u a spare %ld/%ld %s | u not a spare %ld/%ld %s | u largest branch %ld/%ld %s | for no u at all %ld/%zu %s | A1 fails %ld/%ld best share %.3f\n", m, tot, bs, us, e1.c_str(), bn, un, e2.c_str(), bb, ub, e3.c_str(), bad, T.size(), e4.c_str(), a1, na, na ? av / na : 0.); fflush(stdout);
    S[m - 2].clear(); if (m < N) grow(S, m, N); } }
