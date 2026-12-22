// OEIS A373721: number of trees on n nodes having a node that gets label 0 in no graceful labelling.
//
//   g++ -O3 -march=native -o a373721 a373721.cpp
//   nauty-gentreeg -pq 12 | ./a373721 12
//
// Graceful labelling: labels 0..n-1, one per node, such that the differences along the edges are 1..n-1, one each.
// stdin : one tree per line as a parent list p1 ... pn (nodes 1..n, 0 = no parent), as nauty's gentreeg -p prints it.
// stdout: one line "F n | r1 r2 ... | p1 ... pn" for every tree with a node that cannot be 0; the r's are all such
//         nodes.  Then one line "S n=.. trees=.. kinds=.. nodes=.. searched=.. fail=.. ..." with the totals.
//
// YES is always a labelling, tested again from the definition by verify().
// NO  is always a complete search (complete() with no limit) that ran out of choices.
//
// By default every node of every tree is searched by itself and one shortcut is used:
//   equal branches: in complete(), of several equal branches with no label yet only the first is tried.
// Options:   -allbranches  switch that shortcut off (slow: n <= 14 or so)
//            -onlycomplete never use the quick random search; every answer comes from complete()
//            -fast         about twice as fast: search one node of each kind (nodes that a symmetry of the tree
//                          exchanges are one kind), and when a labelling x is found, also count the node with label
//                          n-1 as done, since n-1-x is again graceful and puts 0 there.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
typedef uint32_t Set;                       // a set of nodes, labels or differences; bit i = element i
#define EACH(i, S) for (Set m_##i = (S), i; m_##i && (i = __builtin_ctz(m_##i), 1); m_##i &= m_##i - 1)

static int n, parent[32];                   // the tree as read, nodes 0..n-1, parent -1 = none
static Set nbr[32];                         // neighbours of a node
static int label[32], owner[32];            // label of a node, node of a label; -1 = none yet
static bool allBranches, onlyComplete, fast;

static Set below(int k) { return (Set)((1ull << k) - 1); }
static uint64_t rng = 88172645463325252ull;
static uint32_t rnd() { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng >> 32; }

// A 64-bit name for the branch hanging at v seen from p; equal branches get equal names.
static uint64_t mix(uint64_t x) {
  x += 0x9e3779b97f4a7c15ull; x = (x ^ x >> 30) * 0xbf58476d1ce4e5b9ull; x = (x ^ x >> 27) * 0x94d049bb133111ebull;
  return x ^ x >> 31; }
static uint64_t name(int v, int p) { uint64_t s = 7; EACH(w, nbr[v]) if ((int)w != p) s += mix(name(w, v)); return mix(s); }

static bool verify(int root) {              // the definition, nothing else
  Set L = 0, D = 0;
  if (label[root] != 0) return false;
  for (int v = 0; v < n; v++) {
    if (label[v] < 0 || label[v] >= n) return false;
    L |= 1u << label[v];
    if (parent[v] >= 0) D |= 1u << abs(label[v] - label[parent[v]]);
  }
  return L == below(n) && D == (below(n) & ~1u);
}
static void clear(int root) { for (int v = 0; v < n; v++) label[v] = owner[v] = -1; label[root] = 0; owner[0] = root; }

