#include "solve4.h"
// ./exc groups < words : every variant of each word (cap + word) has a labelling (whole tree, searched directly)
int main(int c, char **v) { vector<string> G(128); { ifstream f(v[1]); string x, m; while (f >> x >> m) G[x[0]] = m; } string w; long n = 0, bad = 0;
  while (cin >> w) { vector<int> at; long nv = 1; for (size_t j = 0; j < w.size(); j++) if (!G[(int)w[j]].empty()) at.push_back(j), nv *= G[(int)w[j]].size() + 1;
    for (long m = 0; m < nv; m++) { string u = w; long x = m; for (int j : at) { const string &g = G[(int)w[j]]; int d = x % (g.size() + 1); x /= g.size() + 1; if (d) u[j] = g[d - 1]; }
      Tree t(u, true); Search s(t); int z = -1; for (int r = 0; r < 100000 && z < 0 && t.n <= 127; r++) z = s.run(-1, -1, 200 + 10L * t.n, 1, r); n++; if (z != 1 || !valid(t, s.f)) bad++, fprintf(stderr, "%s %d\n", u.c_str(), z); } }
  printf("exception variants %ld, without labelling %ld\n", n, bad); }
