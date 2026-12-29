// ./rows4 Q < words > rows : for every word a B row for every p, q below Q and a T row (cap + word) for every q.
#include "solve4.h"
int main(int c, char **v) { int Q = atoi(v[1]); vector<string> W; string x; while (cin >> x) W.push_back(x);
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { const string &w = W[i]; string out; auto put = [&](const string &head, Search &s) { out += head; for (int x : s.f) out += " " + to_string(x); out += "\n"; };
      string rw(w.rbegin(), w.rend()); Tree t(w, false); if (t.n > 127) continue; Search s(t);
      if (!(rw < w)) for (int p = 0; p < Q; p++) for (int q = rw == w ? p : 0; q < Q; q++) { int z = -1; for (int r = 0; r < 30 && z < 0; r++) z = s.run(p, q, 300 + 4 * t.n, 1, r); (z > 0 ? y : z ? un : no)++; if (z > 0) put("B " + to_string(p) + " " + w + " " + to_string(q), s); }
      Tree u(w, true); if (u.n <= 127) { Search su(u); for (int q = 0; q < Q; q++) { int z = -1; for (int r = 0; r < 30 && z < 0; r++) z = su.run(-1, q, 300 + 4 * u.n, 1, r); (z > 0 ? y : z ? un : no)++; if (z > 0) put("T " + w + " " + to_string(q) + " " + to_string(su.f[0]), su); } }
      lock_guard<mutex> l(mu); fputs(out.c_str(), stdout); } });
  for (auto &x : th) x.join(); fprintf(stderr, "words %zu: found %ld, none %ld, undecided %ld\n", W.size(), (long)y, (long)no, (long)un); }
