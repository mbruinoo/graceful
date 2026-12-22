// cspread.cpp N SEED K C [LIST]: as spread.cpp, but a step takes 1 to C branches hanging on v (each with bracket length = its own slot) and re-hangs them as ONE cycle of pi: branch c_i gets the length c_{i+1}, on either side.
// So every kept line is graceful, has v on slot 0 with the largest degree, and all cycles of pi of length at most C. Prints the pairs (T, v) reached.
#include "pd.h"
typedef array<unsigned char, 32> Arr; struct Node { int seen = 0; vector<Arr> ln; };
static u64 rs; static inline u64 rnd() { rs += 0x9e3779b97f4a7c15ULL; return mix(rs); }
int main(int c, char** v) { int m = atoi(v[1]), K = atoi(v[3]), C = atoi(v[4]); rs = mix(atoi(v[2]) + 999); vector<unordered_map<u64, Node>> B(m * m / 2 + m); Line S; S.m = m; for (int d = 1; d < m; d++) S.a[d] = 0; Info I, J; I.build(S); B[m - 1][I.h[0]].ln.push_back(Arr{}); long tot = 0, st = 0; FILE* lf = c > 5 ? fopen(v[5], "w") : 0;
  for (size_t p = m - 1; p < B.size(); p++) { for (auto& kv : B[p]) { tot++; bool first = true; for (auto& A : kv.second.ln) { Line L; L.m = m; for (int d = 1; d < m; d++) L.a[d] = A[d]; I.build(L); if (first && lf) fprintf(lf, "%s\n", I.str().c_str()); first = false; vector<int> F; for (int x = 1; x < m; x++) if (I.par[x] == 0) F.push_back(x); int mxd = 0; for (int i = 1; i < m; i++) mxd = max(mxd, I.deg[i]);
        auto give = [&](Line& Z, int k) { if (I.deg[0] - k < mxd) return; J.build2(Z); if (J.cnt < m || !J.maxroot()) return; st++; J.hash(); Node& t = B[J.sum][J.h[0]]; t.seen++; int at = -1; if ((int)t.ln.size() < K) { t.ln.push_back(Arr{}); at = t.ln.size() - 1; } else { u64 r = rnd() % t.seen; if (r < K) at = r; } if (at >= 0) for (int d = 1; d < m; d++) t.ln[at][d] = Z.a[d]; };
        // cyc: smallest first; rec picks the next branch; the branch before it gets its slot as length
        int cy[8]; function<void(Line&, int)> rec = [&](Line& Z, int k) { auto put = [&](Line& Y, int x, int len, auto then) { int old = Y.a[len]; for (int u : {x + len, x - len}) if (u > 0 && u < m) { Y.a[len] = min(x, u); then(); } Y.a[len] = old; };
          put(Z, cy[k - 1], cy[0], [&] { give(Z, k); }); if (k < C) for (int y : F) { if (y <= cy[0]) continue; bool dup = false; for (int j = 0; j < k; j++) dup |= cy[j] == y; if (dup) continue; cy[k] = y; put(Z, cy[k - 1], y, [&] { rec(Z, k + 1); }); } };
        for (int x : F) { cy[0] = x; Line Z = L; rec(Z, 1); } } } unordered_map<u64, Node>().swap(B[p]); }
  printf("n %d seed %s K %d longest cycle %d pairs reached %ld steps %ld\n", m, v[2], K, C, tot, st); }
