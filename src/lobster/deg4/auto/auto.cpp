// The spine word read by the nondeterministic automaton made of the block table; universality by antichains.
//   ./auto MAXLETTERS ALPHABET rows...     (ALPHABET e.g. 0123456789abcde; env KEEP=n: rows of at most n letters;
//   BACK=1: run backwards, from the far end; NOEX=1: no excuse for small trees; CAP=n: stop at n sets in a level;
//   REF=file: write the refused words)
// Forward state: (set of trie nodes, parity walk, nodes so far up to 28).  A state is dropped if a kept one has a SUBSET of its
// set, at least as many nodes and the same (or a dead) parity walk: whatever finishes the kept one finishes it.
// A whole word (ending e) is refused if it has no block chain, more than 27 nodes and no parity property.
#include "../resets/table.h"
#include <chrono>
static const int WT[15] = {3,4,5,6,5,6,7,7,8,9,3,4,5,2,1};
static const int G = 100, T0 = 101, T1 = 102;
static int par(int k, int l) { if (!k) return 0; k--; int s = k & 1, m = k >> 1 & 3, h = k >> 3; if (s == 0) { if (l == 14) m += 1; else if (l == 0) m += 3, h += 2; else return 0; } else { if (l == 10) m += 3, h += 2; else if (l == 12) m += 5, h += 4; else return 0; } return 1 + (1 - s) + 2 * (m & 3) + 8 * (h & 3); }
static bool closes(int c, int l) { int s = (c - 1) & 1, m = (c - 1) >> 1 & 3, h = (c - 1) >> 3; if (s) { if (l == 14) m += 1, h += 1; else if (l == 4) m += 5, h += 3; else if (l == 6) m += 7, h += 5; else if (l == 9) m += 9, h += 7; else return false; } else { if (l == 13) m += 2, h += 1; else return false; } return (m * (m - 1) / 2 + h * (h - 1) / 2) & 1; }
static int nxt(int c, int l) { if (c == G || c == T0 || c == T1) return (c == T0 && l == 14) ? T1 : (c == T1 && l == 14) ? T1 : G; int k = par(c, l); if (k) return k; return closes(c, l) ? T0 : G; }
struct K { S s; int c, n; string w; };
struct Anti {                              // kept sets, each filed under one of its members (the one with the shortest list)
  vector<K> all; vector<char> dead; unordered_map<int, vector<int>> at; vector<int> mark; int stamp = 0; vector<int> empties;
  bool covered(const S &s, int c, int n) { ++stamp; for (int i : empties) if (all[i].n >= n && (all[i].c == c || all[i].c == G)) return true; for (int x : s) { if ((int)mark.size() <= x) mark.resize(x + 1, 0); mark[x] = stamp; }
    for (int x : s) { auto it = at.find(x); if (it == at.end()) continue; for (int i : it->second) { K &k = all[i]; if (k.n < n || (k.c != c && k.c != G) || k.s.size() > s.size()) continue; bool in = true; for (int y : k.s) if (y >= (int)mark.size() || mark[y] != stamp) { in = false; break; } if (in) return true; } } return false; }
  void add(const K &k) { int i = all.size(); all.push_back(k); int best = -1; size_t bs = ~0ull; for (int x : k.s) { auto it = at.find(x); size_t z = it == at.end() ? 0 : it->second.size(); if (z < bs) bs = z, best = x; } if (best < 0) empties.push_back(i); else at[best].push_back(i); }
};
int main(int argc, char **v) {
  int D = atoi(v[1]); string al = v[2]; int keep = getenv("KEEP") ? atoi(getenv("KEEP")) : 1000;
  vector<string> files;
  for (int i = 3; i < argc; i++) { if (keep < 1000) { string o = "/tmp/claude-0/keep_" + to_string(keep) + "_" + to_string(i) + ".rows"; ifstream f(v[i]); ofstream g(o); string L; while (getline(f, L)) { istringstream t(L); string a, b, w; t >> a >> b >> w; if ((int)w.size() <= keep) g << L << "\n"; } files.push_back(o); } else files.push_back(v[i]); }
  auto t0 = chrono::steady_clock::now(); auto sec = [&] { return (long)chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now() - t0).count(); };
  long nr = load(files); fprintf(stderr, "rows %ld, trie %zu, places 0..%d, %lds\n", nr, T.size(), P - 1, sec());
  long cap = getenv("CAP") ? atol(getenv("CAP")) : 2000000; bool noex = getenv("NOEX"); FILE *ref = getenv("REF") ? fopen(getenv("REF"), "w") : 0;
  vector<int> letters; for (char ch : al) letters.push_back(val(ch));
  Anti A; K z; z.s = {root[16], root[0]}; sort(z.s.begin(), z.s.end()); z.c = 9; z.n = noex ? 28 : 1; vector<K> cur{z}, nx; A.add(z);
  long nref = 0;
  for (int d = 1; d <= D && !cur.empty(); d++) { nx.clear(); long refd = 0; string first; size_t szs = 0;
    int NT = 4; vector<vector<K>> part(NT); vector<vector<string>> rf(NT); vector<thread> th; atomic<size_t> it{0};
    for (int t = 0; t < NT; t++) th.emplace_back([&, t] { size_t i; S o; while ((i = it++) < cur.size()) { const K &x = cur[i]; for (int l : letters) { int m = step(x.s, l, o), c = nxt(x.c, l);
            if (l == 14 && !m && !(c == T0) && x.n + 1 > 27) rf[t].push_back(x.w + 'e');
            part[t].push_back({o, c == T1 ? G : c, noex ? 28 : min(28, x.n + WT[l]), x.w + LT[l]}); } } });
    for (auto &x : th) x.join();
    vector<K> cand; for (auto &p : part) { for (auto &k : p) cand.push_back(move(k)); p.clear(); p.shrink_to_fit(); }
    for (auto &p : rf) for (auto &w : p) { refd++; if (first.empty() || w < first) first = w; if (ref) fprintf(ref, "%s\n", w.c_str()); }
    // smallest sets first, so that within a level the small ones cover the large ones
    long ndead = 0; string dead1; vector<int> ord(cand.size()); iota(ord.begin(), ord.end(), 0); sort(ord.begin(), ord.end(), [&](int a, int b) { if (cand[a].s.size() != cand[b].s.size()) return cand[a].s.size() < cand[b].s.size(); if (cand[a].n != cand[b].n) return cand[a].n > cand[b].n; return cand[a].w < cand[b].w; });
    for (int i : ord) { K &k = cand[i]; if (k.s.empty() && !getenv("STRICT")) { if (dead1.empty() || k.w < dead1) dead1 = k.w; ndead++; continue; } if (A.covered(k.s, k.c, k.n)) continue; A.add(k); szs += k.s.size(); nx.push_back(k); }
    nref += refd; cur.swap(nx);
    if (ndead) printf("   dead prefixes (no chain at all) %ld, e.g. %s\n", ndead, dead1.c_str()); printf("letters %2d: made %zu, new kept %zu, mean set %.1f, all kept %zu, refused %ld %s  %lds\n", d, cand.size(), cur.size(), cur.empty() ? 0.0 : (double)szs / cur.size(), A.all.size(), refd, first.c_str(), sec()); fflush(stdout);
    if ((long)cur.size() > cap) break; }
  printf("%s; refused in all %ld\n", cur.empty() ? "CLOSED" : "open", nref); if (ref) fclose(ref); }
