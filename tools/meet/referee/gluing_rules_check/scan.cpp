// Referee A: counts on all rooted trees (trees read as parent lists from trees.py).
//   ./scan MODE < trees   ; modes: rows, pairs, holes
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
struct Tree { int n, m, q; vector<int> p; bool star; vector<int> kids; };
static int N, f[32]; static u64 usedV, usedL, wantL; static long long cnt; static const int *par; static bool stopFirst;
static int base_, top_;
// identical sibling subtrees: when only existence is asked, their numbers may be taken in increasing order
static int twin[32];
static vector<long long> *alpha; // if set, each labelling found is also filed by its low maximum
static bool go(int i) {
  if (i == N) {
    cnt++;
    if (alpha) { int lo = 0, hi = 99; for (int j = 1; j < N; j++) { int x = f[j], y = f[par[j]]; lo = max(lo, min(x, y)); hi = min(hi, max(x, y)); } if (lo < hi) (*alpha)[lo]++; }
    return stopFirst;
  }
  for (int v = base_; v <= top_; v++) {
    if (usedV >> v & 1) continue;
    if (twin[i] >= 0 && v < f[twin[i]]) continue;
    int d = abs(v - f[par[i]]);
    if (!(wantL >> d & 1) || (usedL >> d & 1)) continue;
    f[i] = v; usedV |= 1ULL << v; usedL |= 1ULL << d;
    bool r = go(i + 1);
    usedV &= ~(1ULL << v); usedL &= ~(1ULL << d);
    if (r) return true;
  }
  return false;
}
// root on 0, the m other nodes on k+1..k+m (that is Z_k), lengths = the set want
static long long run(const Tree &t, int k, u64 want, bool first) {
  N = t.n; par = t.p.data(); f[0] = 0; usedV = usedL = 0; wantL = want; cnt = 0; stopFirst = first;
  {
    vector<string> code(t.n); vector<vector<string>> ch(t.n);
    for (int i = t.n - 1; i >= 0; i--) { sort(ch[i].begin(), ch[i].end()); code[i] = "("; for (auto &c : ch[i]) code[i] += c; code[i] += ")"; if (i) ch[t.p[i]].push_back(code[i]); }
    for (int i = 1; i < t.n; i++) { twin[i] = -1; for (int j = i - 1; j >= 1; j--) if (t.p[j] == t.p[i] && code[j] == code[i]) { twin[i] = j; break; } }
    twin[0] = -1;
  }
  base_ = k + 1; top_ = k + t.m; if (top_ > 62) return 0;
  long long fac = 1;
  for (int i = 1; i < t.n; i++) { int r = 1; for (int j = twin[i]; j >= 1; j = twin[j]) r++; fac *= r; }
  go(1);
  if (alpha) for (auto &a : *alpha) a *= fac;
  return cnt * fac;
}
static u64 full(int m) { u64 w = 0; for (int d = 1; d <= m; d++) w |= 1ULL << d; return w; }
int main(int argc, char **argv) {
  string mode = argv[1]; map<int, vector<Tree>> T; int n;
  while (cin >> n) {
    Tree t; t.n = n; t.m = n - 1; t.p.resize(n);
    for (int i = 0; i < n; i++) cin >> t.p[i];
    t.q = 0; for (int i = 1; i < n; i++) if (t.p[i] == 0) t.q++;
    t.star = (t.q == t.m);
    T[n].push_back(t);
  }
  if (mode == "rows") {
    for (auto &[n, v] : T) {
      int m = n - 1; if (m < 1) continue;
      int nz = 0, nonstar = 0, z1fail = 0, item5fail = 0, push1 = 0, item5need = 0;
      for (auto &t : v) {
        bool z = run(t, 0, full(m), true) > 0; nz += z;
        bool z1 = m >= 1 && run(t, 1, full(m), true) > 0;
        if (z && z1) push1++;
        if (!t.star) { nonstar++; if (t.q <= m - 1 && !z1) z1fail++; }
        if (z && !t.star) {
          item5need++; bool any = z1;
          for (int k = 2; !any && k <= m - t.q; k++) any = run(t, k, full(m), true) > 0;
          if (!any) item5fail++;
        }
      }
      printf("n=%2d rooted=%zu Z>=1: %d ; not star: %d ; item 5 fails: %d of %d ; Z_1=0 though k=1 fits: %d of %d ; Z>=1 and Z_1>=1: %d of %d\n",
             n, v.size(), nz, nonstar, item5fail, item5need, z1fail, nonstar, push1, nz);
      fflush(stdout);
    }
  } else if (mode == "pairs") {
    // Z, Z_k, a_k for every tree with at most 12 nodes
    struct C { long long Z; vector<long long> Zk, a; };
    map<int, vector<C>> D;
    for (auto &[n, v] : T) {
      if (n < 2 || n > 12) continue; int m = n - 1;
      for (auto &t : v) {
        C c; c.Zk.assign(m + 1, 0); c.a.assign(m + 1, 0);
        for (int k = 1; k <= m - t.q; k++) c.Zk[k] = run(t, k, full(m), false);
        alpha = &c.a; c.Z = run(t, 0, full(m), false); alpha = nullptr; c.Zk[0] = c.Z;
        D[n].push_back(c);
      }
    }
    for (int total = 4; total <= 13; total++) {
      long long pairs = 0, ok = 0, prod = 0;
      for (int a = 2; a <= total - 1; a++) {
        int b = total + 1 - a; if (b < 2 || a > b) continue;
        if (!D.count(a) || !D.count(b)) continue;
        for (size_t i = 0; i < D[a].size(); i++) for (size_t j = (a == b ? i : 0); j < D[b].size(); j++) {
          C &x = D[a][i], &y = D[b][j];
          if (!x.Z || !y.Z) continue;
          long long s1 = 0, s2 = 0;
          for (int k = 0; k < (int)y.a.size() && k < (int)x.Zk.size(); k++) s1 += y.a[k] * x.Zk[k];
          for (int k = 0; k < (int)x.a.size() && k < (int)y.Zk.size(); k++) s2 += x.a[k] * y.Zk[k];
          pairs++; if (s1 || s2) ok++; if (max(s1, s2) >= x.Z * y.Z) prod++;
        }
      }
      printf("glued tree on %2d nodes: pairs with Z(T),Z(S)>=1: %lld ; pushing one way or the other: %lld ; bound >= Z(T)Z(S): %lld\n", total, pairs, ok, prod);
    }
  } else {
    // pushing with S not alpha: T needs lengths {1..m} minus H plus H+m, root on -k, k >= max H
    for (auto &[n, v] : T) {
      int m = n - 1; if (m < 1 || n > 9) continue;
      int one[10] = {0}, two[10][10] = {{0}}, oneAtK[10] = {0}, anyOne = 0, allOne = 0, noOne = 0, anyTwo = 0, q2 = 0, q3 = 0;
      int oneq2[10] = {0}, twoq3[10][10] = {{0}};
      for (auto &t : v) {
        q2 += t.q >= 2; q3 += t.q >= 3;
        int got = 0, got2 = 0;
        for (int l = 1; l <= m; l++) {
          u64 w = (full(m) & ~(1ULL << l)) | (1ULL << (l + m));
          bool ok = false;
          for (int k = l; !ok && k <= m + l - t.q; k++) { ok = run(t, k, w, true) > 0; if (ok && k == l) oneAtK[l]++; }
          if (ok) { one[l]++; got++; if (t.q >= 2) oneq2[l]++; }
        }
        anyOne += got > 0; allOne += got == m; noOne += got == 0;
        for (int a = 1; a <= m; a++) for (int b = a + 1; b <= m; b++) {
          u64 w = (full(m) & ~(1ULL << a) & ~(1ULL << b)) | (1ULL << (a + m)) | (1ULL << (b + m));
          bool ok = false;
          for (int k = b; !ok && k <= 2 * m; k++) ok = run(t, k, w, true) > 0;
          if (ok) { two[a][b]++; got2++; if (t.q >= 3) twoq3[a][b]++; }
        }
        anyTwo += got2 > 0;
      }
      printf("T on %d nodes (%zu rooted; %d with 2+ limbs, %d with 3+)\n", n, v.size(), q2, q3);
      printf("  one length l left out, some k:     "); for (int l = 1; l <= m; l++) printf(" l=%d:%d", l, one[l]); printf("\n");
      printf("  the same with k = l (smallest k):  "); for (int l = 1; l <= m; l++) printf(" l=%d:%d", l, oneAtK[l]); printf("\n");
      printf("  trees with some l: %d ; with none: %d\n", anyOne, noOne);
      if (m >= 2) { printf("  two lengths, some k:               "); for (int a = 1; a <= m; a++) for (int b = a + 1; b <= m; b++) printf(" %d,%d:%d", a, b, two[a][b]); printf("\n  trees with some pair: %d\n", anyTwo); }
      fflush(stdout);
    }
  }
}
