// Shared helpers for src/defect: lines = trees drawn on slots 0..m-1 (a labelling up to automorphism).
#pragma once
#include <vector>
#include <string>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
#include <cstdio>
#include "../treegen.h"
using namespace std;
typedef unsigned long long u64;
const int MX = 16;

struct Line { int m; int a[MX], b[MX]; };          // m-1 edges (a[i], b[i]) on slots

static inline int defectOf(const int* A, const int* B, int m) {
  int c[MX] = {0}; int miss = 0;
  for (int i = 0; i < m - 1; i++) c[abs(A[i] - B[i])]++;
  for (int d = 1; d < m; d++) if (!c[d]) miss++;
  return miss;
}

// canonical string of a free tree given adjacency (AHU from centre)
static string canonRooted(const vector<vector<int>>& adj, int v, int p) {
  vector<string> ch; for (int w : adj[v]) if (w != p) ch.push_back(canonRooted(adj, w, v));
  sort(ch.begin(), ch.end()); string s = "("; for (auto& x : ch) s += x; s += ")"; return s;
}
static string canonFree(const vector<vector<int>>& adj) {
  int n = adj.size(); if (n == 1) return "()";
  vector<int> deg(n), leaves; int rem = n;
  for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) leaves.push_back(i); }
  while (rem > 2) { vector<int> nl; for (int v : leaves) { rem--; for (int w : adj[v]) if (--deg[w] == 1) nl.push_back(w); } leaves = nl; }
  if (leaves.size() == 1) return canonRooted(adj, leaves[0], -1);
  int u = leaves[0], v = leaves[1];
  string su = canonRooted(adj, u, v), sv = canonRooted(adj, v, u);
  if (su > sv) swap(su, sv); return "[" + su + sv + "]";
}
static string canonLine(const int* A, const int* B, int m) {
  vector<vector<int>> adj(m); for (int i = 0; i < m - 1; i++) { adj[A[i]].push_back(B[i]); adj[B[i]].push_back(A[i]); }
  return canonFree(adj);
}
// all trees on m vertices: canonical -> index, and parent arrays
struct TreeIndex {
  unordered_map<string, int> id; vector<vector<int>> par;
  TreeIndex(int m) {
    if (m == 2) { vector<vector<int>> adj(2); adj[0] = {1}; adj[1] = {0}; id[canonFree(adj)] = 0; par.push_back({-1, 0}); return; }
    TreeGen g(m); vector<int> p;
    while (g.next()) { g.parents(p); vector<vector<int>> adj(m);
      for (int i = 1; i < m; i++) { adj[i].push_back(p[i]); adj[p[i]].push_back(i); }
      id[canonFree(adj)] = par.size(); par.push_back(p); }
  }
};
// key of a line: parent of each slot when rooted at slot 0, 4 bits each
static u64 lineKey(const int* A, const int* B, int m) {
  int head[MX], nxt[2 * MX], to[2 * MX], e = 0; for (int i = 0; i < m; i++) head[i] = -1;
  for (int i = 0; i < m - 1; i++) { to[e] = B[i]; nxt[e] = head[A[i]]; head[A[i]] = e++; to[e] = A[i]; nxt[e] = head[B[i]]; head[B[i]] = e++; }
  int par[MX], st[MX], sp = 0; par[0] = 0; for (int i = 1; i < m; i++) par[i] = -1; st[sp++] = 0;
  while (sp) { int v = st[--sp]; for (int k = head[v]; k >= 0; k = nxt[k]) { int w = to[k]; if (par[w] < 0 && w != 0) { par[w] = v; st[sp++] = w; } } }
  u64 key = 0; for (int i = 1; i < m; i++) key |= (u64)par[i] << (4 * (i - 1)); return key;
}
static void keyToLine(u64 key, int m, int* A, int* B) { for (int i = 1; i < m; i++) { A[i - 1] = (key >> (4 * (i - 1))) & 15; B[i - 1] = i; } }
