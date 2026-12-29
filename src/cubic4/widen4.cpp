// (copy of ../cubic3 with 67 letters)
// ./widen ALPHABET NEW rows... < refused words : print the places reached after each letter of a refused word, and where
// there are fewer than TH of them add rows ending there (a stretch of 1..LMAX letters from a place reached before it, to
// a place below QW not yet reached).  New rows are appended to NEW.  env TH (default 6), LMAX (12), QW (9), SHOW=1.
#include "table4.h"
int main(int c, char **v) { string al = v[1]; initT(); for (int i = 3; i < c; i++) { ifstream f(v[i]); string L; while (getline(f, L)) addRow(L, al); }
  { ifstream f(v[2]); string L; while (getline(f, L)) addRow(L, al); }
  auto env = [](const char *n, int d) { return getenv(n) ? atoi(getenv(n)) : d; }; int TH = env("TH", 6), LMAX = env("LMAX", 12), QW = env("QW", 9), show = env("SHOW", 0);
  ofstream out(v[2], ios::app); map<tuple<string,int,int>,int> tried; long added = 0; string w; vector<string> W; while (cin >> w) W.push_back(w);
  // env BAD: rows already rejected (stretch, p, q) are never proposed again
  if (getenv("BAD")) { ifstream f(getenv("BAD")); string L; while (getline(f, L)) { istringstream s(L); string k, w; int p, q; s >> k; if (k != "B") continue; s >> p >> w >> q; tried[{w, p, q}] = -2; } }
  auto masks = [&](const string &w) { S s = start(), t; vector<unsigned> M{1}; for (char ch : w) { M.push_back(step(s, lid(ch), t)); s.swap(t); } return M; };
  for (auto &w : W) { auto M = masks(w); if (M.back()) continue;
    if (show) { printf("%s\n", w.c_str()); for (size_t i = 1; i < M.size(); i++) printf("%c:%d ", w[i-1], __builtin_popcount(M[i])); puts(""); }
    for (int i = 1; i < (int)w.size(); i++) { if (__builtin_popcount(M[i] & ((1u << QW) - 1)) >= TH) continue;
      vector<pair<int,int>> A; unsigned need = ((1u << QW) - 1) & ~M[i]; // (length, p)
      for (int l = 1; l <= min(LMAX, i); l++) for (int p = 0; p < Q0; p++) if (M[i-l] >> p & 1) A.push_back({l, p});
      vector<tuple<int,int,int>> J; for (auto [l, p] : A) for (int q = 0; q < QW; q++) if (need >> q & 1) J.push_back({l, p, q});
      atomic<size_t> nx{0}; mutex mu; map<int,pair<int,string>> best; vector<thread> th; vector<char> done(J.size(), 0); atomic<unsigned> got{0};
      for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t j; while ((j = nx++) < J.size()) { auto [l, p, q] = J[j]; string s = w.substr(i - l, l); if (got >> q & 1) continue;
            { lock_guard<mutex> g(mu); auto it = tried.find({s, p, q}); if (it != tried.end()) continue; }
            Tree tr(s, false); if (tr.n > 127) continue; Search se(tr); int z = -1; for (int r = 0; r < 40 && z < 0; r++) z = se.run(p, q, 300, 1, r);
            lock_guard<mutex> g(mu); tried[{s, p, q}] = z; if (z > 0) { got |= 1u << q; auto it = best.find(q); if (it == best.end() || l < it->second.first) { string row = "B " + to_string(p) + " " + s + " " + to_string(q); for (int x : se.f) row += " " + to_string(x); best[q] = {l, row}; } } } });
      for (auto &x : th) x.join(); for (auto &[q, r] : best) { out << r.second << "\n"; addRow(r.second, al); added++; }
      if (!best.empty()) M = masks(w); }
    if (show) { auto M2 = masks(w); for (size_t i = 1; i < M2.size(); i++) printf("%c:%d ", w[i-1], __builtin_popcount(M2[i])); printf("=> %s\n", M2.back() ? "spelled" : "refused"); } }
  fprintf(stderr, "widen: %ld rows\n", added); }
