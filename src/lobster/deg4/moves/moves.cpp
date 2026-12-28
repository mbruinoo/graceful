// ./moves P W MAXL NEW TABLE [MORE...]   From place P: grow, letter by letter, the words that have NO first stretch ending
// on a place in W (W = digits, e.g. 012345).  For each such word ask the block search (../blocks.cpp, restarts) for a block
// from P to W; then for blocks of its last letters from the places reached inside it.  Found rows are appended to NEW.
// OPEN_<P>.txt: the words still open at the last length.  Env: HARD = most open words
// for which the long searches are run (default 4000); CAP = stop above this many.
// PRE=r: only words that begin with r bare letters e and then a letter other than e.
// RD, RU = from which length, and for how many distinct prefixes at most, the long search runs on the prefixes of the open words (8, 200).
#include "se128.h"
static const char *HEXD = "0123456789abcdef";
struct Nd { int ch[15]; unsigned out; Nd() { fill(ch, ch+15, -1); out = 0; } };
static vector<Nd> Tr; static int root[17], PL = 0;
static int nwn() { Tr.emplace_back(); return Tr.size() - 1; }
static int val(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static void put(int r, const string &w, int b) { for (char c : w) { int l = val(c); if (Tr[r].ch[l] < 0) { int x = nwn(); Tr[r].ch[l] = x; } r = Tr[r].ch[l]; } Tr[r].out |= 1u << b; }
static void addB(int p, const string &w, int b) { if (p <= 15) put(root[p], w, min(b, 30)), PL = max(PL, p + 1); if (b <= 15) put(root[b], string(w.rbegin(), w.rend()), min(p, 30)), PL = max(PL, b + 1); }
static const int HE[10][2] = {{13,13},{13,10},{13,11},{13,12},{10,10},{10,11},{10,12},{11,11},{11,12},{12,12}};
typedef vector<int> S;
static int step(const S &old, int l, S &o) {                      // the joins of ../tree.cpp
  o.clear(); int m = 0; for (int x : old) { int y = Tr[x].ch[l]; if (y >= 0) { o.push_back(y); m |= Tr[y].out; } }
  if (l < 10) for (int j = 0; j < 2; j++) { int k = 0; for (int x : old) { int y = Tr[x].ch[HE[l][j]]; if (y >= 0) k |= Tr[y].out; }
      if (k & 1) { int y = Tr[root[0]].ch[HE[l][1-j]]; if (y >= 0) { o.push_back(y); m |= Tr[y].out; } } if (HE[l][0] == HE[l][1]) break; }
  for (int p = 0; p < PL; p++) if (m >> p & 1) o.push_back(root[p]); sort(o.begin(), o.end()); o.erase(unique(o.begin(), o.end()), o.end()); return m; }
static void load(const char *fn) { FILE *f = fopen(fn, "r"); if (!f) return; char *line = 0; size_t cap = 0;
  while (getline(&line, &cap, f) > 0) { char k[4], a[8], w[96]; int b, g = 0; if (sscanf(line, "%3s %7s %95s %d %d", k, a, w, &b, &g) < 5 || g != 1 || *k != 'B') continue; addB(atoi(a), w, b); } fclose(f); free(line); }
// is there a first stretch from P into W?   masks[j] = places reached after j+1 letters
static bool passes(const string &w, int P, unsigned W, vector<unsigned> *masks = 0) { S s{root[P]}, o; for (char c : w) { unsigned m = step(s, val(c), o); if (masks) masks->push_back(m); if (m & W) return true; s.swap(o); if (s.empty()) { if (masks) masks->resize(w.size(), 0); return false; } } return false; }
struct Ask { string w; int p; };
static vector<int> WL;
// one block of a.w from a.p to some place of W: 1 found (row), 0 proved none, -1 undecided
// one block of a.w from a.p to some place of X: 1 found (row), 0 proved none, -1 undecided.  Effort level lv: cheap, then hard.
// The word is searched BACKWARDS (a block read backwards is a block for the reversed word, places swapped) with very many
// very short restarts: that finds far more than one long search.  First one longer try per exit, which can prove "none".
static int solve1(const Ask &a, const vector<int> &X, int lv, string &row) { string rw(a.w.rbegin(), a.w.rend()); Se s(rw); if (s.n > 126) return -1; vector<char> dead(X.size(), 0);
  int tries = lv ? 4000 : 150; long big = 6000, lim = 200 + 10L * s.n;
  for (int k = -1; k < tries; k++) { bool any = false; for (size_t j = 0; j < X.size(); j++) if (!dead[j] && (k < 0 || j == k % X.size() || X.size() == 1)) { any = true; if (X[j] >= s.N[0]) { dead[j] = 1; continue; }
        int z = s.run(X[j], a.p, k < 0 ? big : lim, 1, k < 0 ? 0 : k + 1); if (z > 0) { row = "B " + to_string(X[j]) + " " + rw + " " + to_string(a.p) + " 1"; for (int x : s.f) row += " " + to_string(x); return 1; } if (z == 0) dead[j] = 1; }
    bool all = true; for (char d : dead) all &= d; if (all) return 0; (void)any; }
  return -1; }
// memo: (word, place, exit set) -> 1 found, 0 none, -1-lv undecided at level lv
static map<tuple<string,int,int>, int> memo; static FILE *NEWF;
static bool todo(const string &w, int p, int x, int lv) { auto it = memo.find({w, p, x}); return it == memo.end() || (it->second < 0 && -1 - it->second < lv); }
static long search(const vector<Ask> &A, const vector<int> &X, int xid, int lv) { vector<int> res(A.size()); vector<string> rows(A.size()); atomic<size_t> nx{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) res[i] = solve1(A[i], X, lv, rows[i]); }); for (auto &x : th) x.join();
  long y = 0; for (size_t i = 0; i < A.size(); i++) { memo[{A[i].w, A[i].p, xid}] = res[i] < 0 ? -1 - lv : res[i]; if (res[i] == 1) { y++; fprintf(NEWF, "%s\n", rows[i].c_str()); istringstream t(rows[i]); string k, w; int p, q; t >> k >> p >> w >> q; addB(p, w, q); } } fflush(NEWF); return y; }
