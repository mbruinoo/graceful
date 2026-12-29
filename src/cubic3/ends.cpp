// ./ends L P LETTERS > rows : closing stretches: for every word u of at most L letters and every place p < P, one block of
// u e from p that may end anywhere (row B p ue q numbers).
#include "solve.h"
int main(int c, char **v) { int L = atoi(v[1]), P = atoi(v[2]); string al = v[3]; vector<string> W; function<void(string)> go = [&](string w) { W.push_back(w + "e"); if ((int)w.size() < L) for (char ch : al) go(w + ch); }; go("");
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { const string &w = W[i]; string out; Tree t(w, false); Search s(t);
      for (int p = 0; p < P; p++) { int z = -1; for (int r = 0; r < 60 && z < 0; r++) z = s.run(p, -1, 100 + 8L * t.n, 1, r); (z > 0 ? y : z ? un : no)++; if (z > 0) { out += "B " + to_string(p) + " " + w + " " + to_string(t.N[t.col[t.last]] - 1 - s.f[t.last]); for (int x : s.f) out += " " + to_string(x); out += "\n"; } }
      lock_guard<mutex> l(mu); fputs(out.c_str(), stdout); } });
  for (auto &x : th) x.join(); fprintf(stderr, "ends %zu words: found %ld, none %ld, undecided %ld\n", W.size(), (long)y, (long)no, (long)un); }
