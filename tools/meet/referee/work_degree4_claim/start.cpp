// ./start N LIMIT : for every capped word of at most N nodes and p = 0..4 an alpha-labelling with the last spine node p from the outer end of its side (label p, it on the low side).
// Prints rows in the format of rows.py: T S word p 1 labels...   and on stderr counts of none / undecided.
#include <bits/stdc++.h>
#include <atomic>
#include <mutex>
#include <thread>
using namespace std; typedef unsigned long long U;
static const vector<int> C[15] = {{0,0},{0,1},{0,2},{0,3},{1,1},{1,2},{1,3},{2,2},{2,3},{3,3},{1},{2},{3},{0},{}};
struct Se { vector<vector<int>> a; vector<int> col, f, at; int n = 0, last = 0, K = 0; U left = 0; long nd = 0, lim = 0;
  int nw(int u) { a.push_back({}); if (u >= 0) a[u].push_back(n), a[n].push_back(u); col.push_back(u < 0 ? 0 : 1 - col[u]); return n++; }
  Se(const string &w) { last = nw(-1); for (char c : w) { int l = c <= '9' ? c - '0' : c - 'a' + 10; last = nw(last); for (int k : C[l]) { int h = nw(last); while (k--) nw(h); } } if (col[last]) for (int &c : col) c = 1 - c; K = count(col.begin(), col.end(), 0); }
  bool set(int v, int x) { if ((col[v] == 0) != (x < K)) return false; U m = 0; for (int u : a[v]) if (f[u] >= 0) { U b = 1ull << abs(f[u] - x); if (!(left & b) || (m & b)) return false; m |= b; } f[v] = x; at[x] = v; left &= ~m; return true; }
  void un(int v, U old) { at[f[v]] = -1; f[v] = -1; left = old; }
  bool two(int w, int z) { bool leaf = false; for (int v : a[w]) if (f[v] < 0) { if (a[v].size() == 1) { if (leaf) continue; leaf = true; } U o = left; if (set(v, z)) { if (rec()) return true; un(v, o); if (nd > lim) return false; } } return false; }
  bool rec() { if (!left) return true; if (++nd > lim) return false; int d = 63 - __builtin_clzll(left); for (int x = max(0, K - d); x < K && x + d < n; x++) { int p = at[x], q = at[x+d]; if (p >= 0 && q >= 0) continue; if (p >= 0) { if (two(p, x + d)) return true; } else if (q >= 0) { if (two(q, x)) return true; } else for (int w = 0; w < n; w++) if (f[w] < 0) { U o = left; if (set(w, x)) { if (two(w, x + d)) return true; un(w, o); } if (nd > lim) return false; } if (nd > lim) return false; } return false; }
  int run(int p, long L) { if (p >= K) return 0; lim = L; nd = 0; f.assign(n, -1); at.assign(n, -1); left = (1ull << n) - 2; if (!set(last, p)) return 0; return rec() ? 1 : nd > lim ? -1 : 0; } };
int main(int c, char **v) { int N = atoi(v[1]); long L = atol(v[2]); vector<string> W; function<void(string, int)> go = [&](string w, int n) { if (!w.empty()) W.push_back(w); for (int l = 0; l < 15; l++) { int m = n + 1; for (int k : C[l]) m += k + 1; if (m <= N) go(w + "0123456789abcde"[l], m); } }; go("", 1);
  if (c > 3) { W.clear(); ifstream f(v[3]); string s; while (f >> s) W.push_back(s); }
  atomic<size_t> nx{0}; atomic<long> y{0}, no{0}, un{0}; mutex mu; vector<thread> th; for (unsigned t = 0; t < thread::hardware_concurrency(); t++) th.emplace_back([&] { size_t i; string out; while ((i = nx++) < W.size()) { Se s(W[i]); for (int p = 0; p < 5; p++) { int r = s.run(p, L); (r > 0 ? y : r ? un : no)++; if (r > 0) { out += "T S " + W[i] + " " + to_string(p) + " 1"; for (int x : s.f) out += " " + to_string(x); out += "\n"; } } } lock_guard<mutex> g(mu); fputs(out.c_str(), stdout); }); for (auto &t : th) t.join(); fprintf(stderr, "words %zu: found %ld, none %ld, undecided %ld\n", W.size(), (long)y, (long)no, (long)un); }
