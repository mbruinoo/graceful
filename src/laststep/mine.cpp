// mine.cpp: which kinds of last move realise LAST(j)?  All class-A lines with the root v on slot 0 throughout, all trees at once.
// For every (T, v, y) with j >= JMIN spares of v other than y: which of the features below some last move has. Also: fewest leaf
// orbits left out by one line (universal line).   usage: ./mine MAXN [JMIN] [EXAMPLES]
#define NOMAIN
#include "../whyend/lines.cpp"
typedef unsigned int u32; typedef vector<vector<int>> VV;
static VV AD; static u64 HV[MX + 1]; static int PAR[MX + 1];
static u64 dfsh(int c, int p) { u64 s = 0x1234567; PAR[c] = p; for (int y : AD[c]) if (y != p) s += mix(dfsh(y, c) + 0x9e3779b97f4a7c15ULL); HV[c] = s; return mix(s); }
static u64 marked(int w) { u64 old = mix(HV[w]), nw = mix(HV[w] ^ 0x5bd1e995a7c3f1ULL); int c = w; while (PAR[c] >= 0) { int p = PAR[c]; u64 s = HV[p] - mix(old + 0x9e3779b97f4a7c15ULL) + mix(nw + 0x9e3779b97f4a7c15ULL); old = mix(HV[p]); nw = mix(s); c = p; } return nw; }
static string mstr(int c, int p, int w) { vector<string> k; for (int y : AD[c]) if (y != p) k.push_back(mstr(y, c, w)); sort(k.rbegin(), k.rend()); string s = c == w ? "[" : "("; for (auto& x : k) s += x; return s + (c == w ? "]" : ")"); }
// remove the dots in mask (all leaves, none of them slot 0) and close up; true if the rest is graceful
static bool cut(const L& x, int m, int mask, int k, L& y) { memset(y.a, 0, MX); int up[MX + 1], c = 0; for (int s = 0; s < m; s++) { up[s] = s - c; c += mask >> s & 1; } u32 used = 0;
  for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; if ((mask >> a & 1) || (mask >> b & 1)) continue; int l = up[b] - up[a]; if (l < 1 || l >= m - k || (used >> l & 1)) return false; used |= 1u << l; y.a[l] = up[a]; } return true; }
static const char* FN[] = {"any last move", "single", "pair with a spare", "pair, partner not a spare", "y beside its parent", "single, y beside its parent", "y on slot 1", "a spare on the far end", "two spares on the two far slots",
  "a spare on slot 1", "y beside a spare", "parent of y on the far end", "single or pair with a spare", "y and a spare are the last two, any manner", "same, and the spare on the far end", "y and another leaf last two, any manner", "y and two spares cut to a buildable line",
  "far end = parent or grandparent of y", "single, no spare on far end", "last-two(y,spare) and y beside its parent", "pair with a spare, spare beside y", "single with k=0..1 (long bracket)", "y on the two slots nearest v or its parent"};
