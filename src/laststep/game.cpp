// game.cpp: the online game. The adversary shows leaves one at a time (order rule any / dfs / bfs), the player keeps a graceful line by
// inserts (and, with BUF = 1, may hold back one shown leaf and add two at once). Prints the largest number of dots the player can always reach.
// usage: ./game RULE BUF MAXN [ROOTEND]   (ROOTEND = 1: dot 0 must stay on slot 0)
#include <bits/stdc++.h>
using namespace std; typedef vector<signed char> V; static string rule; static int BUF, HN, RE; static map<pair<V, V>, bool> memo; static long nodes; static double CAP = 60; static clock_t T0; struct TO {};
static bool grace(const V& pos, const V& par) { unsigned u = 0; for (size_t i = 1; i < pos.size(); i++) { int d = abs(pos[i] - pos[par[i]]); if (u >> d & 1) return false; u |= 1u << d; } return true; }
static void ins(const V& p, int g, V& q) { q = p; for (auto& s : q) if (s >= g) s++; q.push_back(g); }
static bool win(const V& pos, const V& par);   // par may be one longer than pos: the held leaf is the last vertex
static bool answer(const V& pos, const V& par) { // the player to act with par.size() - pos.size() unplaced dots
  int k = par.size() - pos.size(), m = pos.size(); V q, r; if (k <= BUF && win(pos, par)) return true;
  if (k == 1) { for (int g = RE; g <= m; g++) { ins(pos, g, q); if (grace(q, par) && win(q, par)) return true; } return false; }
  // two unplaced dots a = m, b = m + 1
  bool dep = par[m + 1] == m; for (int g = RE; g <= m; g++) { ins(pos, g, q); V pa(par.begin(), par.end() - 1); bool g1 = grace(q, pa); if (g1 && win(q, par)) return true;
    if (!dep) for (int h = RE; h <= m + 1; h++) { ins(q, h, r); if (grace(r, par) && win(r, par)) return true; } }
  return false; }
static bool win(const V& pos, const V& par) { int n = par.size(); if (n >= HN) { if (pos.size() == par.size()) return true; return false; }
  auto key = make_pair(pos, par); auto it = memo.find(key); if (it != memo.end()) return it->second; if ((++nodes & 1023) == 0 && double(clock() - T0) / CLOCKS_PER_SEC > CAP) throw TO();
  vector<int> opt; if (rule == "any") for (int i = 0; i < n; i++) opt.push_back(i); else if (rule == "dfs") for (int i = n - 1;; i = par[i]) { opt.push_back(i); if (i == 0) break; } else for (int i = par[n - 1]; i < n; i++) opt.push_back(i);
  bool w = true; for (int i : opt) { V q = par; q.push_back(i); if (!answer(pos, q)) { w = false; break; } } return memo[key] = w; }
int main(int c, char** a) { rule = a[1]; BUF = atoi(a[2]); int N = atoi(a[3]); RE = c > 4 ? atoi(a[4]) : 0; printf("%s buffer %d rootend %d:", a[1], BUF, RE); T0 = clock(); for (HN = 3; HN <= N; HN++) { memo.clear(); bool w; try { w = win({0, 1}, {0, 0}); } catch (TO&) { printf(" %d:capped", HN); break; } printf(" %d:%s", HN, w ? "win" : "LOSS"); fflush(stdout); if (!w) break; } printf("  (%ld nodes)\n", nodes); }
