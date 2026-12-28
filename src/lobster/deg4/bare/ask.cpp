// ./ask < "word p q" lines > rows : one block of the word from place p to place q (../moves/se128.h; searched backwards, many short
// restarts; env TRIES, default 6000).  q = -1: any place.  A line not found is reported on stderr as "none" (complete search) or "undecided".
#include "../moves/se128.h"
int main() { int tries = getenv("TRIES") ? atoi(getenv("TRIES")) : 6000; vector<array<string,3>> A; string w, p, q; while (cin >> w >> p >> q) A.push_back({w, p, q}); vector<string> row(A.size()); vector<int> res(A.size()); atomic<size_t> nx{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { int p = stoi(A[i][1]), q = stoi(A[i][2]); string rw(A[i][0].rbegin(), A[i][0].rend()); Se s(rw); int z = -1; if (s.n > 126) { res[i] = -1; continue; }
        if (q >= s.N[0]) { res[i] = 0; continue; }   // q = -1: the word may end on any place
        for (int k = -1; k < tries; k++) { z = s.run(q, p, k < 0 ? 6000 : 200 + 10L * s.n, 1, k + 1); if (z >= 0) break; }
        res[i] = z; if (z > 0) { row[i] = "B " + to_string(q < 0 ? s.f[0] : q) + " " + rw + " " + to_string(p) + " 1"; for (int x : s.f) row[i] += " " + to_string(x); } } });
  for (auto &x : th) x.join(); for (size_t i = 0; i < A.size(); i++) if (res[i] > 0) puts(row[i].c_str()); else fprintf(stderr, "%s %s %s %s\n", res[i] ? "undecided" : "none", A[i][0].c_str(), A[i][1].c_str(), A[i][2].c_str()); }