static const int NF = sizeof(FN) / sizeof(*FN);
int main(int argc, char** argv) { int N = atoi(argv[1]), J0 = argc > 2 ? atoi(argv[2]) : 2, LM = argc > 3 ? atoi(argv[3]) : 1; vector<Set> S(N + 1); L e; memset(e.a, 0, MX); S[2][e] = 8;
  struct R { u32 f; string t; int j; }; map<int, array<string, NF>> first; vector<array<string, 1>> dummy;
  for (int m = 2; m <= N; m++) { unordered_map<u64, R> Q; struct U { int miss; int tot; string t; long cnt; int j; }; unordered_map<u64, U> UL;
    if (m >= 4) for (auto& it : S[m]) { const L& x = it.first; adj(x, m, AD); int sp = 0; vector<int> lf; int spm = 0; for (int y : AD[0]) if (AD[y].size() == 1) { sp++; spm |= 1 << y; } if (sp < J0) continue; for (int y = 1; y < m; y++) if (AD[y].size() == 1) lf.push_back(y);
      u64 root = dfsh(0, -1); set<u64> all, ok;
      for (int y : lf) { int w = AD[y][0], j = sp - (w == 0); if (j < J0) continue; L z; u32 f = 0; auto in = [&](int mask, int k) { return cut(x, m, mask, k, z) && S[m - k].count(z); };
        int os = spm & ~(1 << y); bool far = os >> (m - 1) & 1, s1 = os >> 1 & 1, adjp = abs(y - w) == 1, nearsp = (os >> (y - 1) & 1) || (os >> (y + 1) & 1); int gp = 0; for (int q : AD[w]) if (q == m - 1) gp = 1;
        auto put = [&](u32 b) { f |= b | 1; if (adjp) f |= 1 << 4; if (y == 1) f |= 1 << 6; if (far) f |= 1 << 7; if (far && (os >> (m - 2) & 1)) f |= 1 << 8; if (s1) f |= 1 << 9; if (nearsp) f |= 1 << 10; if (w == m - 1) f |= 1 << 11; if (w == m - 1 || gp) f |= 1 << 17; if (adjp || y <= 2) f |= 1 << 22; };
        bool one = in(1 << y, 1); if (one) { put(1 << 1 | 1 << 12); if (adjp) f |= 1 << 5; if (!far) f |= 1 << 18; if (abs(y - w) >= m - 2) f |= 1 << 21; }
        for (int q : lf) if (q != y) { bool isp = os >> q & 1; if (!in(1 << y | 1 << q, 2)) continue; f |= 1 << 15; L t; bool g1 = cut(x, m, 1 << y, 1, t), g2 = cut(x, m, 1 << q, 1, t); 
            if (!g1 && !g2) { put(isp ? 1 << 2 | 1 << 12 : 1 << 3); if (isp && abs(q - y) == 1) f |= 1 << 20; }
            if (isp && (g1 || !g2)) { f |= 1 << 13; if (q == m - 1) f |= 1 << 14; if (adjp) f |= 1 << 19; } }   // g2 only: y goes in first, the spare last: y is not last
        if (sp - (w == 0) >= 2 && !(f >> 16 & 1)) for (int a : lf) if (os >> a & 1) for (int b : lf) if (b > a && (os >> b & 1) && in(1 << y | 1 << a | 1 << b, 3)) f |= 1 << 16;
        u64 h = marked(y); all.insert(h); if (f & 1) ok.insert(h); auto& q = Q[h]; if (q.t.empty()) { q.t = mstr(0, -1, y); q.j = j; q.f = 0; } q.f |= f; }
      if (!all.empty()) { auto& u = UL[root]; int ms = all.size() - ok.size(); if (u.t.empty()) { u = {ms, (int)all.size(), mstr(0, -1, -1), 0, sp}; } if (ms < u.miss) { u.miss = ms; u.cnt = 0; } if (ms == u.miss) u.cnt++; } }
    if (m >= 4) { long T = Q.size(); printf("m=%d lines %zu triples %ld\n", m, S[m].size(), T);
      for (int i = 0; i < NF; i++) { long c = 0; string ex; int sh = 0; array<long, 6> bj{}; for (auto& q : Q) if (!(q.second.f >> i & 1)) { c++; bj[min(5, q.second.j)]++; if (ex.empty() || q.second.t < ex) ex = q.second.t; } printf("   %-48s missing %6ld", FN[i], c); if (c) printf("  by j=0..5: %ld %ld %ld %ld %ld %ld  e.g. %s", bj[0], bj[1], bj[2], bj[3], bj[4], bj[5], ex.c_str()); printf("\n"); }
      map<int, long> hu; string ex; for (auto& u : UL) { hu[u.second.miss]++; if (u.second.miss && (ex.empty() || u.second.t < ex)) ex = u.second.t; } printf("   universal line: leaf orbits left out by the best line:"); for (auto& h : hu) printf(" %d:%ld", h.first, h.second); printf(" e.g. %s\n", ex.c_str()); fflush(stdout); }
    if (m == N) break;
    for (auto& it : S[m]) moves(it.first, m, [&](const L& y, int bits, int sz, int s0, int) { if (m + sz <= N && s0 != 0) S[m + sz][y] = 8; }); } }
