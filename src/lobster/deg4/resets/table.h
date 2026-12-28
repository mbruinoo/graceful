// The block table as tries, and one step along a word: the joins of ../tree.cpp (same code, same meaning).
// state after a word from entry place p = set of trie nodes; the returned mask = exit places q that have a block.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> S; static const char *LT = "0123456789abcde";
struct Nd { int ch[15]; unsigned out; Nd() { fill(ch, ch+15, -1); out = 0; } };
static vector<Nd> T; static int root[17], P = 0;
static int nw() { T.emplace_back(); return T.size() - 1; }
static int val(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static void put(int r, const string &w, int b) { for (char c : w) { int l = val(c); if (T[r].ch[l] < 0) { int x = nw(); T[r].ch[l] = x; } r = T[r].ch[l]; } T[r].out |= 1u << b; }
static const int HE[10][2] = {{13,13},{13,10},{13,11},{13,12},{10,10},{10,11},{10,12},{11,11},{11,12},{12,12}};
static int step(const S &old, int l, S &o) {
  o.clear(); int m = 0;
  for (int x : old) { int y = T[x].ch[l]; if (y >= 0) { o.push_back(y); m |= T[y].out; } }
  if (l < 10) for (int j = 0; j < 2; j++) {
    int k = 0; for (int x : old) { int y = T[x].ch[HE[l][j]]; if (y >= 0) k |= T[y].out; }
    if (k & 1) { int y = T[root[0]].ch[HE[l][1-j]]; if (y >= 0) { o.push_back(y); m |= T[y].out; } }
    if (HE[l][0] == HE[l][1]) break; }
  for (int p = 0; p < P; p++) if (m >> p & 1) o.push_back(root[p]);
  sort(o.begin(), o.end()); o.erase(unique(o.begin(), o.end()), o.end()); return m; }
static void merge_() { int n = T.size(); vector<int> to(n); map<vector<int>, int> m; vector<Nd> R;
  for (int i = n - 1; i >= 0; i--) { vector<int> k(16); for (int l = 0; l < 15; l++) k[l] = T[i].ch[l] < 0 ? -1 : to[T[i].ch[l]]; k[15] = T[i].out;
    auto r = m.emplace(k, (int)R.size()); if (r.second) { Nd x; copy(k.begin(), k.begin() + 15, x.ch); x.out = k[15]; R.push_back(x); } to[i] = r.first->second; }
  T.swap(R); for (int p = 0; p < 17; p++) root[p] = to[root[p]]; }
static long load(const vector<string> &files) {          // B rows, read forwards and backwards; T rows (with the cap) go to root[16]
  for (int p = 0; p < 17; p++) root[p] = nw(); long nr = 0;
  for (auto &fn : files) { FILE *f = fopen(fn.c_str(), "r"); if (!f) { perror(fn.c_str()); exit(1); } char *line = 0; size_t cap = 0;
    while (getline(&line, &cap, f) > 0) { char k[4], a[8], w[96]; int b, g = 0; if (sscanf(line, "%3s %7s %95s %d %d", k, a, w, &b, &g) < 5 || g != 1) continue; nr++;
      if (*k == 'T') { put(root[16], w, min(b, 30)); continue; }
      int p = atoi(a); string s(w); if (p <= 15) put(root[p], s, min(b, 30)), P = max(P, p + 1);
      if (b <= 15) { put(root[b], string(s.rbegin(), s.rend()), min(p, 30)); P = max(P, b + 1); } }
    fclose(f); free(line); }
  merge_(); return nr; }
