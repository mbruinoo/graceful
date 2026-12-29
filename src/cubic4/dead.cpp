#include "table4.h"
// ./dead ALPHABET rows... : places reached after each beginning of 1..3 letters: how many beginnings have 0, <4, >=4
int main(int c, char **v) { string al = v[1]; initT(); for (int i = 2; i < c; i++) { ifstream f(v[i]); string L; while (getline(f, L)) addRow(L, al); }
  long h[4][3] = {}; map<char,int> d2;
  function<void(S&, string)> go = [&](S &s, string w) { for (char ch : al) { S t; unsigned m = step(s, lid(ch), t); int n = __builtin_popcount(m); string u = w + ch; h[u.size()][n == 0 ? 0 : n < 4 ? 1 : 2]++; if (n < 4 && getenv("LIST")) fprintf(stderr, "%s\n", u.c_str()); if (u.size() == 2 && n == 0) d2[u[1]]++; if (u.size() < 3) go(t, u); } };
  S s = start(); go(s, "");
  for (int l = 1; l <= 3; l++) printf("len %d: none %ld, 1-3 places %ld, >=4 %ld\n", l, h[l][0], h[l][1], h[l][2]);
  printf("second letter of dead 2-letter beginnings:"); for (auto &[a, b] : d2) printf(" %c:%d", a, b); puts(""); }
