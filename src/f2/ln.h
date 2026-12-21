// ln.h: lines of a given rooted tree (v = dot 0 on slot 0), up to 62 dots. a[d] = left slot of the bracket of length d.
#include <bits/stdc++.h>
#include <atomic>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8; typedef vector<vector<int>> VV;
static const int MX = 63;
struct L { u8 m; u8 a[MX]; L() { memset(this, 0, sizeof *this); } bool operator==(const L& o) const { return !memcmp(this, &o, sizeof *this); } bool operator<(const L& o) const { return memcmp(this, &o, sizeof *this) < 0; } };
struct LH { size_t operator()(const L& x) const { u64 h = 1469598103934665603ULL; u64 w[8]; memcpy(w, &x, 64); for (u64 q : w) { h ^= q; h *= 0x9e3779b97f4a7c15ULL; h ^= h >> 29; } return h; } };
static VV parse(const string& t) { VV A; vector<int> st; for (char ch : t) if (ch == '(') { A.push_back({}); int id = A.size() - 1; if (!st.empty()) { A[id].push_back(st.back()); A[st.back()].push_back(id); } st.push_back(id); } else if (ch == ')') st.pop_back(); return A; }
static VV adj(const L& x) { VV A(x.m); for (int d = 1; d < x.m; d++) { A[x.a[d]].push_back(x.a[d] + d); A[x.a[d] + d].push_back(x.a[d]); } return A; }
static string show(const L& x) { string s; for (int d = 1; d < x.m; d++) s += (d > 1 ? " " : "") + to_string(x.a[d]) + "-" + to_string(x.a[d] + d); return s; }
static string canon(const VV& A, int c, int p) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(canon(A, y, c)); sort(k.rbegin(), k.rend()); string s = "("; for (auto& x : k) s += x; return s + ")"; }
// tree string with one dot marked, for orbits
static string canonm(const VV& A, int c, int p, int w) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(canonm(A, y, c, w)); sort(k.rbegin(), k.rend()); string s = c == w ? "[" : "("; for (auto& x : k) s += x; return s + (c == w ? "]" : ")"); }
static bool cut(const L& x, u64 mask, L& y) { int k = __builtin_popcountll(mask), m = x.m; y = L(); y.m = m - k; int up[MX + 1], c = 0; for (int s = 0; s < m; s++) { up[s] = s - c; c += mask >> s & 1; } u64 used = 0;
  for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; if ((mask >> a & 1) || (mask >> b & 1)) continue; int l = up[b] - up[a]; if (l < 1 || l >= m - k || (used >> l & 1)) return false; used |= 1ULL << l; y.a[l] = up[a]; } return true; }
static vector<int> leaves(const L& x) { int dg[MX + 1] = {0}; for (int d = 1; d < x.m; d++) dg[x.a[d]]++, dg[x.a[d] + d]++; vector<int> r; for (int s = 1; s < x.m; s++) if (dg[s] == 1) r.push_back(s); return r; }
// class A, v pinned to slot 0 (README 27): some single or two-leaf peel leads to a buildable line. long budget: gives up (returns 2) when spent
struct Build { unordered_map<L, u8, LH> memo; long left = 1L << 60;
  int go(const L& x) { if (x.m <= 2) return 1; auto it = memo.find(x); if (it != memo.end()) return it->second; if (--left < 0) return 2; vector<int> lf = leaves(x); L y; int r = 0;
    for (int s : lf) if (cut(x, 1ULL << s, y)) { int q = go(y); if (q == 1) { r = 1; break; } if (q == 2) r = 2; }
    if (r != 1) for (size_t i = 0; i < lf.size() && r != 1; i++) for (size_t j = i + 1; j < lf.size(); j++) if (cut(x, 1ULL << lf[i] | 1ULL << lf[j], y)) { int q = go(y); if (q == 1) { r = 1; break; } if (q == 2) r = 2; }
    if (r != 2) memo[x] = r; return r; } };
// all graceful lines of T with dot 0 on slot 0. Skeleton (dot 0 and the dots of degree > 1) first, then the leaf brackets, longest first.
struct Lines { VV T; int n; vector<int> sk, cap, hubcap, slot; set<L> out; vector<int> at; L cur; u64 us = 0, ul = 0; size_t limit = 1u << 30;
  Lines(const VV& t) : T(t), n(t.size()) { at.assign(n, -1); vector<int> q = {0}, pa(n, -1); for (size_t i = 0; i < q.size(); i++) for (int y : T[q[i]]) if (y != pa[q[i]]) { pa[y] = q[i]; if (T[y].size() > 1) q.push_back(y); } sk = q; par = pa; for (int c : sk) { int k = 0; for (int y : T[c]) if (T[y].size() == 1 && y != 0) k++; hubcap.push_back(k); } }
  vector<int> par;
  void leaf(int d) { while (d > 0 && (ul >> d & 1)) d--; if (d == 0) { out.insert(cur); return; } if (out.size() > limit) return;
    for (size_t i = 0; i < sk.size(); i++) if (hubcap[i]) for (int e = -1; e <= 1; e += 2) { int s = at[sk[i]] + e * d; if (s < 0 || s >= n || (us >> s & 1)) continue; us |= 1ULL << s; hubcap[i]--; cur.a[d] = min(s, at[sk[i]]); leaf(d - 1); us &= ~(1ULL << s); hubcap[i]++; } }
  void skel(size_t i) { if (i == sk.size()) { leaf(n - 1); return; } int p = at[par[sk[i]]]; for (int s = 1; s < n; s++) { int d = abs(s - p); if ((us >> s & 1) || !d || (ul >> d & 1)) continue; at[sk[i]] = s; us |= 1ULL << s; ul |= 1ULL << d; cur.a[d] = min(s, p); skel(i + 1); us &= ~(1ULL << s); ul &= ~(1ULL << d); } }
  void run() { cur.m = n; at[0] = 0; us = 1; skel(1); } };
