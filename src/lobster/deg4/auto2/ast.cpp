// ./ast < "word q" lines > rows : a first stretch (cap, then the word) ending on place q, as row "T S word q 1 numbers"
// (search of ../moves/se128.h, restarts; env TRIES).  stderr: totals.   Build: (cd auto2 && python3 ../moves/gen.py)
#include "se128.h"
int main() { int tries = getenv("TRIES") ? atoi(getenv("TRIES")) : 20; vector<pair<string,int>> A; string w; int q; while (cin >> w >> q) A.push_back({w, q});
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { Se s("e" + A[i].first); if (s.n > 126) { un++; continue; } int z = -1;
      for (int k = 0; k < tries; k++) { z = s.run(-1, A[i].second, k ? 300 + 10L * s.n : 3000, 1, k); if (z >= 0) break; }
      (z > 0 ? y : z ? un : no)++; if (z > 0) { string o = "T S " + A[i].first + " " + to_string(A[i].second) + " 1"; for (int x : s.f) o += " " + to_string(x); lock_guard<mutex> g(mu); puts(o.c_str()); } } });
  for (auto &x : th) x.join(); fprintf(stderr, "asked %zu: found %ld, none %ld, undecided %ld\n", A.size(), (long)y, (long)no, (long)un); }
