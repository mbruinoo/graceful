// ./syn X Y rows [out] : the letter Y may stand for X if every row containing X, with ANY subset of its X's replaced by Y,
// has a labelling with the same end places.  Prints the number of variants with none; out gets the variant rows found.
#include "solve4.h"
int main(int c, char **v) { char X = v[1][0], Y = v[2][0]; vector<string> L; { ifstream f(v[3]); string s; while (getline(f, s)) L.push_back(s); }
  atomic<size_t> nx{0}; atomic<long> ok{0}, no{0}, un{0}, rows{0}; mutex mu; string out; set<size_t> bad;
  vector<thread> th; for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < L.size()) { istringstream s(L[i]); string k, w; int p = -1, q, r = 0; s >> k; if (k == "B") s >> p >> w >> q; else s >> w >> q >> r;
        string full = k == "B" ? w : "e" + w; if (k == "T") p = r; vector<int> at; for (size_t j = 0; j < full.size(); j++) if (full[j] == X) at.push_back(j); if (at.empty()) continue; rows++;
        for (long m = 1; m < (1L << at.size()); m++) { string u = full; for (size_t j = 0; j < at.size(); j++) if (m >> j & 1) u[at[j]] = Y; Tree tr(u, false); int z = -1; Search se(tr); if (tr.n <= 127) for (int a = 0; a < 2000 && z < 0; a++) z = se.run(p, q >= 16 ? -1 : q, 300 + 4 * tr.n + (a > 100 ? 3000 : 0), 1, a);
          if (z > 0) { ok++; string row = k == "B" ? "B " + to_string(p) + " " + u + " " + to_string(q >= 16 ? tr.N[tr.col[tr.last]] - 1 - se.f[tr.last] : q) : "T " + u.substr(1) + " " + to_string(q >= 16 ? tr.N[tr.col[tr.last]] - 1 - se.f[tr.last] : q) + " " + to_string(r); for (int x : se.f) row += " " + to_string(x); lock_guard<mutex> g(mu); out += row + "\n"; }
          else { (z ? un : no)++; lock_guard<mutex> g(mu); bad.insert(i); } } } });
  for (auto &t : th) t.join(); fprintf(stderr, "%c for %c: rows with %c %ld, variants found %ld, none %ld, undecided %ld, rows that fail %zu\n", Y, X, X, (long)rows, (long)ok, (long)no, (long)un, bad.size());
  if (c > 4) { ofstream(v[4]) << out; ofstream b(string(v[4]) + ".bad"); for (size_t i : bad) b << L[i] << "\n"; } }