// ---- quick search, for YES only: place the edges n-1, n-2, ..., 1, each joined to what is placed, at random ----
static long budget;
static Set leaves;                          // nodes with one neighbour
static Set bare;                            // nodes without a label
static bool quick(int d, Set open, Set freeL) {   // open: labels whose node still has a bare neighbour
  if (d == 0) return true;
  if (--budget < 0) return false;
  int opt[64], c = 0;
  EACH(a, open & freeL >> d) opt[c++] = a;        // from label a up to a+d
  EACH(a, open & freeL << d) opt[c++] = a | 32;   // from label a down to a-d
  while (c) {
    int i = rnd() % c, a = opt[i] & 31, b = opt[i] & 32 ? a - d : a + d, p = owner[a];
    opt[i] = opt[--c];
    Set q = nbr[p] & bare, l = q & leaves; if (l) q = (q & ~leaves) | (l & -l);    // of several bare leaves, one is enough
    while (q) {
      Set m = q; for (int t = rnd() % __builtin_popcount(q); t--;) m &= m - 1;
      int w = __builtin_ctz(m); q &= ~(1u << w);
      label[w] = b; owner[b] = w; bare &= ~(1u << w);
      Set o = open;
      if (!(nbr[p] & bare)) o &= ~(1u << a);
      if (nbr[w] & bare) o |= 1u << b;
      if (quick(d - 1, o, freeL & ~(1u << b))) return true;
      bare |= 1u << w; label[w] = owner[b] = -1;
      if (budget < 0) return false;
    }
  }
  return false;
}

// ---- complete search: the longest missing difference must be somewhere; try every edge in every place ----
static int up[32], inside[32];              // parent seen from the chosen root; labelled nodes in the branch at v
static uint64_t branch[32];
static Set freeL, missing;                  // unused labels, unused differences
static long steps, limit; static bool shuffled;
static void hang(int v, int p) { up[v] = p; branch[v] = name(v, p); EACH(w, nbr[v]) if ((int)w != p) hang(w, v); }
static bool put(int v, int l, Set &got) {   // label v with l; the differences this makes must all be missing ones
  got = 0;
  EACH(w, nbr[v]) if (label[w] >= 0) {
    Set b = 1u << abs(l - label[w]);
    if (!(missing & b) || (got & b)) return false;
    got |= b; }
  missing &= ~got; freeL &= ~(1u << l); label[v] = l; owner[l] = v;
  for (int x = v; x >= 0; x = up[x]) inside[x]++;
  return true; }
static void take(int v, Set got) {
  missing |= got; freeL |= 1u << label[v]; owner[label[v]] = -1; label[v] = -1;
  for (int x = v; x >= 0; x = up[x]) inside[x]--; }
static bool firstOfEqual(int v) {           // no equal, wholly unlabelled branch stands before the one v is in
  if (allBranches) return true;
  for (int x = v; up[x] >= 0 && !inside[x]; x = up[x])
    EACH(y, nbr[up[x]]) { if ((int)y == x) break; if ((int)y != up[up[x]] && !inside[y] && branch[y] == branch[x]) return false; }
  return true; }
static bool roomLeft() {                    // each missing difference still fits: free label to free or open label
  Set S = freeL;
  for (int v = 0; v < n; v++) if (label[v] >= 0) EACH(w, nbr[v]) if (label[w] < 0) { S |= 1u << label[v]; break; }
  EACH(d, missing) if (!((freeL & S >> d) | (S & freeL >> d))) return false;
  return true; }
static bool complete() {
  if (++steps > limit) return false;
  if (!missing) return true;
  if (!roomLeft()) return false;
  int d = 31 - __builtin_clz(missing);
  struct Try { int v, l, w, k; }; vector<Try> todo;       // v gets l; and if w >= 0, w gets k
  for (int a = 0; a + d < n; a++) {
    int b = a + d, p = owner[a], q = owner[b];
    if (p >= 0 && q >= 0) continue;
    if (p >= 0 || q >= 0) { EACH(w, nbr[p >= 0 ? p : q]) if (label[w] < 0 && firstOfEqual(w)) todo.push_back({(int)w, p >= 0 ? b : a, -1, 0}); }
    else for (int v = 0; v < n; v++) if (up[v] >= 0 && label[v] < 0 && label[up[v]] < 0 && firstOfEqual(v)) {
      todo.push_back({v, a, up[v], b}); todo.push_back({v, b, up[v], a}); }
  }
  if (shuffled) for (size_t i = todo.size(); i > 1; i--) swap(todo[i - 1], todo[rnd() % i]);
  for (auto &t : todo) {
    Set g, h;
    if (!put(t.v, t.l, g)) continue;
    if (t.w < 0) { if (complete()) return true; }
    else if (put(t.w, t.k, h)) { if (complete()) return true; take(t.w, h); }
    take(t.v, g);
    if (steps > limit) return false;
  }
  return false; }
