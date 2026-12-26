// Part (c), the reading: every line "word p q places" is tested from the definition, then the lines are held against the list of what is needed.
//   read n1 n2 QMAX n3 LIST file        needed: as in small.cpp
#include "tail.h"
int main(int, char** a) { ifstream in(a[6]); string s; unordered_set<string> have; long N = 0, bad = 0, twice = 0; map<int,long> size;
  while (getline(in, s)) { istringstream is(s); string w; int p, q; is >> w >> p >> q; V f; for (int x; is >> x;) f.push_back(x); Lob T(w); N++; if (!holds(T, f, p, q)) { bad++; continue; } size[T.n]++; if (!have.insert(w + " " + to_string(p) + " " + to_string(q)).second) twice++; }
  long need = 0, miss = 0, ex = 0; int Q = atoi(a[3]), n3 = atoi(a[4]); auto want = [&](const string& w, int p, int q) { need++; if (!have.count(w + " " + to_string(p) + " " + to_string(q))) { if (miss++ < 20) printf("missing %s %d %d\n", w.c_str(), p, q); } };
  for (int n = atoi(a[1]); n <= atoi(a[2]); n++) for (auto& w : tails(n)) { Lob T(w); for (int p = 0; p <= 2; p++) for (int q = 4; q < T.G() && (n < n3 || q <= Q); q++) if (excluded(T, p, q)) ex++; else want(w, p, q); }
  long before = need; ifstream li(a[5]); string w; int p, q; while (li >> w >> p >> q) want(w, p, q);
  printf("lines %ld, not a labelling %ld, twice %ld; needed %ld (%ld of them from the list; excluded %ld), missing %ld\n", N, bad, twice, need, need - before, ex, miss); }
