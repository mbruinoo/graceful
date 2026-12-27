// Forward closure of a table of blocks and capped trees over ALL words (15 letters).  Does not use the claim's induction or its frontier list.
// ./close rows.txt [alpha] [maxstates]     alpha: only tree rows with the gap are start rows.
// State = set of (source port, prefix of a row's word) still alive.  On a letter: advance; ports reached = targets of finished rows.
// Two-branch letter x = (g,h): if the word with only g at this site reaches port 0, the rest h may start a block with source 0 at the same site (shared node).
// Bare runs: rows e^m, p -> p, for 2p+1 <= m <= 4p (and m = 1 for p = 0), built in runs.py.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
struct Nd { int ch[15]; int out; Nd() { fill(ch, ch+15, -1); out = 0; } };
static vector<Nd> T; static int nw() { T.emplace_back(); return T.size() - 1; }
static int val(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static void put(int r, const string &w, int b) { for (char c : w) { int l = val(c); if (T[r].ch[l] < 0) { int x = nw(); T[r].ch[l] = x; } r = T[r].ch[l]; } T[r].out |= 1 << b; }
static const int HE[10][2] = {{13,13},{13,10},{13,11},{13,12},{10,10},{10,11},{10,12},{11,11},{11,12},{12,12}}; // branches with 0,1,2,3 leaves are the letters d,a,b,c
typedef vector<int> S; struct H { size_t operator()(const S &s) const { U h = 1469598103934665603ull; for (int x : s) { h ^= x; h *= 1099511628211ull; h ^= h >> 29; } return h; } };
static int root[10], P = 0;
// word class, kept in the state as its first entry -1-k: 0 empty, 1 "e", 2 "0", 3 "d", 4 = one of eb, 0b, da, dc followed by any number of e, 5 all others
static int cls(int k, int l) { if (k == 0) return l == 14 ? 1 : l == 0 ? 2 : l == 13 ? 3 : 5; if (k == 1 || k == 2) return l == 11 ? 4 : 5; if (k == 3) return l == 10 || l == 12 ? 4 : 5; return k == 4 && l == 14 ? 4 : 5; }
static int adv(const S &s, int l, S &o) { int m = 0; for (int x : s) { int y = T[x].ch[l]; if (y >= 0) { o.push_back(y); m |= T[y].out; } } return m; }
static int step(const S &s, int l, S &o, bool share = true) { o.clear(); int m = adv(s, l, o);
  if (l < 10 && share) for (int j = 0; j < 2; j++) { S t; if (adv(s, HE[l][j], t) & 1) { int y = T[root[0]].ch[HE[l][1-j]]; if (y >= 0) { o.push_back(y); m |= T[y].out; } } }
  for (int p = 0; p < P; p++) if (m >> p & 1) o.push_back(root[p]);
  sort(o.begin(), o.end()); o.erase(unique(o.begin(), o.end()), o.end()); return m; }
// merge prefixes with the same future (children have larger numbers than parents, so go backwards)
static void merge(int &st) { int n = T.size(); vector<int> to(n); map<vector<int>, int> m; vector<Nd> R; for (int i = n - 1; i >= 0; i--) { vector<int> k(16); for (int l = 0; l < 15; l++) k[l] = T[i].ch[l] < 0 ? -1 : to[T[i].ch[l]]; k[15] = T[i].out; auto r = m.emplace(k, (int)R.size()); if (r.second) { Nd x; copy(k.begin(), k.begin() + 15, x.ch); x.out = k[15]; R.push_back(x); } to[i] = r.first->second; } T.swap(R); for (int p = 0; p < 10; p++) root[p] = to[root[p]]; st = to[st]; }
int main(int c, char **v) { bool al = c > 2 && atoi(v[2]); size_t lim = c > 3 ? atoll(v[3]) : 20000000; for (int p = 0; p < 10; p++) root[p] = nw(); int st = nw(); ifstream f(v[1]); string L; long nr = 0;
  while (getline(f, L)) { istringstream t(L); string k, a, w; int b, g; t >> k >> a >> w >> b >> g; if (k == "B") { put(root[a[0]-'0'], w, b); string r(w.rbegin(), w.rend()); put(root[b], r, a[0]-'0'); P = max({P, a[0]-'0'+1, b+1}); nr++; } else if (!al || g) put(st, w, b), nr++; }
  for (int p = 0; p < P; p++) for (int m = p ? 2*p+1 : 1; m <= (p ? 4*p : 1); m++) put(root[p], string(m, 'e'), p);
  size_t raw = T.size(); merge(st);
  printf("%ld rows, ports 0..%d, %zu prefixes, %zu after merging\n", nr, P-1, raw, T.size());
  S s, o; for (int p = 0; p < P; p++) s.push_back(root[p]); step(s, 14, o); o.push_back(st); o.push_back(-1); sort(o.begin(), o.end());   // the cap is a bare first node; a first block needs no source condition
  unordered_map<S, int, H> id; vector<const S*> q; vector<int> up; vector<char> let; auto add = [&](const S &x, int u, int l) { auto r = id.emplace(x, (int)q.size()); if (r.second) { q.push_back(&r.first->first); up.push_back(u); let.push_back(l); } return r.second; };
  add(o, -1, 0); long n0 = 0, nn = 0, n4 = 0, un = 0; vector<string> no0, none, other; size_t i = 0;
  auto word = [&](int u, int l) { string w(1, "0123456789abcde"[l]); for (; up[u] >= 0; u = up[u]) w += "0123456789abcde"[(int)let[u]]; reverse(w.begin(), w.end()); return w; };
  for (; i < q.size() && q.size() < lim; i++) { if (i % 1000000 == 0 && i) fprintf(stderr, "%zu / %zu\n", i, q.size()); for (int l = 0; l < 15; l++) { S pure(q[i]->begin() + 1, q[i]->end()); int k = cls(-1 - (*q[i])[0], l), m = step(pure, l, o); o.insert(o.begin(), -1 - k); if (k == 4) { n4++; if ((m & 30) != 30) un++; } if (!(m & 1) && k != 4) other.push_back(word(i, l)); if (!(m & 1)) { n0++; if (no0.size() < 400) no0.push_back(word(i, l)); } if (!m) { nn++; if (none.size() < 400) none.push_back(word(i, l)); } add(o, i, l); } }
  printf("%s: %zu states, %zu done; steps without port 0: %ld; steps with no port at all: %ld\n", i == q.size() ? "CLOSED" : "STOPPED", q.size(), i, n0, nn);
  printf("steps to a word of the family d e^h: %ld, of these without all of ports 1,2,3,4: %ld; words outside the family without port 0: %zu:", n4, un, other.size()); for (size_t j = 0; j < other.size() && j < 3000; j++) printf(" %s", other[j].c_str()); puts("");
  printf("no port 0:"); for (auto &w : no0) printf(" %s", w.c_str()); printf("\nno port:"); for (auto &w : none) printf(" %s", w.c_str()); puts(""); }
