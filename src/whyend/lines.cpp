// lines.cpp: every graceful line reachable from one edge, for ALL trees at once, by size; class bits T=1 N=2 B=4 A=8 tell in which
// class of moves the line can be built. For each size: number of lines per class, and the rooted trees (S, v) that have no line
// of the class with v on an end dot.   usage: ./lines MAXN [LISTMAX]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
static const int MX = 16; struct L { u8 a[MX]; bool operator==(const L& o) const { return !memcmp(a, o.a, MX); } };   // a[d] = left slot of the bracket of length d
struct H { size_t operator()(const L& x) const { u64 h[2]; memcpy(h, x.a, 16); u64 r = h[0] * 0x9e3779b97f4a7c15ULL ^ (h[1] + 0x7f4a7c15) * 0xbf58476d1ce4e5b9ULL; r ^= r >> 29; r *= 0x94d049bb133111ebULL; return r ^ (r >> 32); } };
typedef unordered_map<L, u8, H> Set;
static L canon(const L& x, int m) { L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[d] = m - 1 - d - x.a[d]; return memcmp(x.a, y.a, MX) <= 0 ? x : y; }
static u64 mix(u64 x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 27; x *= 0x94d049bb133111ebULL; return x ^ (x >> 31); }
static u64 rhash(const vector<vector<int>>& A, int c, int p) { u64 s = 0x1234567; for (int y : A[c]) if (y != p) s += mix(rhash(A, y, c) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static string rstr(const vector<vector<int>>& A, int c, int p) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(rstr(A, y, c)); sort(k.rbegin(), k.rend()); string s = "("; for (auto& x : k) s += x; return s + ")"; }
static void adj(const L& x, int m, vector<vector<int>>& A) { A.assign(m, {}); for (int d = 1; d < m; d++) { A[x.a[d]].push_back(x.a[d] + d); A[x.a[d] + d].push_back(x.a[d]); } }
// all moves out of a line of m dots; cb(new line, class bits allowed for the move, size, slots, parents(new slots))
template <class F> static void moves(const L& x, int m, F cb) {
  int k[MX + 2]; for (int g = 0; g <= m; g++) { int c = 0, mn = 99; for (int d = 1; d < m; d++) if (x.a[d] < g && g <= x.a[d] + d) { c++; mn = min(mn, d); }
    bool sorted = c == 0 || mn == m - c; k[g] = c; if (!sorted) continue; int D = m - c;
    for (int side = 0; side < 2; side++) { int p = side ? g + D - 1 : g - D; if (p < 0 || p >= m) continue;
      L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; a += a >= g; b += b >= g; y.a[b - a] = a; } y.a[D] = min(g, p + (p >= g)); if (D == 0) continue; cb(y, 15, 1, g, -1); } }
  int M = m + 2;
  for (int s0 = 0; s0 < M; s0++) for (int s1 = s0 + 1; s1 < M; s1++) { int A[MX], Bb[MX]; u8 used[MX + 2] = {0}; bool ok = true;
    auto up = [&](int s) { int t = s; if (t >= s0) t++; if (t >= s1) t++; return t; };
    for (int d = 1; d < m && ok; d++) { A[d] = up(x.a[d]); Bb[d] = up(x.a[d] + d); int l = Bb[d] - A[d]; if (used[l]++) ok = false; } if (!ok) continue;
    int e[2], ne = 0; for (int l = 1; l < M; l++) if (!used[l]) e[ne++] = l;
    for (int pr = 0; pr < 2; pr++) for (int sa = -1; sa <= 1; sa += 2) for (int sb = -1; sb <= 1; sb += 2) { int p0 = s0 + sa * e[pr], p1 = s1 + sb * e[1 - pr];
      if (p0 < 0 || p0 >= M || p1 < 0 || p1 >= M || p0 == s1 || p1 == s0) continue;
      L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[Bb[d] - A[d]] = A[d]; y.a[e[pr]] = min(s0, p0); y.a[e[1 - pr]] = min(s1, p1);
      int bits = 8; bool dec = false; for (int o = 0; o < 2; o++) { int q = o ? s0 : s1;   // q = the dot added second; look at the line without it
        int cnt[MX + 1] = {0}, bad = 0, dup = -1, miss = -1, lx = 0, ly = o ? e[pr] : e[1 - pr];
        for (int d = 1; d < M; d++) { int a = y.a[d], b = a + d; if (a == q || b == q) continue; int l = d - (a < q && q < b); cnt[l]++; if (d == (o ? e[1 - pr] : e[pr])) lx = l; }
        for (int l = 1; l <= M - 2; l++) { if (cnt[l] == 1) continue; if (cnt[l] == 2 && dup < 0) dup = l; else if (cnt[l] == 0 && miss < 0) miss = l; else bad++; } if (cnt[M - 1]) bad++;
        if (bad) continue; if (dup < 0 && miss < 0) dec = true; else if (dup >= 0 && miss >= 0) { bits |= 4; if (miss == dup + 1 && lx == dup && ly == dup + 2) bits |= 6; } }
      if (dec) continue;   // two single inserts: reached through the graceful middle line
      cb(y, bits, 2, s0, s1); } } }
