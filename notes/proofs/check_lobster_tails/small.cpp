// Part (c): makes the labellings.  small n1 n2 QMAX n3 OPENFILE [DONEFILE] > out     (pairs of DONEFILE are taken as made and not printed again)
// n1..n2: every pair p <= 2, q >= 4 not excluded (q <= QMAX from n3 on); then the pairs "word p q" of OPENFILE. First the joining rule on labellings already
// made, then a search by growing sum. One line per pair: word p q places. (read.cpp tests them; nothing here is trusted.)
#include "tail.h"
typedef unsigned long long U; static unordered_map<string,string> tab;
static string key(const string& w, int p, int q) { return w + " " + to_string(p) + " " + to_string(q); }
static bool get(const string& w, int p, int q, V& f) { // p <= 2, q >= 4, either way round
  Lob T(w); if (T.n <= 13 || (p <= 2 && q >= 4)) { auto it = tab.find(key(w, p, q)); if (it == tab.end()) return false; f.assign(it->second.begin(), it->second.end()); return true; }
  if (q > 2 || p < 4) return false;
  string r(w.rbegin(), w.rend()); auto it = tab.find(key(r, q, p)); if (it == tab.end()) return false; Lob R(r); f.assign(T.n, 0);
  for (int v = 0; v < T.n; v++) f[v] = it->second[R.first[T.L - 1 - T.step[v]] + v - T.first[T.step[v]]]; return true; }
static bool join(const Lob& W, int p, int q, V& f) {
  for (int k = W.L - 1; k > 0; k--) { string x = W.w.substr(0, k), y = W.w.substr(k); if (count(x) < 6 || count(y) < 6) continue; Lob X(x); int P = X.G() , s = q - X.size[(W.L - 1) & 1]; if (s < 0) continue;
    for (int d = 0; d < P; d++) { V a, b; if (!get(x, p, P - 1 - d, a) || !get(y, d, s, b)) continue; f = a; Lob Y(y); for (int v = 0; v < Y.n; v++) f.push_back(b[v] + X.size[(Y.side[v] + k) & 1]); return true; } } return false; }
struct Grow { const Lob& T; mt19937& r; int n; V f; U occ[2]; vector<char> use; vector<V> nb; long left; int depth, miss;
  Grow(const Lob& t, mt19937& g) : T(t), r(g), n(t.n), nb(t.n) { for (auto& e : T.edge) nb[e.first].push_back(e.second), nb[e.second].push_back(e.first); }
  bool put(int v, int x, int t, V& un) { int s = T.side[v]; if (x < 0 || x >= T.size[s] || (occ[s] >> x & 1)) return false; f[v] = x; occ[s] |= 1ull << x; miss--; un.push_back(-1 - v);
    for (int u : nb[v]) if (f[u] >= 0) { int z = f[u] + x; if (z < t || use[z]) return false; use[z] = 1; un.push_back(z); } return true; }
  void undo(V& un) { for (; !un.empty(); un.pop_back()) { int e = un.back(); if (e >= 0) use[e] = 0; else { int v = -1 - e; occ[T.side[v]] &= ~(1ull << f[v]); f[v] = -1; miss++; } } }
  bool go(int t) { while (t < n - 1 && use[t]) t++; if (t == n - 1) return !miss; if (!left--) { left = 0; return false; }
    int A = __builtin_ctzll(~occ[0]), B = __builtin_ctzll(~occ[1]); if ((A < T.size[0] && A + T.size[1] - 1 < t) || (B < T.size[1] && B + T.size[0] - 1 < t)) return false;
    struct O { int k, v, x, u, y; }; vector<O> o;
    for (auto& e : T.edge) { int a = e.first, b = e.second; if (T.side[a]) swap(a, b); if (f[a] >= 0 && f[b] >= 0) continue;
      if (f[a] >= 0) o.push_back({int(r() % 100), b, t - f[a], -1, 0}); else if (f[b] >= 0) o.push_back({int(r() % 100), a, t - f[b], -1, 0});
      else { bool near = false; for (int c : {a, b}) for (int u : nb[c]) { if (f[u] >= 0) near = true; for (int g : nb[u]) if (f[g] >= 0) near = true; }
        for (int x = A; x < T.size[0] && x <= A + depth && t - x >= B; x++) if (t - x <= B + depth) o.push_back({int(r() % 100) + (near ? 50 : 140), a, x, b, t - x}); } }
    sort(o.begin(), o.end(), [](const O& a, const O& b) { return a.k < b.k; }); int tried = 0; V un;
    for (auto& c : o) { if (put(c.v, c.x, t, un) && (c.u < 0 || put(c.u, c.y, t, un)) && use[t] && (tried++, go(t + 1))) return true; undo(un); if (!left || tried >= 12) return false; } return false; }
  bool run(int p, int q, int rounds) { for (int i = 0; i < rounds; i++) { f.assign(n, -1); occ[0] = occ[1] = 0; use.assign(2 * n, 0); miss = n; depth = 8 + r() % 8; left = 300L << min(i / 40, 12); V un; if (put(T.begin(), p, 0, un) && put(T.end(), q, 0, un) && go(0)) return true; } return false; } };
