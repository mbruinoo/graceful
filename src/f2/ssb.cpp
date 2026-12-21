// ssb.cpp: all BUILDABLE lines (class A, v on slot 0) of given rooted trees, and how many are self-served: every leaf-bearing dot other than v has a clean single or a clean pair of its own leaves.
// stdin "name tree"; usage: ./ssb [THREADS]. Prints per tree: lines, self-served, the share of leaf-bearing dots that are single-type on the best line, one line.
#include "../laststep/big.h"
static bool cleanp(const L& x, int n, int p, int q, int lp, int lq) { if (lp > lq) swap(p, q), swap(lp, lq); for (int d = 1; d < n; d++) { int a = x.a[d], b = a + d; int c = (a < p && p < b) + (q >= 0 && a < q && q < b); int r = (lp < d) + (q >= 0 && lq < d); if (c != r) return false; } return true; }
int main(int c, char** v) { int NTH = c > 1 ? atoi(v[1]) : 4; vector<pair<string, string>> in; string a, b; while (cin >> a >> b) in.push_back({a, b}); atomic<size_t> nx{0}; vector<thread> th; mutex mu;
  for (int t = 0; t < NTH; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < in.size()) { VV T = parse(in[i].second); int n = T.size(); vector<Set> LV; if (!allLines(T, LV, 60000000)) { lock_guard<mutex> g(mu); printf("%s %s n %d CAPPED\n", in[i].first.c_str(), in[i].second.c_str(), n); fflush(stdout); continue; } long tot = 0, ss = 0; int best = -1; string ex; VV A;
      for (auto& it : LV[n]) { tot++; const L& x = it.first; adj(x, n, A); int ln[MX]; for (int d = 1; d < n; d++) { if (A[x.a[d]].size() == 1) ln[x.a[d]] = d; if (A[x.a[d] + d].size() == 1) ln[x.a[d] + d] = d; }
        bool ok = true; int sg = 0; for (int w = 1; w < n && ok; w++) { vector<int> l; if (A[w].size() > 1) for (int y : A[w]) if (y && A[y].size() == 1) l.push_back(y); if (l.empty()) continue; bool g = false; for (int y : l) if (cleanp(x, n, y, -1, ln[y], 99)) { g = true; sg++; break; }
          for (size_t p = 0; p < l.size() && !g; p++) for (size_t q = p + 1; q < l.size() && !g; q++) g = cleanp(x, n, l[p], l[q], ln[l[p]], ln[l[q]]); ok = g; }
        if (ok) { ss++; if (sg > best) best = sg, ex = show(x, n); } }
      lock_guard<mutex> g(mu); printf("%s %s n %d lines %ld ss %ld singles %d  %s\n", in[i].first.c_str(), in[i].second.c_str(), n, tot, ss, best, ex.c_str()); fflush(stdout); } });
  for (auto& t : th) t.join(); }
