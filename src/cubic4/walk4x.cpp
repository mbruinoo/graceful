// (copy of ../cubic3 with 67 letters)
// ./walk LETTERS rows...  : every word v over LETTERS at once: v e must be spelled by rows joined by the ring step.
// The rows as tries, merged where the remaining continuations agree; states are followed smallest first and one is dropped
// if a kept one has a subset of its rows, no more nodes and the same (or a dead) parity walk (antichain).
// env N0: trees of at most N0 nodes are excused (settled by ./small N0; default 22).  Q0: joining places are 0..Q0-1.
// REF=file: refused words are written there.  MAXREF: stop after so many (default 100000).  MAXST: stop at so many states.
#include "table4.h"
struct Nn { unsigned end; int ch[NL]; };
static vector<Nn> D; static unordered_map<string,int> merged; static vector<char> more;
static int mini(int t) { Nn x; x.end = T[t].out; for (int l = 0; l < NL; l++) x.ch[l] = T[t].ch[l] < 0 ? -1 : mini(T[t].ch[l]); string key((char*)&x, sizeof x); auto it = merged.find(key); if (it != merged.end()) return it->second; int id = D.size(); D.push_back(x); merged.emplace(move(key), id); return id; }
static int Root[32], Troot;
struct Set { unsigned Q = 0; vector<int> I; };
static void stp(unsigned Q, const int *I, int n, int l, Set &o, vector<unsigned> &mk, unsigned &st) { o.Q = 0; o.I.clear(); ++st;
  auto go = [&](int x) { int c = D[x].ch[l]; if (c < 0) return; o.Q |= D[c].end; if (more[c] && mk[c] != st) { mk[c] = st; o.I.push_back(c); } };
  for (int i = 0; i < n; i++) go(I[i]); for (unsigned m = Q; m; m &= m - 1) go(Root[__builtin_ctz(m)]); }
// Parity words: (e x)^t e e with x = b or p and t + #p odd.  parity walk on v (w = v e): 0,1 expect x = e (t even, odd); 2,3 just read x, expect y = b; 4 never
static int nxt(int k, int l) { if (k < 2) return l == 0 ? 2 + k : 4; if (k < 4) return LT[l] == 'b' ? 1 - (k - 2) : LT[l] == 'p' ? k - 2 : 4; return 4; }
// The spine is taken to be a LONGEST path, so the branch at the j-th spine node from either end leaf reaches at most j steps
// from the spine.  H(l) = how far letter l reaches.  pos = min(4, letters read); need = letters still needed after this point.
static int H(int l) { if (!l) return 0; return 1 + BR[LB[l]].depth; }
struct St { uint8_t pos, need; unsigned Q; uint16_t n; uint8_t k; unsigned len; size_t off; unsigned long long s0, s1; int parent; char let; };
static vector<St> Z; static vector<int> pool; static vector<vector<int>> watch; static vector<int> emptyw;
static void sig(unsigned Q, const vector<int> &I, unsigned long long &a, unsigned long long &b) { a = b = 0; for (int x : I) { unsigned long long h = (x + 1) * 0x9E3779B97F4A7C15ull; a |= 1ull << (h >> 58); b |= 1ull << ((h >> 46) & 63); } for (unsigned m = Q; m; m &= m - 1) { int x = __builtin_ctz(m); a |= 1ull << x; b |= 1ull << (x + 32); } }
static bool covered(const Set &c, int k, int n, int pos, int need, vector<unsigned> &mk, unsigned &st) { unsigned long long a, b; sig(c.Q, c.I, a, b); ++st; for (int x : c.I) mk[x] = st;
  auto test = [&](int i) { const St &s = Z[i]; if (s.n < n || (s.k != k && s.k != 4) || s.pos < pos || s.need > need) return false; if ((s.s0 & ~a) || (s.s1 & ~b) || (s.Q & ~c.Q) || s.len > c.I.size()) return false; const int *p = pool.data() + s.off; for (unsigned j = 0; j < s.len; j++) if (mk[p[j]] != st) return false; return true; };
  for (int i : emptyw) if (test(i)) return true; for (unsigned m = c.Q; m; m &= m - 1) for (int i : watch[D.size() + __builtin_ctz(m)]) if (test(i)) return true; for (int x : c.I) for (int i : watch[x]) if (test(i)) return true; return false; }
static int add(const Set &c, int k, int n, int pos, int need, int parent, char let, bool covers = true) { St s; s.pos = pos; s.need = need; s.Q = c.Q; s.n = n; s.k = k; s.len = c.I.size(); s.off = pool.size(); sig(c.Q, c.I, s.s0, s.s1); s.parent = parent; s.let = let; pool.insert(pool.end(), c.I.begin(), c.I.end()); int id = Z.size(); Z.push_back(s);
  if (!covers) return id;          // a state that cannot close its word must not hide other states (their words are listed too)
  int best = -1; size_t bl = ~0ull; for (int x : c.I) if (watch[x].size() < bl) bl = watch[x].size(), best = x; for (unsigned m = c.Q; m; m &= m - 1) { int x = D.size() + __builtin_ctz(m); if (watch[x].size() < bl) bl = watch[x].size(), best = x; } if (best < 0) emptyw.push_back(id); else watch[best].push_back(id); return id; }
