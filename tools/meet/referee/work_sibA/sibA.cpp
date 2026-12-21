// sibA.cpp: referee A's own check of src/laststep/WRITEUP.md sections 1 and 4. Shares no code with src/laststep.
// Method (reverse of the author's): list EVERY graceful line on m dots statically (longest bracket first, no loops), then decide
// "buildable in class X with v on slot 0" from the top down, by peeling. T = single leaf; N, B, A = also true pairs (neither
// halfway line graceful): A any; B some halfway line has one doubled and one missing length; N that, missing = doubled + 1,
// first leaf at the doubled length, second leaf ending at doubled + 2 (bits read from moves() in src/whyend/lines.cpp).
// usage: ./sibA MAXM
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<int> VI;
struct Line { int m; int a[16]; };                       // a[d] = left slot of the bracket of length d
static u64 key(const Line& L) { u64 k = 0; for (int d = 1; d < L.m; d++) k |= u64(L.a[d]) << (4 * d); return k; }
static int N; static vector<unordered_map<u64, int>> C;  // C[m][key] = class bits T1 N2 B4 A8 (0: graceful, not buildable with slot 0 fixed)
static vector<pair<int, int>> edges(const Line& L) { vector<pair<int, int>> e(L.m); for (int d = 1; d < L.m; d++) e[d] = {L.a[d], L.a[d] + d}; return e; }
// lengths after removing the dots in S (sorted or not); returns multiset counts
static VI lens(const Line& L, VI S) { VI c(L.m + 1, 0); auto in = [&](int s) { return find(S.begin(), S.end(), s) != S.end(); };
  for (int d = 1; d < L.m; d++) { int p = L.a[d], q = p + d; if (in(p) || in(q)) continue; int l = d; for (int s : S) l -= p < s && s < q; c[l]++; } return c; }
static bool rem(const Line& L, VI S, Line& R) { VI c = lens(L, S); R.m = L.m - S.size(); for (int l = 1; l < R.m; l++) if (c[l] != 1) return false;
  auto in = [&](int s) { return find(S.begin(), S.end(), s) != S.end(); }; auto f = [&](int s) { int t = s; for (int x : S) t -= x < s; return t; };
  for (int d = 1; d < L.m; d++) { int p = L.a[d], q = p + d; if (in(p) || in(q)) continue; R.a[f(q) - f(p)] = f(p); } return true; }
static VI degs(const Line& L) { VI g(L.m, 0); for (int d = 1; d < L.m; d++) g[L.a[d]]++, g[L.a[d] + d]++; return g; }
static int len(const Line& L, int y) { for (int d = 1; d < L.m; d++) if (L.a[d] == y || L.a[d] + d == y) return d; return 0; }
static int par(const Line& L, int y) { int d = len(L, y); return L.a[d] == y ? y + d : L.a[d]; }
// class bits of the true pair {p,q}; 0 if not a true pair of L
static int pairbits(const Line& L, int p, int q) { Line R; if (rem(L, {p}, R) || rem(L, {q}, R) || !rem(L, {p, q}, R)) return 0; int b = 8;
  for (int o = 0; o < 2; o++) { int out = o ? p : q, in = o ? q : p;   // halfway line = L - out, holding `in`
    VI c = lens(L, {out}); int D = 0, M = 0, bad = 0; for (int l = 1; l <= L.m - 2; l++) { if (c[l] == 1) continue; if (c[l] == 2 && !D) D = l; else if (c[l] == 0 && !M) M = l; else bad = 1; }
    if (bad || !D || !M || c[L.m - 1]) continue; b |= 4; int pi = par(L, in), li = len(L, in) - (min(pi, in) < out && out < max(pi, in)); if (M == D + 1 && li == D && len(L, out) == D + 2) b |= 2; } return b; }
struct Info { VI lf; vector<int> one; vector<array<int, 3>> pr; };       // leaves (not slot 0); one[i]=class bits+16 if graceful; pairs with bits of (move & rest) and move bits+16
static int bitsOf(const Line& R) { auto i = C[R.m].find(key(R)); return i == C[R.m].end() ? -1 : i->second; }
static Info info(const Line& L) { Info I; VI g = degs(L); for (int y = 1; y < L.m; y++) if (g[y] == 1) I.lf.push_back(y); Line R; for (int y : I.lf) I.one.push_back(rem(L, {y}, R) ? 16 | bitsOf(R) : 0);
  for (size_t i = 0; i < I.lf.size(); i++) for (size_t j = i + 1; j < I.lf.size(); j++) { if (I.one[i] || I.one[j]) continue; int b = pairbits(L, I.lf[i], I.lf[j]); if (!b) continue; rem(L, {I.lf[i], I.lf[j]}, R); I.pr.push_back({I.lf[i], I.lf[j], 16 | (b & bitsOf(R))}); } return I; }
