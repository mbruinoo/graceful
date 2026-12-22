// spi.cpp MOVES CAP legs... : exact upward closure for one spider (v on slot 0 = centre; two legs = a path). Starts at the star with one leg and applies MOVES; keeps only spiders whose legs still pack into the target.
// s one leaf   p any two leaves   t any three leaves   l loop of length 1 undone (node c of v hung on slot 2c)   L also loops of length 2   M also loops of length 3
// c with p or t: the new nodes may also hang on each other (a leaf and its parent come off together)
// Answer YES (first line, lines met) or NO (closure exhausted), or OPEN when CAP lines are met. Output: legs, answer, number of lines of the target (with ALL=1), lines met.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
struct L { unsigned char m, p[63]; }; // p[c] = slot of the next node towards v
static u64 key(const L& l) { u64 h = l.m; for (int c = 1; c < l.m; c++) h = mix(h * 31 + l.p[c]); return h; }
vector<int> tg; int N, K;
static bool pack(vector<int>& l, size_t i, vector<int>& b) { if (i == l.size()) return true; int last = -1; for (size_t j = 0; j < b.size(); j++) if (b[j] >= l[i] && b[j] != last) { last = b[j]; b[j] -= l[i]; bool r = pack(l, i + 1, b); b[j] += l[i]; if (r) return true; } return false; }
static bool legs(const L& l, vector<int>& g) { int ch[64] = {0}, d[64]; d[0] = 0; for (int c = 1; c < l.m; c++) { ch[l.p[c]]++; d[c] = 0; } for (int c = 1; c < l.m; c++) if (ch[c] > 1) return false; g.clear(); for (int c = 1; c < l.m; c++) if (!ch[c]) { int k = 0, x = c; while (x) { x = l.p[x]; if (++k > 63) return false; } g.push_back(k); } int s = 0; for (int x : g) s += x; if (s != l.m - 1) return false; sort(g.rbegin(), g.rend()); return true; }
map<vector<int>, bool> memo; bool plain;
static bool fits(const vector<int>& g) { auto it = memo.find(g); if (it != memo.end()) return it->second; bool r; if (plain) { r = g.size() <= tg.size(); for (size_t i = 0; r && i < g.size(); i++) r = g[i] <= tg[i]; } else { auto b = tg; auto h = g; r = pack(h, 0, b); } return memo[g] = r; }
int main(int ac, char** av) { string mv = av[1]; long cap = atol(av[2]); auto M = [&](char c) { return mv.find(c) != string::npos; }; for (int i = 3; i < ac; i++) tg.push_back(atoi(av[i])); sort(tg.rbegin(), tg.rend()); N = 1; for (int x : tg) N += x; bool all = getenv("ALL"); plain = !M('l') && !M('L') && !M('M');
  vector<vector<L>> Q(N + 1); vector<unordered_set<u64>> seen(N + 1); long met = 0, goal = 0; vector<int> g; auto put = [&](const L& l) { if (l.m > N) return; if (!legs(l, g) || !fits(g)) return; if (!seen[l.m].insert(key(l)).second) return; Q[l.m].push_back(l); met++; if (g == tg) goal++; };
  L s; memset(&s, 0, sizeof s); s.m = 2; s.p[1] = 0; put(s); bool open = false, chunk = M('c');
  for (int m = 2; m <= N && !open && (all || !goal); m++) { for (size_t qi = 0; qi < Q[m].size(); qi++) { if (met > cap) { open = true; break; } if (goal && !all) break; L l = Q[m][qi]; 
      if (M('l') || M('L') || M('M')) { vector<int> top; for (int c = 1; c < m; c++) if (!l.p[c]) top.push_back(c); bool ch[64] = {0}; for (int c = 1; c < m; c++) ch[l.p[c]] = true;
        for (int c : top) if (2 * c < m && !ch[2 * c]) { L z = l; z.p[c] = 2 * c; put(z); }
        if (M('L') || M('M')) for (int a : top) for (int b : top) if (a < b) for (int w = 0; w < 4; w++) { int u = w & 1 ? a + b : a - b, y = w & 2 ? b + a : b - a; if (u <= 0 || u >= m || y <= 0 || y >= m || ch[u] || ch[y] || u == y) continue; L z = l; z.p[a] = u; z.p[b] = y; put(z); }
        if (M('M')) for (int a : top) for (int b : top) for (int c : top) if (a < b && a < c && b != c) for (int w = 0; w < 8; w++) { int u = w & 1 ? a + b : a - b, y = w & 2 ? b + c : b - c, t = w & 4 ? c + a : c - a; if (u <= 0 || u >= m || y <= 0 || y >= m || t <= 0 || t >= m || ch[u] || ch[y] || ch[t] || u == y || y == t || u == t) continue; L z = l; z.p[a] = u; z.p[b] = y; z.p[c] = t; put(z); } }
      int k = M('t') ? 3 : M('p') ? 2 : 1; // insert j new dots; gp[i] = the new dot goes in front of old slot gp[i] (1..m)
      for (int j = 1; j <= k && m + j <= N; j++) { int gp[3]; function<void(int, int)> rec = [&](int i, int lo) { if (i < j) { for (int q = lo; q <= m; q++) gp[i] = q, rec(i + 1, q); return; }
          int nw[64], ns[3]; { int i2 = 0, o = 0; for (int x = 0; x < m; x++) { while (i2 < j && gp[i2] == x) ns[i2++] = o++; nw[x] = o++; } while (i2 < j) ns[i2++] = o++; } u64 us = 1; L z; memset(&z, 0, sizeof z); z.m = m + j; for (int c = 1; c < m; c++) { int a = nw[c], b = nw[l.p[c]]; u64 bit = 1ULL << abs(a - b); if (us & bit) return; us |= bit; z.p[a] = b; }
          int fr[3], q = 0; for (int d = 1; d < m + j; d++) if (!(us >> d & 1)) fr[q++] = d; int pm[3] = {0, 1, 2}; do { for (int w = 0; w < 1 << j; w++) { bool ok = true; for (int i2 = 0; i2 < j && ok; i2++) { int t = ns[i2] + (w >> i2 & 1 ? 1 : -1) * fr[pm[i2]]; if (t < 0 || t >= m + j) ok = false; else { if (!chunk || t == ns[i2]) for (int e = 0; e < j; e++) if (t == ns[e]) ok = false; z.p[ns[i2]] = t; } } if (ok) put(z); } } while (next_permutation(pm, pm + j)); }; rec(0, 1); }
    } if (m > 3) { Q[m - 3].clear(); Q[m - 3].shrink_to_fit(); seen[m - 3].clear(); } }
  for (int x : tg) printf("%d ", x); printf(" %s %s goal %ld met %ld\n", mv.c_str(), goal ? "YES" : open ? "OPEN" : "NO", goal, met); }
