// ./astb < "word q" lines > rows : the same first stretches as ./ast, searched from the other end: a block of reverse(e+word)
// whose first node has number q and whose last node (the cap) is free.  Rows "B q reverse(e+word) z 1 numbers"; toT.py turns
// them into "T S word q".  Many short restarts (env TRIES).  Lines not found: stderr-free, only totals.
#include "se128.h"
int main() { int tries = getenv("TRIES") ? atoi(getenv("TRIES")) : 300; vector<pair<string,int>> A; string w; int q; while (cin >> w >> q) A.push_back({w, q});
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { string r = "e" + A[i].first; reverse(r.begin(), r.end()); Se s(r); if (s.n > 126 || A[i].second >= s.N[0]) { no++; continue; } int z = -1;
      for (int k = 0; k < tries; k++) { z = s.run(A[i].second, -1, k ? 200 + 10L * s.n : 6000, 1, k); if (z >= 0) break; }
      (z > 0 ? y : z ? un : no)++; if (z > 0) { string o = "B " + to_string(A[i].second) + " " + r + " " + to_string(s.N[s.col[s.last]] - 1 - s.f[s.last]) + " 1"; for (int x : s.f) o += " " + to_string(x); lock_guard<mutex> g(mu); puts(o.c_str()); } } });
  for (auto &x : th) x.join(); fprintf(stderr, "asked %zu: found %ld, none %ld, undecided %ld\n", A.size(), (long)y, (long)no, (long)un); }
