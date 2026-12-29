// Second walk, written from THREE_STEPS.md §3.  ./indep LETTERS rows...   (env N0 = 22)
// An automaton node = (rows of one entry place, letters read).  A state is ONE sorted set of nodes: after a block ends on
// place q < 16 the start node of the rows entering at q is simply put in the set.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std;
static const string AL = "eabcdfghijk"; static const int W[11] = {1,2,3,4,4,5,5,6,6,7,8};
struct Raw { map<int,int> ch; unsigned exits = 0; bool stop = false; };   // stop: some block ends here (at any place)
static vector<Raw> R;
static int startNode[17];                        // 0..15 places, 16 the cap
static void block(int from, const string &w, int q) { int x = startNode[from]; for (char c : w) { int l = AL.find(c); auto it = R[x].ch.find(l); if (it == R[x].ch.end()) { int y = R.size(); R.emplace_back(); R[x].ch[l] = y; x = y; } else x = it->second; } R[x].stop = true; if (q < 16) R[x].exits |= 1u << q; }
struct Nd { int ch[11]; unsigned exits; int stop; };
static vector<Nd> A; static vector<char> inner;
int main(int argc, char **argv) {
  for (int i = 0; i < 17; i++) startNode[i] = R.size(), R.emplace_back();
  string use = argv[1]; for (int i = 2; i < argc; i++) { ifstream f(argv[i]); string line; while (getline(f, line)) { istringstream s(line); string kind, w; int p, q, r; s >> kind; { istringstream t(line); string a, b; t >> a >> b; if (a == "B") t >> b; if (b.find_first_not_of(use) != string::npos) continue; } if (kind == "B") { s >> p >> w >> q; string v(w.rbegin(), w.rend()); if (p < 16) block(p, w, q); if (q < 16) block(q, v, p); } else { s >> w >> q >> r; string v(w.rbegin(), w.rend()); block(16, w, q); if (q < 16) block(q, v + "e", r); } } }
  // merge nodes with the same future: children are always made after their parents, so go backwards
  vector<int> id(R.size()); { map<pair<pair<unsigned,int>, array<int,11>>, int> seen; for (long x = (long)R.size() - 1; x >= 0; x--) { array<int,11> c; c.fill(-1); for (auto &kv : R[x].ch) c[kv.first] = id[kv.second]; auto key = make_pair(make_pair(R[x].exits, (int)R[x].stop), c); auto it = seen.find(key); if (it == seen.end()) { Nd n; copy(c.begin(), c.end(), n.ch); n.exits = R[x].exits; n.stop = R[x].stop; it = seen.emplace(key, A.size()).first; A.push_back(n); } id[x] = it->second; map<int,int>().swap(R[x].ch); } }
  int Root[17]; for (int i = 0; i < 17; i++) Root[i] = id[startNode[i]]; fprintf(stderr, "trie %zu, merged %zu\n", R.size(), A.size()); vector<Raw>().swap(R);
  inner.assign(A.size(), 0); for (size_t i = 0; i < A.size(); i++) for (int l = 0; l < 11; l++) if (A[i].ch[l] >= 0) inner[i] = 1;
  int N0 = getenv("N0") ? atoi(getenv("N0")) : 22;
  struct St { size_t off; unsigned len; int n, k; };          // n = nodes of cap + v, capped at N0;  k: see parity below
  vector<St> K; vector<int> pool; vector<vector<int>> idx(A.size()); priority_queue<pair<long,int>> todo;
  vector<unsigned> mark(A.size()); unsigned stamp = 0;
  auto covered = [&](const vector<int> &s, int n, int k) { ++stamp; for (int x : s) mark[x] = stamp;
    for (int x : s) for (int i : idx[x]) { const St &t = K[i]; if (t.n < n || (t.k != k && t.k != 4) || t.len > s.size()) continue; bool in = true; for (unsigned j = 0; j < t.len; j++) if (mark[pool[t.off + j]] != stamp) { in = false; break; } if (in) return true; } return false; };
  auto keep = [&](const vector<int> &s, int n, int k) { int i = K.size(); K.push_back({pool.size(), (unsigned)s.size(), n, k}); pool.insert(pool.end(), s.begin(), s.end()); int best = s[0]; for (int x : s) if (idx[x].size() < idx[best].size()) best = x; idx[best].push_back(i); todo.push({-(long)s.size() * 64 + n, i}); };
  { vector<int> s{Root[16], Root[0]}; sort(s.begin(), s.end()); s.erase(unique(s.begin(), s.end()), s.end()); keep(s, 1, 0); }
  // parity: 0/1 next must be e (t even/odd), 2/3 next must be b, 4 cannot be a parity word any more; v e is one iff k == 3
  auto par = [](int k, char c) { if (k < 2) return c == 'e' ? 2 + k : 4; if (k < 4) return c == 'b' ? 3 - k : 4; return 4; };
  long bad = 0, followed = 0;
  struct Out { vector<int> s; int n, k; };
  while (!todo.empty() && bad < 20) { vector<int> batch; while (!todo.empty() && batch.size() < 1000) batch.push_back(todo.top().second), todo.pop(); followed += batch.size();
    vector<vector<Out>> out(4); atomic<size_t> nx{0}; atomic<long> fail{0}; vector<thread> th;
    for (int t = 0; t < 4; t++) th.emplace_back([&, t] { size_t j; while ((j = nx++) < batch.size()) { St st = K[batch[j]]; for (char ch : use) { int l = AL.find(ch); vector<int> s; unsigned ex = 0; bool stop = false; for (unsigned i = 0; i < st.len; i++) { int c = A[pool[st.off + i]].ch[l]; if (c < 0) continue; stop |= A[c].stop; ex |= A[c].exits; if (inner[c]) s.push_back(c); }
            if (l == 0 && !stop && st.n + 1 > N0 && st.k != 3) fail++;
            for (int q = 0; q < 16; q++) if (ex >> q & 1) s.push_back(Root[q]); sort(s.begin(), s.end()); s.erase(unique(s.begin(), s.end()), s.end()); if (s.empty()) { fail++; continue; } out[t].push_back({move(s), min(N0, st.n + W[l]), par(st.k, AL[l])}); } } });
    for (auto &x : th) x.join(); bad += fail;
    vector<Out*> C; for (auto &v : out) for (auto &o : v) C.push_back(&o); stable_sort(C.begin(), C.end(), [](Out *a, Out *b) { return a->s.size() < b->s.size(); });
    for (Out *o : C) if (!covered(o->s, o->n, o->k)) keep(o->s, o->n, o->k); }
  printf("indep: %s; followed %ld, kept %zu, bad %ld\n", todo.empty() && !bad ? "CLOSED" : "NOT CLOSED", followed, K.size(), bad); return bad != 0; }
