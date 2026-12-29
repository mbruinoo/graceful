#include "solve4.h"
// ./expand groups rows : print the row and every variant of it (model letters replaced by group letters) that has a labelling
int main(int c, char **v) { vector<string> G(128); { ifstream f(v[1]); string x, m; while (f >> x >> m) G[x[0]] = m; }
  vector<string> L; { ifstream f(v[2]); string s; while (getline(f, s)) L.push_back(s); } mutex mu; atomic<size_t> nx{0}; atomic<long> y{0}, no{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < L.size()) { istringstream s(L[i]); string k, w, out = L[i] + "\n"; int p = -1, q, r = 0; s >> k; if (k == "B") s >> p >> w >> q; else { s >> w >> q >> r; w = "e" + w; p = r; }
        vector<int> at; long nv = 1; for (size_t j = 0; j < w.size(); j++) if (!G[(int)w[j]].empty() && !(k == "T" && j == 0)) at.push_back(j), nv *= G[(int)w[j]].size() + 1;
        for (long m = 1; m < nv && nv <= 2000; m++) { string u = w; long x = m; for (int j : at) { const string &g = G[(int)w[j]]; int d = x % (g.size() + 1); x /= g.size() + 1; if (d) u[j] = g[d - 1]; }
          Tree tr(u, false); if (tr.n > 127) continue; Search se(tr); int z = -1; for (int a = 0; a < 40 && z < 0; a++) z = se.run(p, q >= 16 ? -1 : q, 300 + 4 * tr.n, 1, a); if (z <= 0) { no++; continue; } y++; int qq = tr.N[tr.col[tr.last]] - 1 - se.f[tr.last];
          out += k == "B" ? "B " + to_string(p) + " " + u + " " + to_string(qq) : "T " + u.substr(1) + " " + to_string(qq) + " " + to_string(r); for (int x2 : se.f) out += " " + to_string(x2); out += "\n"; }
        lock_guard<mutex> g(mu); fputs(out.c_str(), stdout); } });
  for (auto &t : th) t.join(); fprintf(stderr, "variants found %ld, not %ld\n", (long)y, (long)no); }