static string wordof(int i) { string w; while (Z[i].parent >= 0) w += Z[i].let, i = Z[i].parent; reverse(w.begin(), w.end()); return w; }
int main(int argc, char **argv) { string al = argv[1]; initT(); long nr = 0;
  for (int i = 2; i < argc; i++) { ifstream f(argv[i]); string L; while (getline(f, L)) { addRow(L, al); nr++; } }
  for (int p = 0; p < 32; p++) Root[p] = mini(root[p]); Troot = mini(troot); size_t tz = T.size(); vector<Nd>().swap(T); merged.clear(); unordered_map<string,int>().swap(merged);
  more.resize(D.size()); for (size_t i = 0; i < D.size(); i++) for (int l = 0; l < NL; l++) if (D[i].ch[l] >= 0) more[i] = 1;
  fprintf(stderr, "rows %ld, trie %zu, merged %zu\n", nr, tz, D.size());
  int N0 = getenv("N0") ? atoi(getenv("N0")) : 22; long maxref = getenv("MAXREF") ? atol(getenv("MAXREF")) : 100000, maxst = getenv("MAXST") ? atol(getenv("MAXST")) : 30000000; FILE *ref = getenv("REF") ? fopen(getenv("REF"), "w") : 0;
  unsigned J = (1u << Q0) - 1; const int NT = 4; vector<int> letters; for (char ch : al) letters.push_back(lid(ch));
  Set init; init.Q = 1; if (more[Troot]) init.I.push_back(Troot);
  watch.assign(D.size() + 32, {}); vector<unsigned> mk0(D.size()); unsigned st0 = 0; vector<vector<unsigned>> mk(NT, vector<unsigned>(D.size())); vector<unsigned> st(NT);
  priority_queue<pair<long,int>, vector<pair<long,int>>, greater<pair<long,int>>> pq; auto size = [&](int i) { return (long)(Z[i].len + __builtin_popcount(Z[i].Q)) * 64 + (N0 - Z[i].n); };
  int i0 = add(init, 0, 1, 0, 0, -1, 0); pq.push({size(i0), i0}); long done = 0, refused = 0; time_t t0 = time(0), tl = t0;
  struct Cand { Set c; int k, n, pos, need, parent; char let; };
  while (!pq.empty() && refused < maxref && (long)Z.size() < maxst) { vector<int> batch; while (!pq.empty() && batch.size() < NT * 256) batch.push_back(pq.top().second), pq.pop();
    vector<vector<Cand>> out(NT); vector<vector<int>> fails(NT); atomic<size_t> nx{0}; vector<thread> th;
    for (int t = 0; t < NT; t++) th.emplace_back([&, t] { Set o; size_t j; while ((j = nx++) < batch.size()) { int i = batch[j]; const St s = Z[i]; const int *I = pool.data() + s.off;
          stp(s.Q, I, s.len, 0, o, mk[t], st[t]); if (!o.Q && s.n + 1 > N0 && s.k != 3 && !s.need) fails[t].push_back(i);
          for (int l : letters) { if (H(l) > s.pos + 1) continue; int pos = min(4, s.pos + 1), need = max(max(0, (int)s.need - 1), max(0, H(l) - 1)); stp(s.Q, I, s.len, l, o, mk[t], st[t]); o.Q &= J; int k = nxt(s.k, l), n = min(N0, (int)s.n + WT[l]); if (!covered(o, k, n, pos, need, mk[t], st[t])) { Cand c; c.c = o; sort(c.c.I.begin(), c.c.I.end()); c.k = k; c.n = n; c.pos = pos; c.need = need; c.parent = i; c.let = LT[l]; out[t].push_back(move(c)); } } } });
    for (auto &x : th) x.join(); for (int t = 0; t < NT; t++) for (int i : fails[t]) { refused++; if (ref) fprintf(ref, "%se\n", wordof(i).c_str()); }
    done += batch.size();
    vector<Cand*> C; for (auto &v : out) for (auto &c : v) C.push_back(&c); stable_sort(C.begin(), C.end(), [](Cand *a, Cand *b) { return a->c.I.size() + __builtin_popcount(a->c.Q) < b->c.I.size() + __builtin_popcount(b->c.Q); });
    for (Cand *c : C) { if (covered(c->c, c->k, c->n, c->pos, c->need, mk0, st0)) continue; Set oe; stp(c->c.Q, c->c.I.data(), c->c.I.size(), 0, oe, mk0, st0); int id = add(c->c, c->k, c->n, c->pos, c->need, c->parent, c->let, !(!oe.Q && c->n + 1 > N0 && c->k != 3 && !c->need)); pq.push({size(id), id}); }
    if (time(0) - tl >= 60) { tl = time(0); fprintf(stderr, "%lds followed %ld stored %zu queue %zu pool %zu refused %ld\n", (long)(tl - t0), done, Z.size(), pq.size(), pool.size(), refused); } }
  printf("letters %s: %s; followed %ld, stored %zu, refused %ld, %lds\n", al.c_str(), pq.empty() ? "CLOSED" : "stopped", done, Z.size(), refused, (long)(time(0) - t0)); if (ref) fclose(ref); }