static string canon(const vector<VI>& A, int c, int p, int mark) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(canon(A, y, c, mark)); sort(k.begin(), k.end(), greater<string>()); string s = c == mark ? "[" : "("; for (auto& x : k) s += x; return s + (c == mark ? "]" : ")"); }
static vector<VI> adj(const Line& L) { vector<VI> A(L.m); for (int d = 1; d < L.m; d++) { A[L.a[d]].push_back(L.a[d] + d); A[L.a[d] + d].push_back(L.a[d]); } return A; }
static string show(const Line& L) { string s; for (int d = L.m - 1; d; d--) s += to_string(L.a[d]) + "-" + to_string(L.a[d] + d) + " "; return s; }
// universal / par-universal for a class bit, given which leaves are served
struct U { bool orb, para; }; 
static U uni(const vector<VI>& A, const VI& lf, const VI& served, const vector<string>& mk) { set<string> all, ok; map<int, int> w; for (size_t i = 0; i < lf.size(); i++) { int p = A[lf[i]][0]; if (!p) continue; all.insert(mk[i]); if (served[i]) ok.insert(mk[i]); w[p] |= served[i]; } U u{all.size() == ok.size(), true}; for (auto& x : w) u.para &= x.second; return u; }
static VI serve(const Info& I, int bit) { VI s(I.lf.size(), 0); for (size_t i = 0; i < I.lf.size(); i++) { s[i] = I.one[i] & bit ? 1 : 0; for (auto& p : I.pr) if ((p[0] == I.lf[i] || p[1] == I.lf[i]) && (p[2] & bit)) s[i] = 1; } return s; }
static bool put(const Line& L, int g, int p, Line& R) { VI u(L.m + 1, 0); R.m = L.m + 1; auto f = [&](int s) { return s + (s >= g); }; for (int d = 1; d < L.m; d++) { int a = f(L.a[d]), b = f(L.a[d] + d); if (u[b - a]++) return false; R.a[b - a] = a; } int q = f(p), l = abs(q - g); if (u[l]) return false; R.a[l] = min(q, g); return true; }
struct Cnt { map<string, long> n; map<string, string> ex; void hit(const string& k, const string& e) { if (!n[k]++) ex[k] = e; } } K;
int main(int argc, char** argv) { N = atoi(argv[1]); C.resize(N + 2); vector<vector<Line>> G(N + 1);
  for (int m = 2; m <= N; m++) { Line L; L.m = m; vector<int> uf(m); iota(uf.begin(), uf.end(), 0); vector<Line>& V = G[m];
    function<void(int, VI)> go = [&](int d, VI u) { if (!d) { V.push_back(L); return; } for (int p = 0; p + d < m; p++) if (u[p] != u[p + d]) { VI w = u; int x = u[p], y = u[p + d]; for (int& z : w) if (z == y) z = x; L.a[d] = p; go(d - 1, w); } }; go(m - 1, uf);
    C[m].reserve(V.size() * 2); map<string, array<int, 12>> Q; map<string, int> LA; long nb[4] = {0};
    for (auto& L : V) { Info I = info(L); int b = m == 2 ? 15 : 0; for (int x : I.one) b |= x & 15; for (auto& p : I.pr) b |= p[2] & 15;
      C[m][key(L)] = b; for (int i = 0; i < 4; i++) nb[i] += b >> i & 1; if (m < 4) continue;
      auto A = adj(L); vector<string> mk; for (int y : I.lf) mk.push_back(canon(A, 0, -1, y)); string t = canon(A, 0, -1, -1); int sp = 0; for (int y : A[0]) sp += A[y].size() == 1;
      // --- section 1
      auto& q = Q[t]; q[0] = sp; VI s[5]; for (int i = 0; i < 4; i++) { s[i] = serve(I, 1 << i); if (b >> i & 1) { U u = uni(A, I.lf, s[i], mk); if (!u.orb && u.para) K.hit("par but not universal (must be 0)", t); q[1 + i] |= u.orb; q[5 + i] |= u.para; } }
      if (b & 8) { VI one(I.lf.size()); for (size_t i = 0; i < one.size(); i++) one[i] = I.one[i] >> 3 & 1; bool so = uni(A, I.lf, one, mk).orb; q[9] |= so; if (so && (t == "(()()(())(()))" || t == "(()()(())(())())")) K.hit("two legs + two spares: universal line, single peels only", show(L)); }
      for (size_t i = 0; i < I.lf.size(); i++) { int js = sp - (A[I.lf[i]][0] == 0); if (js >= 2) LA[mk[i]] |= s[3][i]; }
      // --- section 4, two legs of length 2: any rooted tree, tips of two legs of v both alone
      { int tips = 0; for (int u : A[0]) if (A[u].size() == 2) { int y = A[u][0] ? A[u][0] : A[u][1]; if (A[y].size() == 1) for (size_t i = 0; i < I.lf.size(); i++) if (I.lf[i] == y && I.one[i]) tips++; }
        bool only = true; int legs = 0; for (int u : A[0]) { if (A[u].size() == 1) continue; int y = A[u].size() == 2 ? (A[u][0] ? A[u][0] : A[u][1]) : 0; if (y && A[y].size() == 1) legs++; else only = false; }
        if (legs >= 2 && only && legs == 2) K.hit("two legs + spares: lines", ""); if (tips >= 2) K.hit(only && legs == 2 ? "TWO LEGS LEMMA VIOLATED" : only ? "3+ legs, two tips alone" : "two legs + other branches, two tips alone", t + "  " + show(L)); }
      // the same with v on an inner slot
      for (int v = 1; v < m - 1; v++) { int legs = 0, tips = 0; bool only = true; Line R; for (int u : A[v]) { if (A[u].size() == 1) continue; int y = A[u].size() == 2 ? (A[u][0] == v ? A[u][1] : A[u][0]) : -1; if (y >= 0 && A[y].size() == 1) { legs++; tips += rem(L, {y}, R); } else only = false; } if (only && legs == 2 && tips == 2) K.hit("two legs, v on an INNER slot, both tips alone", canon(A, v, -1, -1) + " v=" + to_string(v) + "  " + show(L)); }
    }
    // second pass, needs all of C[m]
    map<string, array<int, 4>> TW;   // (T, w): spares; some sibling step keeps par (static peels) / par (buildable peels) / universal
    if (m >= 4) for (auto& L : V) { int b = C[m][key(L)]; Info I = info(L); auto A = adj(L); vector<string> mk; for (int y : I.lf) mk.push_back(canon(A, 0, -1, y)); string t = canon(A, 0, -1, -1); int sp = 0; for (int y : A[0]) sp += A[y].size() == 1; VI s[4]; U u[4]; for (int i = 0; i < 4; i++) { s[i] = serve(I, 1 << i); u[i] = uni(A, I.lf, s[i], mk); if (!(b >> i & 1)) u[i] = {false, false}; }
      Line P; { put(L, m, 0, P); Info J = info(P); auto B = adj(P); vector<string> mb; for (int y : J.lf) mb.push_back(canon(B, 0, -1, y)); for (int i = 0; i < 4; i++) if (u[i].orb) { K.n["far spare: universal steps"]++; U x = uni(B, J.lf, serve(J, 1 << i), mb); if (!x.orb || (u[i].para && !x.para)) K.hit("far spare: FAILS", t); } }
      for (int y : I.lf) if (A[y][0]) TW[canon(A, 0, -1, A[y][0])][0] = sp;
      VI st(I.lf.size()); for (size_t i = 0; i < st.size(); i++) { st[i] = I.one[i] > 0; for (auto& p : I.pr) if (p[0] == I.lf[i] || p[1] == I.lf[i]) st[i] = 1; } bool stpar = (b & 8) && uni(A, I.lf, st, mk).para;
      if (stpar && !u[3].para) K.hit("par by static peels only, not by buildable ones", t + "  " + show(L));
      for (size_t i = 0; i < I.lf.size(); i++) if (I.one[i]) { int y = I.lf[i], w = A[y][0], g = y > w ? y + 1 : y; K.n["sib: steps, all graceful lines"]++; string e = canon(A, 0, -1, y) + "  y=" + to_string(y) + "  " + show(L);
        if (w && stpar) K.n["sib: steps as counted in sib.cpp"]++;
        if (!put(L, g, w, P)) { K.hit("sib 1 VIOLATED: not graceful", e); continue; } Info J = info(P); auto upp = [&](int z) { return z + (z >= g); }; auto idx = [&](int z) { return int(find(J.lf.begin(), J.lf.end(), z) - J.lf.begin()); };
        if (!J.one[idx(g)] || !J.one[idx(upp(y))]) K.hit("sib 1 VIOLATED: y or y2 stuck", e);
        for (size_t k = 0; k < I.lf.size(); k++) if (k != i) { bool a = I.one[k], c = J.one[idx(upp(I.lf[k]))]; if (a && !c) K.hit("sib 2 VIOLATED: single peel lost", e); if (!a && c) K.hit("sib: single peel gained (trueness)", e); if (I.one[k] & 15 & ~J.one[idx(upp(I.lf[k]))]) K.hit("sib: single peel leaves its class", e); }
        for (size_t k = 0; k < I.lf.size(); k++) for (size_t l = k + 1; l < I.lf.size(); l++) { if (k == i || l == i) continue; Line R, S; int p = I.lf[k], q = I.lf[l]; if (!rem(L, {p, q}, R)) continue; int y1 = y - (p < y) - (q < y); bool cond = rem(R, {y1}, S), got = rem(P, {upp(p), upp(q)}, S); K.n["sib: pairs {p,q} looked at"]++; if (cond != got) K.hit("sib 4 VIOLATED: pair iff", e);
            int b0 = pairbits(L, p, q), b1 = pairbits(P, upp(p), upp(q)); if (b0) { K.n["sib: true pairs"]++; if (!cond) K.hit("sib: true pair lost, condition false", e); else { K.n["sib: true pairs kept"]++; if (!b1) K.hit("sib: trueness lost", e); const char* cn[] = {"T", "N", "B", "A"}; for (int c = 1; c < 4; c++) if ((b0 >> c & 1) && !(b1 >> c & 1)) K.hit(string("sib: true pair kept but no longer class ") + cn[c], e + " p,q=" + to_string(p) + "," + to_string(q)); } } else if (b1) K.hit("sib: pair became true", e); }
        // universality
        if (!w) continue; auto B = adj(P); { auto& z = TW[canon(A, 0, -1, w)]; VI sj(J.lf.size()); for (size_t k = 0; k < sj.size(); k++) { sj[k] = J.one[k] > 0; for (auto& p : J.pr) if (p[0] == J.lf[k] || p[1] == J.lf[k]) sj[k] = 1; } vector<string> none(J.lf.size()); if (stpar && uni(B, J.lf, sj, none).para) z[1] = 1; if (u[3].para && uni(B, J.lf, serve(J, 8), none).para) z[2] = 1; } vector<string> mb; for (int z : J.lf) mb.push_back(canon(B, 0, -1, z)); const char* cn[] = {"T", "N", "B", "A"};
        for (int c = 0; c < 4; c++) { if (!(b >> c & 1)) continue; if (!(I.one[i] >> c & 1)) continue; Info I2 = I; I2.pr.clear(); for (auto& p : I.pr) { Line R, S; rem(L, {p[0], p[1]}, R); if (rem(R, {y - (p[0] < y) - (p[1] < y)}, S)) I2.pr.push_back(p); }
          U cu = uni(A, I.lf, serve(I2, 1 << c), mk), x = uni(B, J.lf, serve(J, 1 << c), mb); string X = string("class ") + cn[c] + ": ";
          if (u[c].para) { K.n[X + "par steps"]++; if (x.para) K.n[X + "par steps kept"]++; else K.hit(X + "par lost", e); if (cu.para) { K.n[X + "par steps, condition true"]++; if (!x.para) K.hit(X + "par lost ALTHOUGH condition true", e); } else if (x.para) K.hit(X + "par kept although condition false", e); }
          if (u[c].orb) { K.n[X + "universal steps"]++; if (x.orb) K.n[X + "universal steps kept"]++; if (cu.orb) { K.n[X + "universal steps, condition true"]++; if (!x.orb) { K.hit(X + "UNIVERSAL LOST ALTHOUGH condition true", e); if (sp >= 2) K.hit(X + "UNIVERSAL LOST ALTHOUGH condition true, two spares", e); } } } } } }
    if (m >= 4) { long a = 0, c1 = 0, c2 = 0; for (auto& z : TW) if (z.second[0] == 2) a++, c1 += z.second[1], c2 += z.second[2]; printf("   (T, w), exactly two spares: %ld, with a sibling step keeping par: static peels %ld, buildable peels %ld\n", a, c1, c2); }
    if (m >= 4) { const char* nm[] = {"univ T", "univ N", "univ B", "univ A", "par T", "par N", "par B", "par A", "univ A by single peels only"}; long tr = 0, mi[9] = {0}, lam = 0; string ex[9]; for (auto& q : Q) if (q.second[0] >= 2) { tr++; for (int i = 0; i < 9; i++) if (!q.second[1 + i]) { mi[i]++; if (ex[i].empty()) ex[i] = q.first; } } for (auto& l : LA) lam += !l.second;
      printf("m=%d graceful lines %zu buildable T N B A %ld %ld %ld %ld; rooted trees, two or more spares: %ld; LAST(2) cases %zu missing %ld; missing:", m, V.size(), nb[0], nb[1], nb[2], nb[3], tr, LA.size(), lam); for (int i = 0; i < 9; i++) printf(" %s %ld%s;", nm[i], mi[i], mi[i] ? (" " + ex[i]).c_str() : ""); printf("\n"); fflush(stdout); } }
  printf("\n"); for (auto& k : K.n) printf("%-62s %10ld  %s\n", k.first.c_str(), k.second, K.ex[k.first].c_str()); }
