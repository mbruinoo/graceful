// ./rows L Q LETTERS [MUST] > rows : blocks and cap blocks for every word of 1..L letters (with a letter of MUST) and places below Q.
//   B p w q numbers   (first spine node has number p, last one q below the top of its colour)
//   T w q r numbers   (cap + w; last spine node on place q; r = the cap's own number)
#include "solve.h"
int main(int c, char **v) { int L = atoi(v[1]), Q = atoi(v[2]); string al = v[3]; vector<string> W; function<void(string)> go = [&](string w) { if (!w.empty() && (c <= 4 || w.find_first_of(v[4]) != string::npos)) W.push_back(w); if ((int)w.size() < L) for (char ch : al) go(w + ch); }; go("");
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < W.size()) { const string &w = W[i]; string out; auto put = [&](const string &head, Search &s) { out += head; for (int x : s.f) out += " " + to_string(x); out += "\n"; };
      Tree t(w, false); Search s(t); bool rev = string(w.rbegin(), w.rend()) < w;
      if (!rev) { bool pal = string(w.rbegin(), w.rend()) == w; for (int p = 0; p < Q; p++) for (int q = pal ? p : 0; q < Q; q++) { int z = -1; for (int r = 0; r < 40 && z < 0; r++) z = s.run(p, q, 300, 1, r); (z > 0 ? y : z ? un : no)++; if (z > 0) { assert(valid(t, s.f)); put("B " + to_string(p) + " " + w + " " + to_string(q), s); } } }
      Tree u(w, true); Search su(u); for (int q = 0; q < Q; q++) { int z = -1; for (int r = 0; r < 40 && z < 0; r++) z = su.run(-1, q, 300, 1, r); (z > 0 ? y : z ? un : no)++; if (z > 0) put("T " + w + " " + to_string(q) + " " + to_string(su.f[0]), su); }
      lock_guard<mutex> l(mu); fputs(out.c_str(), stdout); } });
  for (auto &x : th) x.join(); fprintf(stderr, "words %zu: found %ld, none %ld, undecided %ld\n", W.size(), (long)y, (long)no, (long)un); }
