// ./starts MAXLEN MAXQ [prefix...] > rows (words = a prefix and up to MAXLEN more letters) : a start block (cap first) for EVERY word of 1..MAXLEN letters and every exit place 0..MAXQ-1
// that the search finds.  Rows "T S word q 1 cap numbers".  stderr: totals.
#include "../moves/se128.h"
int main(int c, char **v) { int L = atoi(v[1]), Q = atoi(v[2]); int tries = getenv("TRIES") ? atoi(getenv("TRIES")) : 20; vector<string> A; vector<string> R; for (int i = 3; i < c; i++) R.push_back(v[i]); if (R.empty()) R.push_back("");
  for (auto &r : R) { function<void(string)> go = [&](string w) { if (!w.empty()) A.push_back(w); if (w.size() < r.size() + L) for (int l = 0; l < 15; l++) go(w + LT[l]); }; go(r); }
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { Se s("e" + A[i]); string out; for (int q = 0; q < Q; q++) { int z = -1; for (int k = 0; k < tries; k++) { z = s.run(-1, q, k ? 300 + 10L * s.n : 3000, 1, k); if (z >= 0) break; } (z > 0 ? y : z ? un : no)++; if (z > 0) { out += "T S " + A[i] + " " + to_string(q) + " 1"; for (int x : s.f) out += " " + to_string(x); out += "\n"; } } lock_guard<mutex> g(mu); fputs(out.c_str(), stdout); } });
  for (auto &x : th) x.join(); fprintf(stderr, "starts: found %ld, none %ld, undecided %ld\n", (long)y, (long)no, (long)un); }
