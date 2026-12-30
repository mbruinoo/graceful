// Second program for disc.cpp, written from the rules, sharing no code with it. ./disc2 n
// Game: the next edge is the longest unused length, one child at a time; unused numbers form at most 3 runs; a branch is shown
// when its first child is placed; the player picks the start for each tree. The note is depth 2 with stems and names.
// Unlike disc.cpp: trees are grown leaf by leaf, there is no mirror symmetry, and the memo holds whole positions.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using std::vector; typedef vector<int> V;

static vector<V> kids; static V sz; static std::map<V, int> shapes;
static int shape(V c) { // the rooted tree with these branches
  std::sort(c.begin(), c.end());
  auto r = shapes.emplace(c, (int)kids.size());
  if (r.second) { int z = 1; for (int x : c) z += sz[x]; kids.push_back(c); sz.push_back(z); }
  return r.first->second;
}
typedef vector<V> Adj;
static int rooted(const Adj &g, int v, int up) { V c; for (int w : g[v]) if (w != up) c.push_back(rooted(g, w, v)); return shape(c); }
static int unrooted(const Adj &g) { // smallest rooted shape over the middle node(s)
  int n = g.size(), left = n; V deg(n), layer;
  for (int v = 0; v < n; v++) { deg[v] = g[v].size(); if (deg[v] <= 1) layer.push_back(v); }
  while (left > 2) { V next; left -= layer.size(); for (int v : layer) for (int w : g[v]) if (--deg[w] == 1) next.push_back(w); layer = next; }
  int best = 1 << 30; for (int v : layer) best = std::min(best, rooted(g, v, -1)); return best;
}
static void edgesOf(int t, Adj &g, int at) { for (int c : kids[t]) { int w = g.size(); g.push_back({at}); g[at].push_back(w); edgesOf(c, g, w); } }

static std::map<V, int> notes; static V noteSize;
static int noteId(const V &k, int size) { auto r = notes.emplace(k, (int)noteSize.size()); if (r.second) noteSize.push_back(size); return r.first->second; }
static bool allLeaves(int t) { for (int c : kids[t]) if (sz[c] > 1) return false; return true; }
static bool caterpillar(int t) { int big = -1, k = 0; for (int c : kids[t]) if (sz[c] > 1) { big = c; k++; } return k == 0 || (k == 1 && caterpillar(big)); }
static void stemOf(int t, int &end, int &len) { end = t; len = 0; while (kids[end].size() == 1) { end = kids[end][0]; len++; } }
static int word(int t) { int e, l; stemOf(t, e, l); if (kids[e].empty()) return 1; if (allLeaves(e)) return 2; return caterpillar(t) ? 3 : 0; }
static int shallow(int t) { int e, l; stemOf(t, e, l); return noteId({1, sz[t], l, word(t)}, sz[t]); }
static int note(int t) { int e, l; stemOf(t, e, l); V k = {2, sz[t], l, word(t)}, c; for (int x : kids[e]) c.push_back(shallow(x));
  std::sort(c.begin(), c.end()); k.insert(k.end(), c.begin(), c.end()); return noteId(k, sz[t]); }

static int n;
static std::unordered_map<int, std::set<V>> splits; // note -> the ways it can split into notes
static vector<V> rests; static std::map<V, int> restIds; static const int REST = 1 << 20;
static int restId(const V &v) { auto r = restIds.emplace(v, REST + (int)rests.size()); if (r.second) rests.push_back(v); return r.first->second; }
typedef vector<std::pair<int, int>> Waiting; // (number, note or remaining children)
static std::unordered_map<std::string, bool> memo;
static bool few(unsigned used) { unsigned f = ~used & ((1u << n) - 1); return __builtin_popcount(f & ~(f << 1)) <= 3; }
static bool win(unsigned used, int len, const Waiting &w);
static bool place(unsigned used, int len, const Waiting &others, int x, const V &ch) {
  for (size_t j = 0; j < ch.size(); j++) {
    if (j && ch[j] == ch[j - 1]) continue;
    V more = ch; more.erase(more.begin() + j);
    for (int y : {x + len, x - len}) {
      if (y < 0 || y >= n || (used >> y & 1) || !few(used | 1u << y)) continue;
      Waiting q = others;
      if (!more.empty()) q.push_back({x, restId(more)});
      if (noteSize[ch[j]] > 1) q.push_back({y, ch[j]});
      std::sort(q.begin(), q.end());
      if (win(used | 1u << y, len - 1, q)) return true;
    }
  }
  return false;
}
static bool win(unsigned used, int len, const Waiting &w) {
  if (w.empty()) return true;
  std::string key((const char *)&used, 4); key += (char)len;
  for (auto &e : w) { key += (char)e.first; key.append((const char *)&e.second, 3); }
  auto it = memo.find(key);
  if (it != memo.end()) return it->second;
  bool res = false;
  for (size_t i = 0; i < w.size() && !res; i++) {
    Waiting others = w; others.erase(others.begin() + i);
    int x = w[i].first, c = w[i].second;
    if (c >= REST) { V ch = rests[c - REST]; res = place(used, len, others, x, ch); }
    else { res = true; for (const V &ch : splits[c]) if (!place(used, len, others, x, ch)) { res = false; break; } }
  }
  return memo[key] = res;
}
int main(int, char **av) {
  n = atoi(av[1]);
  std::set<int> trees = {shape({})};
  for (int m = 2; m <= n; m++) {
    std::set<int> next;
    for (int t : trees) { Adj g(1); edgesOf(t, g, 0); for (int v = 0; v < m - 1; v++) { Adj h = g; h[v].push_back(m - 1); h.push_back({v}); next.insert(unrooted(h)); } }
    trees = next;
  }
  fprintf(stderr, "%zu trees\n", trees.size());
  vector<V> roots; std::set<int> seen;
  for (int t : trees) { Adj g(1); edgesOf(t, g, 0); V r; for (int v = 0; v < n; v++) r.push_back(rooted(g, v, -1)); roots.push_back(r); }
  std::set<int> starts; for (auto &r : roots) for (int t : r) starts.insert(t);
  vector<int> stack;
  for (int t : starts) for (int c : kids[t]) if (seen.insert(c).second) stack.push_back(c);
  while (!stack.empty()) { int t = stack.back(); stack.pop_back(); for (int c : kids[t]) if (seen.insert(c).second) stack.push_back(c); }
  for (int t : seen) { V k; for (int c : kids[t]) k.push_back(note(c)); std::sort(k.begin(), k.end()); splits[note(t)].insert(k); }
  for (int t : starts) { V k; for (int c : kids[t]) k.push_back(note(c)); std::sort(k.begin(), k.end()); splits[note(t)].insert(k); }
  std::unordered_map<int, bool> done; long lost = 0, count = 0;
  for (auto &r : roots) {
    count++;
    std::stable_sort(r.begin(), r.end(), [](int a, int b) { return kids[a].size() > kids[b].size(); });
    bool ok = false;
    for (int t : r) {
      int d = note(t); auto it = done.find(d);
      bool g;
      if (it != done.end()) g = it->second;
      else { g = false; for (int s = 0; s < n && !g; s++) g = win(1u << s, n - 1, {{s, d}}); done[d] = g; }
      if (g) { ok = true; break; }
    }
    if (!ok) lost++;
    if (memo.size() > 40000000) memo.clear();
  }
  printf("n %d: %ld of %ld trees lose\n", n, lost, count);
}
