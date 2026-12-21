// big.h: shard.h's pieces for one given rooted tree, up to 24 dots. A line is the array a[d] = left slot of the bracket of length d; v on slot 0.
#include <bits/stdc++.h>
#include <atomic>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8; typedef unsigned int u32; typedef vector<vector<int>> VV;
static const int MX = 24; struct L { u8 a[MX]; bool operator==(const L& o) const { return !memcmp(a, o.a, MX); } };
static u64 mix(u64 x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 27; x *= 0x94d049bb133111ebULL; return x ^ (x >> 31); }
struct H { size_t operator()(const L& x) const { u64 h[3]; memcpy(h, x.a, 24); return mix(h[0] + 0x9e3779b97f4a7c15ULL * mix(h[1] + 0x7f4a7c15 * mix(h[2] + 1))); } };
typedef unordered_map<L, u8, H> Set;
static void adj(const L& x, int m, VV& A) { A.assign(m, {}); for (int d = 1; d < m; d++) { A[x.a[d]].push_back(x.a[d] + d); A[x.a[d] + d].push_back(x.a[d]); } }
static string show(const L& x, int m) { string s; for (int d = 1; d < m; d++) s += (d > 1 ? " " : "") + to_string(x.a[d]) + "-" + to_string(x.a[d] + d); return s; }
// all class-A moves that keep slot 0; cb(new line, size of move, new slots s0, s1 (-1))
template <class F> static void moves(const L& x, int m, F cb) {
  for (int g = 1; g <= m; g++) { int c = 0, mn = 99; for (int d = 1; d < m; d++) if (x.a[d] < g && g <= x.a[d] + d) { c++; mn = min(mn, d); } if (!(c == 0 || mn == m - c)) continue; int D = m - c;
    for (int side = 0; side < 2; side++) { int p = side ? g + D - 1 : g - D; if (p < 0 || p >= m) continue; L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; a += a >= g; b += b >= g; y.a[b - a] = a; } y.a[D] = min(g, p + (p >= g)); cb(y, 1, g, -1); } }
  int M = m + 2; for (int s0 = 1; s0 < M; s0++) for (int s1 = s0 + 1; s1 < M; s1++) { int A[MX], B[MX]; u32 used = 0; bool ok = true; auto up = [&](int s) { int t = s; if (t >= s0) t++; if (t >= s1) t++; return t; };
    for (int d = 1; d < m && ok; d++) { A[d] = up(x.a[d]); B[d] = up(x.a[d] + d); int l = B[d] - A[d]; if (used >> l & 1) ok = false; used |= 1u << l; } if (!ok) continue; int e[2], ne = 0; for (int l = 1; l < M; l++) if (!(used >> l & 1)) e[ne++] = l;
    for (int pr = 0; pr < 2; pr++) for (int sa = -1; sa <= 1; sa += 2) for (int sb = -1; sb <= 1; sb += 2) { int p0 = s0 + sa * e[pr], p1 = s1 + sb * e[1 - pr]; if (p0 < 0 || p0 >= M || p1 < 0 || p1 >= M || p0 == s1 || p1 == s0) continue;
      L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[B[d] - A[d]] = A[d]; y.a[e[pr]] = min(s0, p0); y.a[e[1 - pr]] = min(s1, p1); cb(y, 2, s0, s1); } } }
static bool cut(const L& x, int m, int mask, int k, L& y) { memset(y.a, 0, MX); int up[MX + 1], c = 0; for (int s = 0; s < m; s++) { up[s] = s - c; c += mask >> s & 1; } u32 used = 0;
  for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; if ((mask >> a & 1) || (mask >> b & 1)) continue; int l = up[b] - up[a]; if (l < 1 || l >= m - k || (used >> l & 1)) return false; used |= 1u << l; y.a[l] = up[a]; } return true; }
struct Tr { VV AD; u64 HV[MX + 1]; int PAR[MX + 1];
  u64 dfsh(int c, int p) { u64 s = 0x1234567; PAR[c] = p; for (int y : AD[c]) if (y != p) s += mix(dfsh(y, c) + 0x9e3779b97f4a7c15ULL); HV[c] = s; return mix(s); }
  u64 marked(int w) { u64 old = mix(HV[w]), nw = mix(HV[w] ^ 0x5bd1e995a7c3f1ULL); int c = w; while (PAR[c] >= 0) { int p = PAR[c]; u64 s = HV[p] - mix(old + 0x9e3779b97f4a7c15ULL) + mix(nw + 0x9e3779b97f4a7c15ULL); old = mix(HV[p]); nw = mix(s); c = p; } return nw; }
  string mstr(int c, int p, int w) { vector<string> k; for (int y : AD[c]) if (y != p) k.push_back(mstr(y, c, w)); sort(k.rbegin(), k.rend()); string s = c == w ? "[" : "("; for (auto& x : k) s += x; return s + (c == w ? "]" : ")"); } };
// tree from a bracket string such as (()()((())(()))); dot 0 is the root
static VV parse(const string& t) { VV A; vector<int> st; for (char ch : t) if (ch == '(') { A.push_back({}); int id = A.size() - 1; if (!st.empty()) { A[id].push_back(st.back()); A[st.back()].push_back(id); } st.push_back(id); } else if (ch == ')') st.pop_back(); return A; }
// does the rooted tree (S, 0) embed in the rooted tree (T, 0), root to root, children to children?
struct Emb { const VV& T; vector<int> tp; unordered_map<u64, bool> memo; Emb(const VV& t) : T(t), tp(t.size(), -1) { vector<int> q = {0}; for (size_t i = 0; i < q.size(); i++) for (int y : T[q[i]]) if (y != tp[q[i]]) { tp[y] = q[i]; q.push_back(y); } }
  bool sub(const VV& S, int s, int ps, int t) { vector<int> cs, ct; for (int y : S[s]) if (y != ps) cs.push_back(y); for (int y : T[t]) if (y != tp[t]) ct.push_back(y); if (cs.empty()) return true; if (cs.size() > ct.size()) return false;
    VV can(cs.size()); for (size_t i = 0; i < cs.size(); i++) { for (size_t j = 0; j < ct.size(); j++) if (sub(S, cs[i], s, ct[j])) can[i].push_back(j); if (can[i].empty()) return false; }
    vector<int> mt(ct.size(), -1); for (size_t i = 0; i < cs.size(); i++) { vector<char> vis(ct.size(), 0); function<bool(int)> aug = [&](int u) { for (int j : can[u]) if (!vis[j]) { vis[j] = 1; if (mt[j] < 0 || aug(mt[j])) { mt[j] = u; return true; } } return false; }; if (!aug(i)) return false; } return true; }
  bool ok(Tr& S) { u64 h = S.dfsh(0, -1); auto i = memo.find(h); if (i != memo.end()) return i->second; return memo[h] = sub(S.AD, 0, -1, 0); } };
// all class-A lines of all sizes that embed in T. LV[m] = lines on m dots
static bool allLines(const VV& T, vector<Set>& LV, size_t cap = 30000000) { int n = T.size(); Emb E(T); LV.assign(n + 1, {}); L e; memset(e.a, 0, MX); LV[2][e] = 1; Tr S; size_t tot = 0;
  for (int m = 2; m < n; m++) { tot += LV[m].size(); if (tot > cap) return false; for (auto& it : LV[m]) moves(it.first, m, [&](const L& y, int sz, int, int) { if (m + sz > n || LV[m + sz].count(y)) return; adj(y, m + sz, S.AD); if (E.ok(S)) LV[m + sz][y] = 1; }); if (m >= 3 && m < n - 2) Set().swap(LV[m]); } return true; }
