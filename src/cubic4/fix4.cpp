// (copy of ../cubic3 with 67 letters)
// ./fix ALPHABET NEW rows... < refused words : for each word still refused, blocks on its last k letters (k = 2, 3, ...)
// from a place the letters before arrive on, to any place; last, a row for the whole tree.  New rows are appended to NEW.
#include "table4.h"
int main(int c, char **v) { string al = v[1]; initT(); for (int i = 3; i < c; i++) { ifstream f(v[i]); string L; while (getline(f, L)) addRow(L, al); }
  { ifstream f(v[2]); string L; while (getline(f, L)) addRow(L, al); }
  vector<string> W; string w; while (cin >> w) W.push_back(w); ofstream out(v[2], ios::app); long added = 0, wholes = 0, und = 0;
  auto masks = [&](const string &w) { S s = start(), t; vector<unsigned> M{1}; unsigned m = 0; for (char ch : w) { m = step(s, lid(ch), t); s.swap(t); M.push_back(m); } return M; };
  set<pair<string,int>> tried; int K = getenv("KMAX") ? atoi(getenv("KMAX")) : 14;
  for (int k = 2; k <= K + 1 && !W.empty(); k++) { vector<string> open; vector<pair<string,int>> A; for (auto &w : W) { auto M = masks(w); if (M.back()) continue; open.push_back(w); if (k <= K && k <= (int)w.size()) { int i = w.size() - k; for (int p = 0; p < Q0; p++) if (M[i] >> p & 1) if (tried.insert({w.substr(i), p}).second) A.push_back({w.substr(i), p}); } } W = open;
    if (k > K) break; atomic<size_t> nx{0}; vector<string> R(A.size()); vector<thread> th;
    for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { Tree tr(A[i].first, false); Search s(tr); if (tr.n > 127) continue; // an end stretch may stop anywhere; a middle one should stop on a joining place
        int z = -1; bool end = A[i].first.back() == 'e'; for (int r = 0; r < 120 && z != 1; r++) z = s.run(A[i].second, r < 105 && !end ? (r + (int)i) % Q0 : -1, 200 + 10L * tr.n, 1, r); if (z > 0) { R[i] = "B " + to_string(A[i].second) + " " + A[i].first + " " + to_string(tr.N[tr.col[tr.last]] - 1 - s.f[tr.last]); for (int x : s.f) R[i] += " " + to_string(x); } } });
    for (auto &x : th) x.join(); for (auto &r : R) if (!r.empty()) { out << r << "\n"; addRow(r, al); added++; } }
  for (auto &w : W) { if (masks(w).back()) continue; Tree t(w, true); Search s(t); int z = -1; if (t.n <= 127) for (int r = 0; r < 20000 && z < 0; r++) z = s.run(-1, -1, 200 + 10L * t.n, 1, r);
    if (z > 0) { string row = "T " + w + " " + to_string(t.N[t.col[t.last]] - 1 - s.f[t.last]) + " " + to_string(s.f[0]); for (int x : s.f) row += " " + to_string(x); out << row << "\n"; addRow(row, al); wholes++; } else { und++; fprintf(stderr, "%s %s\n", z ? "undecided" : "NONE", w.c_str()); } }
  fprintf(stderr, "fix: %ld blocks, %ld whole trees, %ld left\n", added, wholes, und); }
