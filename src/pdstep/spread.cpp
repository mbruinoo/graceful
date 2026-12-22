// spread.cpp N SEED [K=1] [MODE=re] [LIST]: spread from the star at one size N. Trees (T, v), v of largest degree, are done in order of the sum of distances to v. Each keeps K lines chosen at random among
// those handed to it; each kept line hands on every line one slide away whose sum is larger and whose largest degree is still at v. No search, no backtracking, nothing tested but "is a tree".
// MODE letters: r flip (one branch re-hung on the other side of its top, same length), e exchange (two branches exchange lengths, each on either side), k two flips at once, a: v need not have the largest degree
// Every line made is graceful because the set of lengths does not change. Prints the number of pairs reached. LIST: write the trees reached to a file.
#include "pd.h"
#include <cassert>
typedef array<unsigned char, 32> Arr; struct Node { int seen = 0; vector<Arr> ln; };
static u64 rs; static inline u64 rnd() { rs += 0x9e3779b97f4a7c15ULL; return mix(rs); }
int main(int c, char** v) { int m = atoi(v[1]); rs = mix(atoi(v[2]) + 12345); int K = c > 3 ? atoi(v[3]) : 1; string M = c > 4 ? v[4] : "re"; bool any = M.find('a') != string::npos, fl = M.find('r') != string::npos, ex = M.find('e') != string::npos, kp = M.find('k') != string::npos;
  vector<unordered_map<u64, Node>> B(m * m / 2 + m); Line S; S.m = m; for (int d = 1; d < m; d++) S.a[d] = 0; Info I, J; I.build(S); Arr a0{}; B[m - 1][I.h[0]].ln.push_back(a0); long tot = 0, slides = 0; FILE* lf = c > 5 ? fopen(v[5], "w") : 0;
  for (size_t p = m - 1; p < B.size(); p++) { for (auto& kv : B[p]) { tot++; bool first = true; for (auto& A : kv.second.ln) { Line L; L.m = m; for (int d = 1; d < m; d++) L.a[d] = A[d]; I.build(L); if (first && lf) fprintf(lf, "%s\n", I.str().c_str()); first = false;
        auto give = [&](int c1, int u1, int c2, int u2) {
          Line Z = L; Z.a[abs(c1 - u1)] = min(c1, u1); if (c2 >= 0) Z.a[abs(c2 - u2)] = min(c2, u2); J.build2(Z); if (J.cnt < m) return; if (J.sum <= (int)p) return; if (!any && !J.maxroot()) return; slides++; J.hash(); Node& t = B[J.sum][J.h[0]]; t.seen++; if ((int)t.ln.size() < K) { Arr b{}; for (int d = 1; d < m; d++) b[d] = Z.a[d]; t.ln.push_back(b); } else { u64 r = rnd() % t.seen; if (r < K) { Arr b{}; for (int d = 1; d < m; d++) b[d] = Z.a[d]; t.ln[r] = b; } } };
        if (fl) for (int c1 = 1; c1 < m; c1++) { int u = 2 * c1 - I.par[c1]; if (u >= 0 && u < m) give(c1, u, -1, -1); }
        if (ex || kp) for (int c1 = 1; c1 < m; c1++) for (int c2 = 1; c2 < c1; c2++) for (int w = 0; w < 8; w++) { bool x = w & 1; if (x ? !ex : !kp) continue; int e1 = x ? I.pd[c2] : I.pd[c1], e2 = x ? I.pd[c1] : I.pd[c2], u1 = w & 2 ? c1 - e1 : c1 + e1, u2 = w & 4 ? c2 - e2 : c2 + e2; if (u1 < 0 || u2 < 0 || u1 >= m || u2 >= m) continue; if (!x && (u1 == I.par[c1] || u2 == I.par[c2])) continue; give(c1, u1, c2, u2); } } }
    unordered_map<u64, Node>().swap(B[p]); }
  printf("n %d seed %s K %d mode %s pairs reached %ld slides %ld\n", m, v[2], K, M.c_str(), tot, slides); }
