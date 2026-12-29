// ./whole < words (w = v e) > rows : a labelling of the whole tree cap + w, as a row "T w q r numbers".
// stderr: "NONE w" (complete search) or "undecided w".
#include "solve.h"
int main() { vector<string> W; string w; while (cin >> w) W.push_back(w); atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { Tree t(W[i], true); Search s(t); int z = -1; if (t.n <= 127) for (int r = 0; r < 20000 && z < 0; r++) z = s.run(-1, -1, 200 + 10L * t.n, 1, r); (z > 0 ? y : z ? un : no)++; lock_guard<mutex> l(mu);
        if (z > 0) { assert(valid(t, s.f)); string out = "T " + W[i] + " " + to_string(t.N[t.col[t.last]] - 1 - s.f[t.last]) + " " + to_string(s.f[0]); for (int x : s.f) out += " " + to_string(x); puts(out.c_str()); } else fprintf(stderr, "%s %s\n", z ? "undecided" : "NONE", W[i].c_str()); } });
  for (auto &x : th) x.join(); fprintf(stderr, "whole: %zu asked, %ld found, %ld none, %ld undecided\n", W.size(), (long)y, (long)no, (long)un); }
