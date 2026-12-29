// ./cmp N LEN : N random requests with k, both searches, same time budget roughly
#include "ls.h"
int main(int c, char **v) { int N = atoi(v[1]), L = atoi(v[2]); string al = "eabcdfghijk"; mt19937 r(5); vector<tuple<string,int,int>> R;
  for (int i = 0; i < N; i++) { string w; do { w = ""; int l = 2 + r() % (L - 1); while ((int)w.size() < l) w += al[r() % 11]; } while (w.find('k') == string::npos); R.push_back({w, (int)(r() % 9), (int)(r() % 9)}); }
  auto now = [] { return chrono::steady_clock::now(); };
  auto a = now(); vector<int> d(N); int y = 0, no = 0, un = 0; for (int i = 0; i < N; i++) { auto [w, p, q] = R[i]; Tree t(w, false); Search s(t); int z = -1; for (int k = 0; k < 40 && z < 0; k++) z = s.run(p, q, 300, 1, k); d[i] = z; (z > 0 ? y : z ? un : no)++; }
  printf("dfs 40x300: found %d none %d undecided %d, %.1fs\n", y, no, un, chrono::duration<double>(now() - a).count());
  for (long it : {300L, 3000L, 30000L}) { a = now(); int f = 0, extra = 0, lost = 0, n = 0; for (int i = 0; i < N; i++) { if (d[i] == 0) continue; auto [w, p, q] = R[i]; Tree t(w, false); LS s(t, i + 1); int z = s.run(p, q, it); n++; if (z > 0) { assert(valid(t, s.f)); f++; if (d[i] < 0) extra++; } else if (d[i] > 0) lost++; }
    printf("local %ld: found %d of %d (%d beyond dfs, %d missed that dfs had), %.1fs\n", it, f, n, extra, lost, chrono::duration<double>(now() - a).count()); } }
