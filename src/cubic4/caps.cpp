#include "solve4.h"
// ./caps < words > T rows for every q below 16
int main() { vector<string> W; string x; while (cin >> x) W.push_back(x); atomic<size_t> nx{0}; mutex mu; vector<thread> th; atomic<long> y{0};
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { string w = W[i], out; Tree u(w, true); if (u.n > 127) continue; Search su(u); for (int q = 0; q < 16; q++) { int z = -1; for (int r = 0; r < 30 && z < 0; r++) z = su.run(-1, q, 300 + 4 * u.n, 1, r); if (z > 0) { y++; out += "T " + w + " " + to_string(q) + " " + to_string(su.f[0]); for (int v : su.f) out += " " + to_string(v); out += "\n"; } } lock_guard<mutex> l(mu); fputs(out.c_str(), stdout); } });
  for (auto &t : th) t.join(); fprintf(stderr, "words %zu rows %ld\n", W.size(), (long)y); }
