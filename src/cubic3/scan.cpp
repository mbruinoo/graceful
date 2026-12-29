// ./scan NODES COUNT LETTERS [seed] : random words of exactly NODES nodes (tree = cap + word + e) searched directly.
// Each gets up to 4000 short restarts.  Prints the unresolved ones.
#include "solve.h"
int main(int c, char **v) { int n = atoi(v[1]), K = atoi(v[2]); string al = v[3]; mt19937 g(c > 4 ? atoi(v[4]) : 1); vector<string> W;
  while ((int)W.size() < K) { string w; int m = 2; while (m < n) { char ch = al[g() % al.size()]; w += ch; m += WT[lid(ch)]; } if (m == n && !parityword(w + 'e')) W.push_back(w + 'e'); }
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { Tree t(W[i], true); Search s(t); int z = -1; for (int r = 0; r < 4000 && z < 0; r++) z = s.run(-1, -1, 200 + 10L * t.n, 1, r); if (z > 0) assert(valid(t, s.f)); (z > 0 ? y : z ? un : no)++; if (z <= 0) { lock_guard<mutex> l(mu); printf("%s %s\n", z ? "undecided" : "NONE", W[i].c_str()); } } });
  for (auto &x : th) x.join(); printf("nodes %d letters %s: words %d, labelled %ld, none %ld, undecided %ld\n", n, al.c_str(), K, (long)y, (long)no, (long)un); }