// all pairs of all words of 6 to 13 nodes that begin a tail word (and, turned round, that end one)
static void pieces() { set<string> S; for (int n = 19; n <= 32; n++) for (auto& w : tails(n)) for (int k = 1; k < (int)w.size(); k++) { string x = w.substr(0, k); int m = count(x); if (m >= 6 && m <= 13) { S.insert(x); reverse(x.begin(), x.end()); S.insert(x); } }
  for (auto& w : S) { Lob T(w); All A(T); A.go(0); for (auto& m : A.met) tab[key(w, m.first.first, m.first.second)] = string(m.second.begin(), m.second.end()); } }
struct Job { string w; int p, q; };
static void work(const vector<Job>& J, const char* name, bool keep) { atomic<size_t> nx{0}; atomic<long> jo{0}, se{0}, op{0}; mutex mu; vector<thread> th; vector<pair<string,string>> made;
  for (unsigned h = 0; h < max(1u, thread::hardware_concurrency()); h++) th.emplace_back([&, h] { mt19937 g(1000 * J.size() + h); for (size_t k; (k = nx++) < J.size();) { auto& j = J[k]; Lob T(j.w); V f; bool ok = false;
      if (join(T, j.p, j.q, f)) { ok = true; jo++; } else { Grow G(T, g); if (G.run(j.p, j.q, 700)) { f = G.f; ok = true; se++; } }
      lock_guard<mutex> l(mu); if (!ok) { op++; fprintf(stderr, "OPEN %s %d %d\n", j.w.c_str(), j.p, j.q); continue; } if (!holds(T, f, j.p, j.q)) { fprintf(stderr, "BAD %s\n", j.w.c_str()); exit(1); }
      printf("%s %d %d", j.w.c_str(), j.p, j.q); for (int x : f) printf(" %d", x); puts(""); if (keep) made.push_back({key(j.w, j.p, j.q), string(f.begin(), f.end())}); } });
  for (auto& x : th) x.join(); for (auto& m : made) tab[m.first] = m.second; fprintf(stderr, "%s: pairs %zu joined %ld searched %ld open %ld\n", name, J.size(), (long)jo, (long)se, (long)op); }
int main(int c, char** a) { int n1 = atoi(a[1]), n2 = atoi(a[2]), Q = atoi(a[3]), n3 = atoi(a[4]); pieces();
  if (c > 6) { ifstream old(a[6]); string s; while (getline(old, s)) { istringstream is(s); string w; int p, q; is >> w >> p >> q; V f; for (int x; is >> x;) f.push_back(x); if (holds(Lob(w), f, p, q)) tab[key(w, p, q)] = string(f.begin(), f.end()); } }
  for (int n = n1; n <= n2; n++) { vector<Job> J; for (auto& w : tails(n)) { Lob T(w); for (int p = 0; p <= 2; p++) for (int q = 4; q < T.G() && (n < n3 || q <= Q); q++) if (!excluded(T, p, q) && !tab.count(key(w, p, q))) J.push_back({w, p, q}); } work(J, to_string(n).c_str(), true); }
  ifstream in(a[5]); vector<Job> J; Job j; while (in >> j.w >> j.p >> j.q) J.push_back(j); work(J, "list", false); return 0; }
