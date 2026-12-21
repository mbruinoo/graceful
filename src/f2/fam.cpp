// fam.cpp: every graceful line (v on slot 0) of given rooted trees, which are buildable (class A), and which leaves are last on them.
// stdin: "name tree" per line. env SHOW=1 prints lines. Peels asked twice: rest graceful (g), rest buildable (b; only from buildable lines).
// out: name n lines buildable | universal lines g, b | orbits | orbits last on some line g, b | lines with both of the first two leaf classes alone
#include "ln.h"
int main() { vector<pair<string, string>> in; string a, b; while (cin >> a >> b) in.push_back({a, b}); vector<string> out(in.size()); atomic<size_t> nx{0}; vector<thread> th; bool SH = getenv("SHOW");
  mutex mu; size_t pr = 0; vector<char> done(in.size(), 0);
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < in.size()) { VV T = parse(in[i].second); Lines E(T); E.run(); Build B; int n = T.size(); long nb = 0, ug = 0, ub = 0, dbl = 0; set<string> all, lg, lb; string sh; map<string, int> id;
      for (int y = 1; y < n; y++) if (T[y].size() == 1 && T[y][0] != 0) all.insert(canonm(T, 0, -1, y)); int k = 0; for (auto& s : all) id[s] = k++;
      for (auto& x : E.out) { int bu = B.go(x); nb += bu; VV A = adj(x); vector<int> lf = leaves(x); L z; int m = lf.size(); vector<int> g(m, 0), bb(m, 0); vector<vector<int>> pg(m); // bit0 alone bit1 pair
        vector<int> al(m, 0); for (int p = 0; p < m; p++) if (cut(x, 1ULL << lf[p], z)) { al[p] = 1; g[p] |= 1; if (B.go(z)) bb[p] |= 1; }
        vector<string> ps; for (int p = 0; p < m; p++) for (int q = p + 1; q < m; q++) if (!al[p] && !al[q] && cut(x, 1ULL << lf[p] | 1ULL << lf[q], z)) { g[p] |= 2; g[q] |= 2; bool w = B.go(z); if (w) bb[p] |= 2, bb[q] |= 2; ps.push_back(to_string(lf[p]) + "+" + to_string(lf[q]) + (w ? "" : "!")); }
        set<string> og, ob, oa; string s1; for (int p = 0; p < m; p++) { if (al[p]) s1 += " " + to_string(lf[p]) + (bb[p] & 1 ? "" : "!"); if (A[lf[p]][0] == 0) continue; string o = canonm(A, 0, -1, lf[p]); if (g[p]) og.insert(o), lg.insert(o); if (bb[p]) ob.insert(o), lb.insert(o); if (al[p]) oa.insert(o); }
        bool G = og.size() == all.size(), Bq = ob.size() == all.size(); ug += G; ub += Bq; dbl += oa.size() == all.size();
        if (SH) { sh += "\n   " + string(bu ? "B" : "-") + (Bq ? "U" : G ? "u" : ".") + " "; for (int s = 0; s < n; s++) { int dgr = A[s].size(); if (dgr > 1 || s == 0) { vector<int> v; for (int y : A[s]) v.push_back(y); sort(v.begin(), v.end()); sh += to_string(s) + ":{"; for (size_t u = 0; u < v.size(); u++) sh += (u ? "," : "") + to_string(v[u]); sh += "} "; } } sh += "| alone" + s1 + " | pairs"; for (auto& p : ps) sh += " " + p; } }
      stringstream o; o << in[i].first << " n " << n << " lines " << E.out.size() << " built " << nb << " univ_g " << ug << " univ_b " << ub << " orbits " << all.size() << " last_g " << lg.size() << " last_b " << lb.size() << " allalone " << dbl << sh; { lock_guard<mutex> G(mu); out[i] = o.str(); done[i] = 1; while (pr < in.size() && done[pr]) { puts(out[pr].c_str()); pr++; } fflush(stdout); } } });
  for (auto& t : th) t.join(); }