static bool runComplete(int root, long lim, bool shuf) {
  hang(root, -1); clear(root); memset(inside, 0, sizeof inside); inside[root] = 1;
  freeL = below(n) & ~1u; missing = below(n) & ~1u; steps = 0; limit = lim; shuffled = shuf;
  return complete(); }

static long hard, no, maxSteps;
static bool canBeZero(int root) {
  if (!onlyComplete) {
    for (int t = 0; t < 200; t++) {
      clear(root); bare = below(n) & ~(1u << root); budget = 100;
      if (quick(n - 1, n > 1, below(n) & ~1u)) return true; }
    hard++;
    for (int t = 0; t < 6; t++) if (runComplete(root, 1000 << t, true)) return true;
  }
  if (runComplete(root, INT64_MAX, false)) return true;
  no++; maxSteps = max(maxSteps, steps);
  return false; }

int main(int argc, char **argv) {
  n = argc > 1 ? atoi(argv[1]) : -1;
  if (n < 1 || n > 31) { fprintf(stderr, "usage: nauty-gentreeg -pq n | a373721 n [options]   (1 <= n <= 31)\n"); return 1; }
  for (int i = 2; i < argc; i++) {
    allBranches |= !strcmp(argv[i], "-allbranches"); onlyComplete |= !strcmp(argv[i], "-onlycomplete"); fast |= !strcmp(argv[i], "-fast"); }
  long trees = 0, kinds = 0, searched = 0, failTrees = 0, failKinds = 0, failNodes = 0;
  char line[1024];
  while (fgets(line, sizeof line, stdin)) {
    int k = 0; memset(nbr, 0, sizeof nbr);
    for (char *t = strtok(line, " \n"); t && k < 32; t = strtok(0, " \n"), k++) {
      int p = parent[k] = atoi(t) - 1;
      if (p >= 0) { nbr[k] |= 1u << p; nbr[p] |= 1u << k; } }
    if (k != n) { fprintf(stderr, "bad line\n"); return 1; }
    trees++;
    leaves = 0;
    for (int v = 0; v < n; v++) if (!(nbr[v] & (nbr[v] - 1))) leaves |= 1u << v;
    uint64_t kind[32]; Set same[32], done = 0, fail = 0;
    for (int r = 0; r < n; r++) kind[r] = name(r, -1);
    for (int r = 0; r < n; r++) { same[r] = 0; for (int j = 0; j < n; j++) if (kind[j] == kind[r]) same[r] |= 1u << j; kinds += (same[r] & below(r)) == 0; }
    for (int r = 0; r < n; r++) if (!(done >> r & 1)) {
      searched++;
      if (canBeZero(r)) {
        if (!verify(r)) { fprintf(stderr, "a labelling failed the test\n"); return 2; }
        if (fast) done |= same[r] | same[owner[n - 1]];
      } else { Set f = fast ? same[r] : 1u << r; fail |= f; done |= f; }
    }
    if (fail) {
      failTrees++; failNodes += __builtin_popcount(fail);
      printf("F %d |", n);
      EACH(r, fail) { printf(" %d", r + 1); failKinds += (same[r] & below(r)) == 0; }
      printf(" |"); for (int j = 0; j < n; j++) printf(" %d", parent[j] + 1);
      printf("\n"); }
  }
  printf("S n=%d trees=%ld kinds=%ld nodes=%ld searched=%ld fail=%ld failkinds=%ld failnodes=%ld hard=%ld no=%ld maxsteps=%ld\n",
         n, trees, kinds, trees * n, searched, failTrees, failKinds, failNodes, hard, no, maxSteps);
}