#ifndef NOMAIN
int main(int argc, char** argv) { int N = atoi(argv[1]), LM = argc > 2 ? atoi(argv[2]) : 8; vector<Set> S(N + 1); L e; memset(e.a, 0, MX); S[2][e] = 15;
  vector<vector<int>> A; const char* cn[4] = {"T", "N", "B", "A"};
  for (int m = 2; m <= N; m++) {
    array<long, 4> c = {0, 0, 0, 0}; array<unordered_set<u64>, 4> R;
    for (auto& it : S[m]) { adj(it.first, m, A); u64 h0 = rhash(A, 0, -1), h1 = rhash(A, m - 1, -1); for (int b = 0; b < 4; b++) if (it.second >> b & 1) { c[b]++; R[b].insert(h0); R[b].insert(h1); } }
    // all rooted trees on m vertices, from the tree file (every vertex as root)
    unordered_map<u64, string> all; ifstream f("out/trees" + to_string(m) + ".txt"); string ln; while (getline(f, ln)) { for (char& ch : ln) if (ch == '-') ch = ' '; stringstream ss(ln); A.assign(m, {}); int u, v; while (ss >> u >> v) { A[u].push_back(v); A[v].push_back(u); }
      for (int r = 0; r < m; r++) { u64 h = rhash(A, r, -1); if (!all.count(h)) all[h] = rstr(A, r, -1); } }
    printf("m=%d lines", m); for (int b = 0; b < 4; b++) printf(" %s:%ld", cn[b], c[b]); printf("  rooted trees %zu  without a line with the root on an end:", all.size());
    for (int b = 0; b < 4; b++) { long k = 0; string ex; int hist[10] = {0}, shown[10] = {0}; for (auto& r : all) if (!R[b].count(r.first)) { k++; int j = 0; { const string& t = r.second; int dp = 0; for (size_t i = 0; i + 1 < t.size(); i++) { if (dp == 1 && t[i] == '(' && t[i + 1] == ')') j++; dp += t[i] == '(' ? 1 : -1; } } hist[min(j, 9)]++; if (j >= 1 && shown[j]++ < LM) ex += " j" + to_string(j) + r.second; } printf("\n   %s: %ld  by leaf children of the root 0..5: %d %d %d %d %d %d %s", cn[b], k, hist[0], hist[1], hist[2], hist[3], hist[4], hist[5], ex.c_str()); if (all.empty()) break; } printf("\n"); fflush(stdout);
    if (m == N) break;
    for (auto& it : S[m]) moves(it.first, m, [&](const L& y, int bits, int sz, int, int) { if (m + sz <= N && (it.second & bits)) S[m + sz][canon(y, m + sz)] |= it.second & bits; });
    if (m >= 3) Set().swap(S[m]); } }
#endif
