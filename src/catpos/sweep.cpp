// sweep LO HI N0 j < base certificate ("... : open" lines = pairs not known to be good, sizes N0 and up)
// For every word of class S with LO..HI nodes and every node v: is there a usable cut (rules U1-U4 of THEOREM.md) into two pieces with >= N0 nodes that are good?  Separate from base.cpp.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U;
int N0, J; map<pair<int, U>, U> bad; int maxbad = 0;   // word (letters, bits) -> nodes not good
struct T { long words = 0, pairs = 0, miss = 0; vector<string> ex; };
static bool good(U w, int from, int len, int size, int v) { if (size < N0) return false; if (size > maxbad) return true; U b = (w >> from) & (len == 64 ? ~0ull : (1ull << len) - 1); auto it = bad.find({len, b}); return it == bad.end() || !(it->second >> v & 1); }
// v's piece = letters from .. from+len-1 (z interior 0s), v at local step i.  Tight (THEOREM.md, section 3): 1 = at the end away from the cut, 2 = at the cut end
static int tight(U w, int from, int len, int z, int i, bool leaf, bool cut_left) { if (z > 1) return 0; auto at = [&](int k) { return (int)(w >> (from + k) & 1); };
  for (int e = 0; e < 2; e++) { auto a = [&](int k) { return e ? at(len - 1 - k) : at(k); }; int p = e ? len - 1 - i : i; bool here = z == 1 ? (leaf && p == 1 && !a(2)) || (!leaf && p == 0 && !a(0) && !a(1)) || (leaf && p == 0 && !a(1)) : leaf && p == 0; if (here) return (e == 0) == cut_left ? 2 : 1; } return 0; }
static void look(U w, int L, int n, T& t) {
  t.words++; int A[2][66], one[66], zer[66]; A[0][0] = A[1][0] = one[0] = zer[0] = 0;
  for (int i = 0; i < L; i++) { int o = w >> i & 1; A[i & 1][i + 1] = A[i & 1][i] + 1; A[1 - (i & 1)][i + 1] = A[1 - (i & 1)][i] + o; one[i + 1] = one[i] + o; zer[i + 1] = zer[i] + (!o && i && i < L - 1); }
  for (int i = 0; i < L; i++) for (int leaf = 0; leaf <= (int)(w >> i & 1); leaf++) { t.pairs++; int R = (i + leaf) & 1, v0 = !leaf && !(w >> i & 1) && i && i < L - 1; bool ok = false; int seen = -1;
    for (int h = 0; h < L && !ok; h++) { int c = L / 2 + (h & 1 ? -(h + 1) / 2 : h / 2); if (c < 2 || c > L - 2) continue; bool in_y = i > c, in_x = i <= c - 2; if (!in_x && !in_y) continue;
      int P = (c - 1) & 1, Q = 1 - P, sx = A[0][c] + A[1][c], sy = n - sx; if (sx < N0 || sy < N0) continue; int rx = A[R][c], ry = A[R][L] - rx, px = A[P][c], qy = A[Q][L] - A[Q][c];
      if (in_y ? (rx > ry || qy - px > J) : (rx < ry || px - qy > J)) continue;
      if (A[0][c] < J || A[1][c] < J || A[0][L] - A[0][c] < J || A[1][L] - A[1][c] < J) continue;
      if (!(w >> (c - 1) & 1) && ((w & 1) || (v0 && i < c - 1)) && zer[c - 1] - (v0 && i < c - 1) == 0) continue;
      if (!(w >> c & 1) && ((w >> (L - 1) & 1) || (v0 && i > c)) && zer[L] - zer[c + 1] - (v0 && i > c) == 0) continue;
      int lx = one[c]; int k; bool other; // k: 0, 1 tight at the outer end, 2 tight at the cut
      if (in_y) { if (!good(w, 0, c, sx, c - 1) || !good(w, c, L - c, sy, leaf ? L - c + one[i] - lx : i - c)) continue; k = tight(w, c, L - c, zer[L] - zer[c + 1], i - c, leaf, true); if (k && !(w >> c & 1)) continue; other = zer[c - 1] > 0; }
      else { if (!good(w, c, L - c, sy, 0) || !good(w, 0, c, sx, leaf ? c + one[i] : i)) continue; k = tight(w, 0, c, zer[c - 1], i, leaf, false); if (k && !(w >> (c - 1) & 1)) continue; other = zer[L] - zer[c + 1] > 0; }
      if (!k || other) ok = true; else if (k == 1) { if (seen >= 0 && seen != rx) ok = true; seen = rx; } }
    if (!ok) { t.miss++; if (t.ex.size() < 3) { string s; for (int k = 0; k < L; k++) s += char('0' + (w >> k & 1)); t.ex.push_back(s + ":" + to_string(i) + (leaf ? "leaf" : "")); } } } }
// all words: letters i = 1.. ; e = parity of interior 0s (-1 not yet fixed)
static void grow(U w, int L, int n, int e, int N, T& t) { if (n == N) { look(w, L, n, t); return; } if (n + 2 <= N) grow(w | 1ull << L, L + 1, n + 2, e, N, t); if (n + 1 == N) { look(w, L + 1, N, t); return; } if (L == 0) grow(w, 1, 1, e, N, t); else if (e < 0 || e == (L & 1)) grow(w, L + 1, n + 1, L & 1, N, t); }
int main(int c, char** a) { int LO = atoi(a[1]), HI = atoi(a[2]); N0 = atoi(a[3]); J = atoi(a[4]); string l; long nb = 0; while (getline(cin, l)) { if (l.size() < 4 || l.substr(l.size() - 4) == "none" ? l.empty() : l.substr(l.size() - 4) != "open") continue; istringstream is(l); string w; int v; is >> w >> v; U b = 0; int n = w.size(); for (size_t i = 0; i < w.size(); i++) if (w[i] == '1') b |= 1ull << i, n++; if (n < N0) continue; U& m = bad[{(int)w.size(), b}]; nb += !(m >> v & 1); m |= 1ull << v; maxbad = max(maxbad, n); }
  printf("pairs not known to be good: %ld, largest size %d\n", nb, maxbad);
  for (int N = LO; N <= HI; N++) { struct S { U w; int L, n, e; }; vector<S> st{{0, 0, 0, -1}}; for (int d = 0; d < 14; d++) { vector<S> s2; for (auto& s : st) { s2.push_back({s.w | 1ull << s.L, s.L + 1, s.n + 2, s.e}); if (s.L == 0) s2.push_back({0, 1, 1, -1}); else if (s.e < 0 || s.e == (s.L & 1)) s2.push_back({s.w, s.L + 1, s.n + 1, s.L & 1}); } st = s2; }
    T tot;
#pragma omp parallel for schedule(dynamic)
    for (size_t i = 0; i < st.size(); i++) { T t; grow(st[i].w, st[i].L, st[i].n, st[i].e, N, t);
#pragma omp critical
      { tot.words += t.words; tot.pairs += t.pairs; tot.miss += t.miss; for (auto& x : t.ex) if (tot.ex.size() < 3) tot.ex.push_back(x); } }
    printf("n=%d words %ld pairs %ld without a usable cut into good pieces %ld", N, tot.words, tot.pairs, tot.miss); for (auto& x : tot.ex) printf(" %s", x.c_str()); puts(""); fflush(stdout); } }
