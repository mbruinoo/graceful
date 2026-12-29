// ./univ groups rows good bad : a row is UNIVERSAL if every variant of it (each model letter X replaced, independently at
// each place, by any letter of its group) has a labelling with the same end places.  Universal rows are appended to good,
// others to bad; rows already in either are skipped.  env MAXV (default 50000): rows with more variants go to bad.
#include "solve4.h"
int main(int c, char **v) { vector<string> G(128); { ifstream f(v[1]); string x, m; while (f >> x >> m) G[x[0]] = m; }
  auto key = [](const string &L) { istringstream s(L); string a, b, c, d; s >> a >> b >> c; if (a == "B") { s >> d; return a + " " + b + " " + c + " " + d; } return a + " " + b + " " + c; };
  unordered_set<string> done; for (int i = 3; i < 5; i++) { ifstream f(v[i]); string s; while (getline(f, s)) done.insert(key(s)); }
  vector<string> L; { ifstream f(v[2]); string s; while (getline(f, s)) if (!done.count(key(s))) L.push_back(s); }
  long maxv = getenv("MAXV") ? atol(getenv("MAXV")) : 50000; ofstream good(v[3], ios::app), bad(v[4], ios::app); mutex mu; atomic<size_t> nx{0}; atomic<long> ng{0}, nb{0}, ns{0}; vector<thread> th;
  unordered_map<string,char> memo[64]; mutex mm[64];
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; mt19937 rg(t + 1); while ((i = nx++) < L.size()) { istringstream s(L[i]); string k, w; int p = -1, q, r = 0; s >> k; if (k == "B") s >> p >> w >> q; else { s >> w >> q >> r; w = "e" + w; p = r; }
        vector<int> at; long nv = 1; for (size_t j = 0; j < w.size(); j++) if (!G[(int)w[j]].empty() && !(k == "T" && j == 0)) { at.push_back(j); nv *= G[(int)w[j]].size() + 1; if (nv > maxv) break; }
        bool ok = nv <= maxv; vector<long> ord(ok ? nv - 1 : 0); iota(ord.begin(), ord.end(), 1); shuffle(ord.begin(), ord.end(), rg);
        for (long m : ord) { string u = w; long x = m; for (int j : at) { const string &g = G[(int)w[j]]; int d = x % (g.size() + 1); x /= g.size() + 1; if (d) u[j] = g[d - 1]; }
          string mk = u + " " + to_string(p) + " " + to_string(q); size_t h = hash<string>()(mk) % 64; int z = 2; { lock_guard<mutex> g(mm[h]); auto it = memo[h].find(mk); if (it != memo[h].end()) z = it->second; }
          if (z == 2) { Tree tr(u, false); z = -1; if (tr.n <= 127) { Search se(tr); for (int a = 0; a < 300 && z < 0; a++) z = se.run(p, q >= 16 ? -1 : q, 300 + 4 * tr.n + (a > 100 ? 2000 : 0), 1, a); } ns++; lock_guard<mutex> g(mm[h]); memo[h][mk] = z > 0; if (z <= 0) z = 0; }
          if (z <= 0) { ok = false; break; } }
        lock_guard<mutex> g(mu); if (ok) good << L[i] << "\n", ng++; else bad << L[i] << "\n", nb++; } });
  for (auto &t : th) t.join(); fprintf(stderr, "univ: rows %zu, universal %ld, not %ld, searches %ld\n", L.size(), (long)ng, (long)nb, (long)ns); }
