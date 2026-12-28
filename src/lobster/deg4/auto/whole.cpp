// ./whole < words > rows : an alpha-labelling of the whole tree of each word (cap first), as a row "T S word q 1 cap numbers"
// (search of ../moves/se128.h, random restarts; env TRIES).  Lines not found are reported on stderr ("none" = complete search).
#include "../moves/se128.h"
int main() { int tries = getenv("TRIES") ? atoi(getenv("TRIES")) : 2000; vector<string> A; string w; while (cin >> w) A.push_back(w); vector<string> row(A.size()); vector<int> res(A.size()); atomic<size_t> nx{0}; vector<thread> th;
  mutex mu; for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { Se s("e" + A[i]); if (s.n > 126) { res[i] = -1; continue; } int z = -1;
        for (int k = 0; k < tries; k++) { z = s.run(-1, -1, k == 0 ? 20000 : 300 + 20L * s.n, 1, k); if (z >= 0) break; }
        res[i] = z; if (z > 0) { row[i] = "T S " + A[i] + " " + to_string(s.N[s.col[s.last]] - 1 - s.f[s.last]) + " 1"; for (int x : s.f) row[i] += " " + to_string(x); lock_guard<mutex> g(mu); puts(row[i].c_str()); fflush(stdout); } } });
  for (auto &x : th) x.join(); for (size_t i = 0; i < A.size(); i++) if (res[i] <= 0) fprintf(stderr, "%s %s\n", res[i] ? "undecided" : "none", A[i].c_str()); }