static vector<string> filter(const vector<string> &C, int P, unsigned W) { vector<char> ok(C.size()); atomic<size_t> nx{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < C.size()) ok[i] = passes(C[i], P, W); }); for (auto &x : th) x.join();
  vector<string> o; for (size_t i = 0; i < C.size(); i++) if (!ok[i]) o.push_back(C[i]); return o; }
// asks of a phase: 0 the whole word from P; 1 its last letters from a place reached inside it; 2 its first letters from P to a place outside W
static vector<Ask> asks(const vector<string> &C, int kind, int P, unsigned W, int lv) { vector<Ask> A; set<pair<string,int>> seen; int xid = kind == 2;
  for (auto &w : C) { if (kind == 0) { if (todo(w, P, 0, lv)) A.push_back({w, P}); continue; }
    if (kind == 2) { for (int j = (int)w.size() - 2; j >= max(1, (int)w.size() - 7); j--) { string u = w.substr(0, j); if (todo(u, P, 1, lv) && seen.insert({u, P}).second) A.push_back({u, P}); } continue; }
    vector<unsigned> m; passes(w, P, W, &m); for (int j = (int)w.size() - 1; j >= 1; j--) if (j <= (int)m.size()) for (int s = 0; s < 16; s++) if (m[j-1] >> s & 1) { string u = w.substr(j); if (todo(u, s, 0, lv) && seen.insert({u, s}).second) A.push_back({u, s}); } }
  return A; }
int main(int c, char **v) { int P = atoi(v[1]); unsigned W = 0; for (char x : string(v[2])) W |= 1u << val(x), WL.push_back(val(x)); int D = atoi(v[3]);
  for (int p = 0; p < 17; p++) root[p] = nwn(); for (int i = 5; i < c; i++) load(v[i]); load(v[4]); NEWF = fopen(v[4], "a");
  // env RESCUE=file of open words: long searches on their shared prefixes, shortest first; writes the words still open back to the file.
  if (getenv("RESCUE")) { ifstream f(getenv("RESCUE")); vector<string> C; string w; while (f >> w) C.push_back(w); C = filter(C, P, W); fprintf(stderr, "rescue: %zu open\n", C.size());
    for (size_t j = 3; !C.empty() && j <= C[0].size(); j++) { set<string> u; for (auto &x : C) u.insert(x.substr(0, j)); if ((long)u.size() > 400) continue; vector<Ask> A; for (auto &x : u) A.push_back({x, P}); long y = search(A, WL, 0, 1); C = filter(C, P, W); printf("rescue p=%d prefixes of %zu letters: %zu asked, %ld found, %zu open\n", P, j, u.size(), y, C.size()); fflush(stdout); }
    ofstream o(getenv("RESCUE")); for (auto &x : C) o << x << "\n"; return 0; }
  long cap = getenv("CAP") ? atol(getenv("CAP")) : 400000; fprintf(stderr, "table loaded, %zu trie nodes\n", Tr.size()); vector<string> open{""}; time_t t0 = time(0);
  for (int d = 1; d <= D; d++) { vector<string> C; int pre = getenv("PRE") ? atoi(getenv("PRE")) : 0; for (auto &w : open) for (int l = 0; l < 15; l++) if (!pre || d > pre + 1 || (d <= pre ? l == 14 : l != 14)) C.push_back(w + LT[l]); C = filter(C, P, W); size_t before = C.size(); long found = 0;
    if ((long)C.size() > cap) { printf("p=%d depth %d: %zu open before search, over CAP\n", P, d, C.size()); break; }
    static const int PH[][2] = {{1,0},{0,0},{1,0},{2,0},{1,0},{0,1},{1,1}};
    for (auto &ph : PH) { if (C.empty()) break; if (ph[1] && (d < 8 || (long)C.size() > (getenv("HARD") ? atol(getenv("HARD")) : 4000))) break; vector<int> X = WL; if (ph[0] == 2) X = {6,7,8,9};
      vector<Ask> A = asks(C, ph[0], P, W, ph[1]); found += search(A, X, ph[0] == 2, ph[1]); C = filter(C, P, W); }
    for (size_t j = 3; d >= (getenv("RD") ? atoi(getenv("RD")) : 8) && !C.empty() && j <= (size_t)d; j++) { set<string> u; for (auto &x : C) u.insert(x.substr(0, j)); if ((long)u.size() > (getenv("RU") ? atol(getenv("RU")) : 200)) break; vector<Ask> A; for (auto &x : u) if (todo(x, P, 0, 1)) A.push_back({x, P}); if (A.empty()) continue; found += search(A, WL, 0, 1); C = filter(C, P, W); }
    long none = 0; for (auto &w : C) none += memo.count({w, P, 0}) && memo[{w, P, 0}] == 0;
    printf("p=%d depth %d: before search %zu, open %zu (no single block at all: %ld), rows found %ld, %lds\n", P, d, before, C.size(), none, found, (long)(time(0) - t0)); fflush(stdout);
    open = C; { ofstream o("OPEN_" + to_string(P) + ".txt"); for (auto &w : open) o << w << "\n"; } if (open.empty()) break; } }
