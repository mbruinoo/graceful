// Reader B, lobster tails. Trees of words, tests from the definition, the word list, the count mod 2 in the form of section 2.
// Shares no code with src/lobster/ or tools/meet/referee/work_lobster_tails_A/.
#pragma once
#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <mutex>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <thread>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef vector<int> V;
// Nodes are numbered step by step: spine node, then its leaf, or the middle and the end of its leg.
struct Lob {
  string w; int L, n; V step, side, first, deg, size; vector<pair<int,int>> edge;   // side of a spine node = parity of its step
  explicit Lob(const string& word) : w(word), L(word.size()), n(0), first(word.size()), size(2, 0) {
    for (int i = 0; i < L; i++) {
      first[i] = n; int k = 1 + w[i] - '0';
      for (int j = 0; j < k; j++) { step.push_back(i); side.push_back((i + j) & 1); size[(i + j) & 1]++; if (j) edge.push_back({n + j - 1, n + j}); }
      if (i) edge.push_back({first[i - 1], n});
      n += k; }
    deg.assign(n, 0); for (auto& e : edge) deg[e.first]++, deg[e.second]++; }
  int begin() const { return 0; }
  int end() const { return first[L - 1]; }
  int G() const { return size[(L - 1) & 1]; } };   // nodes on the side of the last spine node
inline int count(const string& w) { int n = 0; for (char c : w) n += 1 + c - '0'; return n; }
// From the definition of a graceful labelling: numbers 0..n-1 once each, differences 1..n-1 once each; and one number s with every
// edge joining a number < s to a number >= s (alpha); and the two spine ends on places p, q.
inline bool holds(const Lob& T, const V& f, int p, int q) {
  if ((int)f.size() != T.n) return false;
  int A = T.size[0], n = T.n; V num(n), seen(n, 0), diff(n, 0);
  for (int v = 0; v < n; v++) { if (f[v] < 0 || f[v] >= T.size[T.side[v]]) return false; num[v] = T.side[v] ? n - 1 - f[v] : f[v]; if (seen[num[v]]++) return false; }
  for (auto& e : T.edge) { int a = min(num[e.first], num[e.second]), b = max(num[e.first], num[e.second]); if (a >= A || b < A || diff[b - a]++) return false; }
  return f[T.begin()] == p && f[T.end()] == q; }
// tail words with n nodes: at most 3 steps, 2 0 2 0 .. or 0 2 0 2 .. of at least 4 steps, at most 3 steps; no 0 0 0
inline vector<string> tails(int n) {
  vector<string> ends{""}; for (size_t i = 0; i < ends.size(); i++) if (ends[i].size() < 3) for (char c : {'0', '1', '2'}) { string s = ends[i] + c; ends.push_back(s); }
  set<string> all; for (auto& a : ends) for (auto& e : ends) for (int b = 0; b < 2; b++) { string m = a; int need = n - count(a) - count(e), k = 0; for (; need > 0; k++) { char c = (k + b) & 1 ? '2' : '0'; m += c; need -= 1 + c - '0'; }
    if (need == 0 && k >= 4 && (m += e).find("000") == string::npos) all.insert(m); }
  return vector<string>(all.begin(), all.end()); }
// Where a longest alternating stretch 0 2 0 2 .. starts, and its length (the body, perhaps with some steps of the ends).
inline pair<int,int> body(const string& w) { int b = 0, l = 0; for (int s = 0; s < (int)w.size(); s++) { if (w[s] == '1') continue; int e = s; while (e + 1 < (int)w.size() && w[e] + w[e + 1] == '0' + '2') e++; if (e - s + 1 > l) l = e - s + 1, b = s; } return {b, l}; }
inline string longer(const string& w) { int b = body(w).first; return w.substr(0, b + 2) + w.substr(b, 2) + w.substr(b, 2) + w.substr(b + 2); }
inline string shorter(const string& w) { auto b = body(w); if (b.second < 8) return ""; return w.substr(0, b.first) + w.substr(b.first + 4); }
// Section 2. Known: the two ends; forced nodes. Side X carries the legs' ends in the body, side Y their middles.
// Excluded = every two-node on X known, every node with 1 or 3 neighbours on Y known, and the sum of all their places is wrong mod 2.
inline bool excluded(const Lob& T, int p, int q) {
  V known(T.n, -1); known[T.begin()] = p; known[T.end()] = q;
  for (int e = 0; e < 2; e++) { int i = e ? T.L - 1 : 0, dir = e ? -1 : 1, v = T.first[i], pl = e ? q : p; if (T.w[i] != '0') continue;
    for (int top = 0; top < 2; top++) if (pl == (top ? T.size[T.side[v]] - 1 : 0)) for (int k = 1, u; k < T.L; k++) { u = T.first[i + dir * k]; known[u] = top ? T.size[T.side[u]] - 1 - k / 2 : k / 2; if (T.deg[u] != 2) break; } }
  auto b = body(T.w); int X = (T.w[b.first] == '2' ? b.first : b.first + 1) & 1, Y = 1 - X; long sum = 0;
  for (int v = 0; v < T.n; v++) if ((T.side[v] == X) == (T.deg[v] == 2)) { if (known[v] < 0) return false; sum += known[v]; }
  long y = T.size[Y]; return (sum - y * (y - 1) / 2 - (T.size[0] - 1L) * (T.size[1] - 1L)) & 1; }
// the pairs of the statement
inline bool asked(const Lob& T, int p, int q) { int P = T.size[0] - 1 - p, Q = T.G() - 1 - q; return p >= 0 && q >= 0 && P >= 0 && Q >= 0 && (min(p, q) <= 2 || min(P, Q) <= 2) && max(p, q) >= 4 && max(P, Q) >= 4 && !((T.L & 1) && p == q); }
// every alpha-labelling, by growing sum; met: for each pair of places of the two ends one of them
struct All { const Lob& T; vector<V> nb; V f; vector<char> occ[2], use; long found; map<pair<int,int>,V> met;
  All(const Lob& t) : T(t), nb(t.n), f(t.n, -1), use(t.n, 0), found(0) { occ[0].assign(t.size[0], 0); occ[1].assign(t.size[1], 0); for (auto& e : t.edge) nb[e.first].push_back(e.second), nb[e.second].push_back(e.first); }
  bool put(int v, int x, V& u) { int s = T.side[v]; if (x < 0 || x >= T.size[s] || occ[s][x]) return false; occ[s][x] = 1; f[v] = x; u.push_back(-1 - v); for (int y : nb[v]) if (f[y] >= 0) { int z = x + f[y]; if (z >= T.n - 1 || use[z]) return false; use[z] = 1; u.push_back(z); } return true; }
  void undo(V& u) { for (; !u.empty(); u.pop_back()) { int e = u.back(); if (e >= 0) use[e] = 0; else { int v = -1 - e; occ[T.side[v]][f[v]] = 0; f[v] = -1; } } }
  void go(int t) { while (t < T.n - 1 && use[t]) t++; if (t == T.n - 1) { found++; int p = f[T.begin()], q = f[T.end()]; met.insert({{p, q}, f}); return; }
    V u; for (auto& e : T.edge) { int a = e.first, b = e.second; if (T.side[a]) swap(a, b); if (f[a] >= 0 && f[b] >= 0) continue;
      if (f[a] >= 0) { if (put(b, t - f[a], u)) go(t + 1); undo(u); } else if (f[b] >= 0) { if (put(a, t - f[b], u)) go(t + 1); undo(u); } else for (int x = 0; x <= t; x++) { if (put(a, x, u) && put(b, t - x, u)) go(t + 1); undo(u); } } } };
