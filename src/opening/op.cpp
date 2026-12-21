// bigbuild.cpp: find a build chain (single sorted-gap inserts T2, plus a chosen class of two-leaf moves) for one big tree.
// usage: ./bigbuild CLASS [options] < trees
//   CLASS: T  = T2 only;  N = T2 + near-miss moves N (bandfix "wnim");  B = T2 + any two-leaf move whose intermediate
//          line (in some order) is a one-band line;  A = T2 + any legal two-leaf move (T4).
//   trees: one per line, either "a-b a-b ..." (pairrule / gen.py) or "TREE tag n root a b a b ..." (replay.py).
// options: --cap SEC (time per tree, default 10)  --seed S  --rule SPEC (rules.h)  --method M  --beam W
//          --chain FILE (append replay.py blocks of found chains)  --tag PREFIX  --exhaust (DFS over every start edge,
//          no node caps: answers NONE when it finishes without a chain)  -v (progress to stderr)
//   methods: dfs  (depth-first, moves ordered by a line score, Luby restarts over random start edges, dead-state memo)
//            beam (beam over line sizes, width doubles on failure)
//            back (anneal a graceful line of the whole tree, peel backwards by depth-first search, many final lines)
//            mix  (default: beam, then back, then dfs, sharing the time cap)
// output, one line per tree: "tree TAG n N result FOUND|UNDECIDED|NONE time T method M two K nodes X"
#include <bits/stdc++.h>
#include "rules.h"
using namespace std;
typedef unsigned long long u64; typedef vector<int> VI;

// ---------------- tree ----------------
static int n; static vector<VI> A; static vector<pair<int,int>> TE; static vector<vector<short>> DIST;
static map<pair<int,int>, u64> RHm;
static u64 rh(int c, int p) { auto key = make_pair(c, p); auto it = RHm.find(key); if (it != RHm.end()) return it->second;
  vector<u64> ch; for (int y : A[c]) if (y != p) ch.push_back(rh(y, c)); sort(ch.begin(), ch.end());
  u64 h = 1469598103934665603ULL; for (auto x : ch) { h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); h *= 1099511628211ULL; }
  h ^= ch.size() * 0x632be59bd9b4e019ULL; RHm[key] = h; return h; }

static int CLS; static Rule RULE; static mt19937_64 rng;
static int PINV = -1;   // pinned vertex: stays on slot 0 (no insert at the left end gap)
static vector<vector<u64>> Z;  // Zobrist keys Z[v][slot]
using Clock = chrono::steady_clock; static Clock::time_point DEADLINE;
static bool timeUp() { return Clock::now() > DEADLINE; }
static long NODES = 0;

struct Mv { int nv; int s[2]; int v[2]; int flags; };  // slots s (ascending) and vertices v in the BIGGER line

static void posOf(const VI& at, VI& pos) { pos.assign(n, -1); for (int i = 0; i < (int)at.size(); i++) pos[at[i]] = i; }
static void bracketsOf(const VI& at, const VI& pos, vector<pair<int,int>>& B) { B.clear();
  for (int i = 0; i < (int)at.size(); i++) for (int y : A[at[i]]) if (pos[y] > i) B.push_back({i, pos[y]}); }
static bool graceful(const VI& at) { VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B);
  int m = at.size(); if ((int)B.size() != m - 1) return false; vector<char> s(m + 1, 0);
  for (auto& b : B) { int L = b.second - b.first; if (L < 1 || L >= m || s[L]) return false; s[L] = 1; } return true; }
static u64 lineHash(const VI& at, int cnt) { int m = at.size(); u64 h1 = 0, h2 = 0;
  for (int i = 0; i < m; i++) { h1 ^= Z[at[i]][i]; h2 ^= Z[at[i]][m - 1 - i]; }
  u64 h = (PINV >= 0 ? h1 : min(h1, h2)) ^ (0x9e3779b97f4a7c15ULL * (u64)m);   /* a pinned line has no mirror symmetry */
  if (RULE.usesCount) h ^= (u64)(cnt + 1) * 0xd6e8feb86659fd93ULL; return h; }

// ---- classification of a two-leaf move, given the bigger line F and the slots s0 < s1 of the two new leaves ----
static int classify(const VI& F, const VI& posF, int s0, int s1) {
  int M = F.size(); vector<pair<int,int>> B; bracketsOf(F, posF, B);
  int flags = 0; static VI cnt;
  for (int o = 0; o < 2; o++) { int x = o ? s1 : s0, y = o ? s0 : s1;   // x added first, y second
    cnt.assign(M + 1, 0); int lenx = -1, leny = -1;
    for (auto& b : B) { int L = b.second - b.first;
      if (b.first == y || b.second == y) { leny = L; continue; }
      L -= (b.first < y && y < b.second); cnt[L]++; if (b.first == x || b.second == x) lenx = L; }
    int dup = -1, miss = -1, bad = 0;
    for (int L = 1; L <= M - 2; L++) { if (cnt[L] == 1) continue; if (cnt[L] == 2 && dup < 0) dup = L; else if (cnt[L] == 0 && miss < 0) miss = L; else bad++; }
    if (cnt[M - 1] || cnt[0]) bad++;
    if (bad) continue;
    if (dup < 0 && miss < 0) flags |= 4;
    else if (dup >= 0 && miss >= 0) { flags |= 2; if (miss == dup + 1 && lenx == dup && leny == dup + 2) flags |= 1; }
  }
  return flags;
}
static bool classOK(int nv, int flags) { if (nv == 1) return true;
  switch (CLS) { case 0: return false; case 1: return flags & 1; case 2: return flags & 3; default: return true; } }

// children of placed vertex p that are unplaced, one per rooted-isomorphism class (automorphism reduction)
// reservoir: a vertex RESV whose leaf children are held back and added last at the far end (always a T2 insert
// while RESV sits on an end slot)
static int RESV = -1; static vector<char> RESERVED; static int NRES = 0; static long RESBONUS = 0;
static bool NOAUT = false;
static void kidReps(int p, const VI& pos, VI& out, int avoid = -1) { out.clear(); vector<u64> seen;
  for (int c : A[p]) if (pos[c] < 0 && c != avoid && !(RESV >= 0 && RESERVED[c])) { u64 h = NOAUT ? (u64)c * 0x9e3779b97f4a7c15ULL + 1 : rh(c, p);
    for (int x : RULE.marked) if (x == c) h ^= 0x7f4a7c159e3779b9ULL * (u64)(c + 1); if (find(seen.begin(), seen.end(), h) == seen.end()) { seen.push_back(h); out.push_back(c); } } }

static bool ruleOK(const VI& bigAt, const VI& bigPos, const Mv& mv, int nTwoBefore, int mBefore) {
  if (RULE.preds.empty()) return true;
  MoveInfo mi; mi.mBefore = mBefore; mi.mAfter = bigAt.size(); mi.nv = mv.nv; mi.flags = mv.flags; mi.nTwoBefore = nTwoBefore; mi.posAfter = &bigPos;
  for (int i = 0; i < mv.nv; i++) { mi.v[i] = mv.v[i]; mi.par[i] = -1; for (int y : A[mv.v[i]]) if (bigPos[y] >= 0) mi.par[i] = y; }
  if (mv.nv == 1) { mi.v[1] = -1; mi.par[1] = -1; }
  return RULE.ok(mi);
}

static VI applyIns(const VI& at, const Mv& mv) { VI r = at; r.insert(r.begin() + mv.s[0], mv.v[0]); if (mv.nv == 2) r.insert(r.begin() + mv.s[1], mv.v[1]); return r; }
static VI applyDel(const VI& at, const Mv& mv) { VI r = at; if (mv.nv == 2) r.erase(r.begin() + mv.s[1]); r.erase(r.begin() + mv.s[0]); return r; }

// ---------------- forward move generation ----------------
static bool FORCEGENERIC = false;
static void genForward(const VI& at, int nTwo, vector<Mv>& out, bool wantTwo = true) {
  out.clear(); int m = at.size(); VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B);
  VI byLen(m, -1); for (int j = 0; j < (int)B.size(); j++) byLen[B[j].second - B[j].first] = j;
  // T2: gap g (0..m) covered by brackets with a < g <= b; sorted iff covered exactly by the top k
  VI k(m + 2, 0); for (auto& b : B) { k[b.first + 1]++; k[b.second + 1]--; } for (int g = 1; g <= m; g++) k[g] += k[g - 1];
  VI Ilo(m, 0), Ihi(m, m); { int lo = 0, hi = m; for (int j = 1; j < m; j++) { auto& b = B[byLen[m - j]]; lo = max(lo, b.first + 1); hi = min(hi, b.second); Ilo[j] = lo; Ihi[j] = hi; } }
  VI kids, bigPos;
  for (int g = (PINV >= 0 ? 1 : 0); g <= m; g++) { int kk = k[g]; if (!(Ilo[kk] <= g && g <= Ihi[kk])) continue; int d = m - kk;
    for (int p : {g - d, g + d - 1}) { if (p < 0 || p >= m) continue; if (p < g ? g - p != d : p + 1 - g != d) continue;
      kidReps(at[p], pos, kids);
      for (int c : kids) { Mv mv{1, {g, -1}, {c, -1}, 0};
        if (!RULE.preds.empty()) { VI big = applyIns(at, mv); posOf(big, bigPos); if (!ruleOK(big, bigPos, mv, nTwo, m)) continue; }
        out.push_back(mv); } } }
  if (!wantTwo || CLS == 0 || m < 2) return;
  if (CLS == 1 && !FORCEGENERIC) {   // near-miss N directly (bandfix B4 then B1): leaf one dot short at a sorted gap, then repair at D+2
    VI kids0, kids1, tpos, posF; vector<pair<int,int>> B1;
    for (int g = 0; g <= m; g++) { int kk = k[g]; if (!(Ilo[kk] <= g && g <= Ihi[kk])) continue; int D = m - 1 - kk; if (D < 1) continue;
      for (int p : {g - D, g + D - 1}) { if (p < 0 || p >= m) continue; if (p < g ? g - p != D : p + 1 - g != D) continue;
        kidReps(at[p], pos, kids0);
        for (int c1 : kids0) { Mv m1{1, {g, -1}, {c1, -1}, 0}; VI t = applyIns(at, m1); posOf(t, tpos); bracketsOf(t, tpos, B1); int m1n = m + 1;
          VI kl(m1n + 2, 0), kd(m1n + 2, 0), ko(m1n + 2, 0); int nlong = 0;
          for (auto& b : B1) { int L = b.second - b.first; VI& arr = L >= D + 2 ? kl : (L == D ? kd : ko); if (L >= D + 2) nlong++; arr[b.first + 1]++; arr[b.second + 1]--; }
          int cl = 0, cd = 0, co = 0;
          for (int g2 = 0; g2 <= m1n; g2++) { cl += kl[g2]; cd += kd[g2]; co += ko[g2]; if (!(cl == nlong && cd == 1 && co == 0)) continue;
            int e = D + 2;
            for (int q : {g2 - e, g2 + e - 1}) { if (q < 0 || q >= m1n) continue; if (q < g2 ? g2 - q != e : q + 1 - g2 != e) continue;
              if (t[q] == c1) continue;   // the second leaf hangs on an old vertex
              kidReps(t[q], tpos, kids1, c1);
              for (int c2 : kids1) { int s1 = g + (g2 <= g); Mv mv{2, {min(s1, g2), max(s1, g2)}, {s1 < g2 ? c1 : c2, s1 < g2 ? c2 : c1}, 3};
                if (!RULE.preds.empty()) { VI big = applyIns(at, mv); posOf(big, posF); if (!ruleOK(big, posF, mv, nTwo, m)) continue; }
                if (PINV >= 0 && mv.s[0] == 0) continue;
                out.push_back(mv); } } } } } }
    return; }
  // two-leaf: gaps g1 <= g2; sweep g2 keeping the multiset of stretched old lengths
  vector<VI> startA(m + 1), endB(m + 1); for (int j = 0; j < (int)B.size(); j++) { startA[B[j].first].push_back(j); endB[B[j].second].push_back(j); }
  VI cur(B.size()), cnt(m + 3); VI kids0, kids1, posF;
  for (int g1 = (PINV >= 0 ? 1 : 0); g1 <= m; g1++) {
    fill(cnt.begin(), cnt.end(), 0); int excess = 0;
    auto add = [&](int L) { if (cnt[L]++ >= 1) excess++; }; auto rem = [&](int L) { if (--cnt[L] >= 1) excess--; };
    for (int j = 0; j < (int)B.size(); j++) { int c = (B[j].first < g1 && g1 <= B[j].second); cur[j] = B[j].second - B[j].first + 2 * c; add(cur[j]); }
    for (int g2 = g1; g2 <= m; g2++) {
      if (g2 > g1) { for (int j : endB[g2 - 1]) { rem(cur[j]); cur[j]--; add(cur[j]); } for (int j : startA[g2 - 1]) { rem(cur[j]); cur[j]++; add(cur[j]); } }
      if (excess) continue;
      int e[2], ne = 0; for (int L = 1; L <= m + 1 && ne < 3; L++) if (!cnt[L]) { if (ne < 2) e[ne] = L; ne++; }
      if (ne != 2) continue;
      int s0 = g1, s1 = g2 + 1;
      auto oldOf = [&](int f) { if (f < 0 || f > m + 1 || f == s0 || f == s1) return -1; return f - (f > s0) - (f > s1); };
      for (int pr = 0; pr < 2; pr++) { int eA = e[pr], eB = e[1 - pr];
        for (int sa = -1; sa <= 1; sa += 2) for (int sb = -1; sb <= 1; sb += 2) {
          int p0 = oldOf(s0 + sa * eA), p1 = oldOf(s1 + sb * eB); if (p0 < 0 || p1 < 0) continue;
          kidReps(at[p0], pos, kids0);
          for (int c0 : kids0) { kidReps(at[p1], pos, kids1, c0);
            for (int c1 : kids1) { Mv mv{2, {s0, s1}, {c0, c1}, 0};
              if (CLS == 3 && RULE.preds.empty()) { out.push_back(mv); continue; }   // class A: no classification needed
              VI big = applyIns(at, mv); posOf(big, posF); mv.flags = classify(big, posF, s0, s1);
              if (!classOK(2, mv.flags)) continue;
              if (!ruleOK(big, posF, mv, nTwo, m)) continue;
              out.push_back(mv); } } } }
    }
  }
}

// ---------------- backward (peel) move generation: moves INTO the line `at` ----------------
static void genBackward(const VI& at, int nTwoAbove, vector<Mv>& out) {
  // nTwoAbove: two-leaf moves already used above this line; the forward count below is unknown, so a count rule
  // is applied as "used above + this one <= K" (equivalent, since the total is what is limited).
  out.clear(); int m = at.size(); if (m <= 2) return; VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B);
  VI blen(m, 0), bOf(m, -1);  // bracket index of each leaf slot
  VI deg(m, 0); for (int j = 0; j < (int)B.size(); j++) { deg[B[j].first]++; deg[B[j].second]++; }
  for (int j = 0; j < (int)B.size(); j++) { if (deg[B[j].first] == 1) bOf[B[j].first] = j; if (deg[B[j].second] == 1) bOf[B[j].second] = j; }
  VI leaves; for (int x = 0; x < m; x++) if (deg[x] == 1) leaves.push_back(x);
  // singles (T1): straddlers of slot x are exactly the brackets longer than d
  VI byLen(m, -1); for (int j = 0; j < (int)B.size(); j++) byLen[B[j].second - B[j].first] = j;
  VI k(m + 1, 0); for (auto& b : B) { if (b.first + 1 <= b.second - 1) { k[b.first + 1]++; k[b.second]--; } } for (int x = 1; x < m; x++) k[x] += k[x - 1];
  VI Ilo(m, 0), Ihi(m, m - 1); { int lo = 0, hi = m - 1; for (int j = 1; j < m; j++) { auto& b = B[byLen[m - j]]; lo = max(lo, b.first + 1); hi = min(hi, b.second - 1); Ilo[j] = lo; Ihi[j] = hi; } }
  auto fwdCount = [&](int nv) { return nTwoAbove; (void)nv; };
  for (int x : leaves) { int d = B[bOf[x]].second - B[bOf[x]].first; int kk = k[x]; if (kk != m - 1 - d) continue; if (!(Ilo[kk] <= x && x <= Ihi[kk])) continue;
    Mv mv{1, {x, -1}, {at[x], -1}, 0}; if (!ruleOK(at, pos, mv, fwdCount(1), m - 1)) continue; out.push_back(mv); }
  if (CLS == 0 || m < 4) return;
  VI base(B.size()), cnt(m + 1);
  for (size_t i = 0; i < leaves.size(); i++) { int x0 = leaves[i];
    for (int j = 0; j < (int)B.size(); j++) base[j] = B[j].second - B[j].first - (B[j].first < x0 && x0 < B[j].second);
    // quick filter: the bracket of length m-1 (slots 0..m-1) must lose 2 unless it is a leaf bracket of the pair
    for (size_t i2 = i + 1; i2 < leaves.size(); i2++) { int x1 = leaves[i2];
      if (B[bOf[x0]].first == x1 || B[bOf[x0]].second == x1) continue;   // adjacent (cannot happen for m >= 4)
      fill(cnt.begin(), cnt.end(), 0); bool ok = true;
      for (int j = 0; j < (int)B.size() && ok; j++) { if (j == bOf[x0] || j == bOf[x1]) continue;
        int L = base[j] - (B[j].first < x1 && x1 < B[j].second); if (L < 1 || L > m - 3 || cnt[L]++) ok = false; }
      if (!ok) continue;
      Mv mv{2, {x0, x1}, {at[x0], at[x1]}, 0}; mv.flags = classify(at, pos, x0, x1);
      if (!classOK(2, mv.flags)) continue;
      if (RULE.usesCount && RULE.preds.size()) { /* count handled in ruleOK via nTwoBefore = used above */ }
      if (!ruleOK(at, pos, mv, nTwoAbove, m - 2)) continue;
      out.push_back(mv); } }
}

// ---------------- scores ----------------
// waiting vertices = placed vertices with an unplaced neighbour; ok = those with a T2 insert available
static double EW = 0, HW = 0, GW = 0; static vector<char> HUBLEAF;
static int SCOREW = 10; static double WTS[6] = {1, -10, 0.01, 0, 0, 0}; static int SCOREMODE = 1;
static long scoreLine(const VI& at) {
  int m = at.size(); if (m == n) return LONG_MAX / 4; VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B);
  VI byLen(m, -1); for (int j = 0; j < (int)B.size(); j++) byLen[B[j].second - B[j].first] = j;
  VI k(m + 2, 0); for (auto& b : B) { k[b.first + 1]++; k[b.second + 1]--; } for (int g = 1; g <= m; g++) k[g] += k[g - 1];
  VI Ilo(m, 0), Ihi(m, m); { int lo = 0, hi = m; for (int j = 1; j < m; j++) { auto& b = B[byLen[m - j]]; lo = max(lo, b.first + 1); hi = min(hi, b.second); Ilo[j] = lo; Ihi[j] = hi; } }
  vector<char> okv(m, 0); int nmoves = 0;
  for (int g = 0; g <= m; g++) { int kk = k[g]; if (!(Ilo[kk] <= g && g <= Ihi[kk])) continue; int d = m - kk;
    for (int p : {g - d, g + d - 1}) { if (p < 0 || p >= m) continue; if (p < g ? g - p != d : p + 1 - g != d) continue; okv[p] = 1; nmoves++; } }
  int W = 0, S = 0; for (int i = 0; i < m; i++) { bool w = false; for (int y : A[at[i]]) if (pos[y] < 0) { w = true; break; } if (w) { W++; if (okv[i]) S++; } }
  if (SCOREMODE == 3) {   // weighted features (weights from --weights a,b,c,d,e,f)
    int SG = 0; for (int g = 0; g <= m; g++) { int kk = k[g]; if (Ilo[kk] <= g && g <= Ihi[kk]) SG++; }
    int endK = 0; for (int x : {0, m - 1}) for (int y : A[at[x]]) if (pos[y] < 0) { endK++; break; }
    int unpl = n - m;   // unplaced vertices adjacent to the line whose parent is not an end dot
    int hard = 0; for (int i = 1; i < m - 1; i++) for (int y : A[at[i]]) if (pos[y] < 0) hard++;
    (void)unpl;
    double f[6] = {(double)S, (double)W, (double)nmoves, (double)endK, (double)SG, (double)hard};
    double v = 0; for (int i = 0; i < 6; i++) v += WTS[i] * f[i]; return (long)(v * 100); }
  if (SCOREMODE == 5) {   // endgame-informed: + EW if an end dot still has missing children (an end port),
    // - HW per missing vertex that is not a "hub leaf" (a leaf whose parent has >= 2 leaf children): hub leaves last
    int endp = 0; for (int x : {0, m - 1}) for (int y : A[at[x]]) if (pos[y] < 0) { endp = 1; break; }
    int early = 0; for (int v = 0; v < n; v++) if (pos[v] < 0 && !HUBLEAF[v]) early++;
    int SGc = 0; for (int g = 0; g <= m; g++) { int kk = k[g]; if (kk < m && Ilo[kk] <= g && g <= Ihi[kk]) SGc++; }
    return (long)S * 100 - (long)(W - S) * 100 * SCOREW + nmoves + (long)(EW * 100) * endp - (long)(HW * 100) * early + (long)(GW * 100) * SGc; }
  long resb = (RESV >= 0 && (at[0] == RESV || at.back() == RESV)) ? RESBONUS : 0;
  return (long)S * 100 - (long)(W - S) * 100 * SCOREW + nmoves + resb;
}

// score 2: one-step lookahead over every legal move of the class (T2 and two-leaf): stranded waiting vertices
// (no move hangs anything on them) cost most, then the number of waiting vertices with a move, then the move count.
static long scoreLine2(const VI& at, int nTwo) {
  int m = at.size(); if (m == n) return LONG_MAX / 4; VI pos; posOf(at, pos);
  vector<Mv> mv; genForward(at, nTwo, mv); vector<char> has(n, 0);
  for (auto& x : mv) for (int t = 0; t < x.nv; t++) for (int y : A[x.v[t]]) if (pos[y] >= 0) has[y] = 1;
  int W = 0, S = 0; for (int i = 0; i < m; i++) { bool w = false; for (int y : A[at[i]]) if (pos[y] < 0) { w = true; break; } if (w) { W++; if (has[at[i]]) S++; } }
  if (mv.empty()) return -(1L << 40);
  return (long)S * 1000 - (long)(W - S) * 1000 * SCOREW + min((long)mv.size(), 999L);
}
static double QW = 0; static VI PAR0, SZ0;   // soft opening preference: bonus QW when a vertex of largest demand is on an end dot
static bool qLine(const VI& at) { int m = at.size(); if (m == n) return true; VI pos; posOf(at, pos); long mx = 0, e0 = 0, e1 = 0;
  for (int i = 0; i < m; i++) { int v = at[i]; long d = 0; for (int y : A[v]) if (pos[y] < 0) d += (PAR0[y] == v ? SZ0[y] : n - SZ0[v]);
    mx = max(mx, d); if (i == 0) e0 = d; if (i == m - 1) e1 = d; }
  return mx == 0 || e0 == mx || e1 == mx; }
static void initQ() { PAR0.assign(n, -1); SZ0.assign(n, 1); VI ord = {0}; vector<char> seen(n, 0); seen[0] = 1;
  for (size_t i = 0; i < ord.size(); i++) for (int y : A[ord[i]]) if (!seen[y]) { seen[y] = 1; PAR0[y] = ord[i]; ord.push_back(y); }
  for (int i = n - 1; i > 0; i--) SZ0[PAR0[ord[i]]] += SZ0[ord[i]]; }
static long score(const VI& at, int nTwo) { long b = SCOREMODE == 2 ? scoreLine2(at, nTwo) : scoreLine(at); if (QW > 0 && qLine(at)) b += (long)QW; return b; }

// ---------------- chain bookkeeping and output ----------------
struct Result { bool found = false, exhausted = false; vector<VI> chain; string method; long nodes = 0; };
static int countTwo(const vector<VI>& ch) { int c = 0; for (size_t i = 1; i < ch.size(); i++) if (ch[i].size() == ch[i - 1].size() + 2) c++; return c; }
static void writeChain(FILE* f, const string& tag, const vector<VI>& ch) {
  fprintf(f, "TREE %s %d 0", tag.c_str(), n); for (auto& e : TE) fprintf(f, " %d %d", e.first, e.second); fprintf(f, "\n");
  fprintf(f, "START %d %d\n", ch[0][0], ch[0][1]);
  for (size_t i = 1; i < ch.size(); i++) { set<int> old(ch[i - 1].begin(), ch[i - 1].end()); vector<pair<int,int>> nw;
    for (int s = 0; s < (int)ch[i].size(); s++) if (!old.count(ch[i][s])) nw.push_back({s, ch[i][s]});
    fprintf(f, "%s", nw.size() == 1 ? "L" : "D"); for (auto& x : nw) fprintf(f, " %d:%d", x.first, x.second); fprintf(f, "\n"); }
  fprintf(f, "END\n"); fflush(f); }
// independent re-check of a chain: every line graceful, each step adds 1 or 2 leaves on old vertices, moves in class, rule
static bool checkChain(const vector<VI>& ch) {
  if (ch.empty() || ch[0].size() != 2 || (int)ch.back().size() != n) return false;
  if (!RULE.startOk(ch[0][0], ch[0][1])) return false;
  int two = 0;
  for (size_t i = 0; i < ch.size(); i++) { if (!graceful(ch[i])) return false; if (i == 0) continue;
    int d = ch[i].size() - ch[i - 1].size(); if (d != 1 && d != 2) return false;
    set<int> old(ch[i - 1].begin(), ch[i - 1].end()); Mv mv{d, {-1, -1}, {-1, -1}, 0}; int c = 0;
    for (int s = 0; s < (int)ch[i].size(); s++) if (!old.count(ch[i][s])) { if (c >= d) return false; mv.s[c] = s; mv.v[c] = ch[i][s]; c++; }
    if (c != d || applyDel(ch[i], mv) != ch[i - 1]) return false;
    VI pos; posOf(ch[i], pos);
    for (int t = 0; t < d; t++) { int deg = 0; for (int y : A[mv.v[t]]) if (pos[y] >= 0) { deg++; if (!old.count(y)) return false; } if (deg != 1) return false; }
    if (d == 2) mv.flags = classify(ch[i], pos, mv.s[0], mv.s[1]);
    if (!classOK(d, mv.flags)) return false;
    if (!ruleOK(ch[i], pos, mv, two, ch[i - 1].size())) return false;
    if (d == 2) two++; }
  return true; }

// ---------------- start edges ----------------
static vector<pair<int,int>> startEdges() {  // every edge up to automorphism, both orientations are mirror images
  vector<pair<int,int>> r; set<pair<u64,u64>> seen;
  for (auto& e : TE) { u64 h1 = rh(e.first, e.second), h2 = rh(e.second, e.first); auto key = make_pair(min(h1, h2), max(h1, h2));
    if (seen.insert(key).second && RULE.startOk(e.first, e.second)) r.push_back(e); }
  return r; }
static pair<int,int> centreEdge() {
  auto bfs = [&](int s) { VI d(n, -1); d[s] = 0; VI q = {s}; for (size_t i = 0; i < q.size(); i++) for (int y : A[q[i]]) if (d[y] < 0) { d[y] = d[q[i]] + 1; q.push_back(y); } return d; };
  auto d0 = bfs(0); int u = max_element(d0.begin(), d0.end()) - d0.begin(); auto du = bfs(u); int w = max_element(du.begin(), du.end()) - du.begin(); auto dw = bfs(w);
  for (int v = 0; v < n; v++) if (du[v] + dw[v] == du[w] && abs(du[v] - dw[v]) <= 1) for (int y : A[v]) if (RULE.startOk(v, y)) return {v, y};
  return TE[0]; }


// ======================= endgame additions =======================
// sorted gaps of a line: (gap g, count k); parent slot s takes a T2 leaf at g iff lam(g,s) == m-k
static int lam(int g, int s) { return g <= s ? s + 1 - g : g - s; }
static void sortedGaps(const VI& at, vector<pair<int,int>>& sg) {
  sg.clear(); int m = at.size(); VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B);
  VI byLen(m, -1); for (int j = 0; j < (int)B.size(); j++) byLen[B[j].second - B[j].first] = j;
  VI k(m + 2, 0); for (auto& b : B) { k[b.first + 1]++; k[b.second + 1]--; } for (int g = 1; g <= m; g++) k[g] += k[g - 1];
  VI Ilo(m, 0), Ihi(m, m); { int lo = 0, hi = m; for (int j = 1; j < m; j++) { auto& b = B[byLen[m - j]]; lo = max(lo, b.first + 1); hi = min(hi, b.second); Ilo[j] = lo; Ihi[j] = hi; } }
  for (int g = 0; g <= m; g++) { int kk = k[g]; if (kk < m && Ilo[kk] <= g && g <= Ihi[kk]) sg.push_back({g, kk}); }
}
// static test: is the line the restriction of some graceful line of T?  1 yes, 0 no, -1 node cap
static long EXN, EXCAP = 20000000;
static VI exAt, exPos, exDelta, exNewV, exHole, exFinal; static vector<VI> exEnds; static vector<char> exUsed; static int exM, exR;
static VI WITNESS;
static bool exAssign(int i) {
  if (++EXN > EXCAP) return false;
  if (i == exR) { return true; }
  int v = exNewV[i];
  for (int h = 0; h < exR; h++) { if (exHole[h] < 0) continue; int P = exHole[h];
    int par = -1; for (int y : A[v]) { if (exPos[y] >= 0) { par = y; break; } }
    // parent: the neighbour placed earlier (old vertex or earlier new vertex)
    int pp = -1; for (int y : A[v]) { if (exPos[y] >= 0) pp = exFinal[y]; }
    (void)par; if (pp < 0) continue; int L = abs(P - pp); if (L < 1 || exUsed[L]) continue;
    exUsed[L] = 1; exHole[h] = -1; exFinal[v] = P; exPos[v] = 1;
    if (exAssign(i + 1)) return true;
    exUsed[L] = 0; exHole[h] = P; exFinal[v] = -1; exPos[v] = -1; if (EXN > EXCAP) return false; }
  return false; }
static bool exDfs(int j, int lo) {
  if (++EXN > EXCAP) return false;
  int m = exM;
  if (j == m) { int n_ = m + exR; vector<char> occ(n_, 0); for (int i = 0; i < m; i++) occ[i + exDelta[i]] = 1;
    exHole.clear(); for (int p = 0; p < n_; p++) if (!occ[p]) exHole.push_back(p);
    for (int i = 0; i < m; i++) exFinal[exAt[i]] = i + exDelta[i];
    if (exAssign(0)) { WITNESS.assign(n_, -1); for (int v = 0; v < n; v++) if (exFinal[v] >= 0) WITNESS[exFinal[v]] = v; return true; }
    return false; }
  for (int d = lo; d <= exR; d++) { exDelta[j] = d; int P = j + d; bool ok = true; int nm = 0;
    for (int a : exEnds[j]) { int L = P - (a + exDelta[a]); if (exUsed[L]) { ok = false; break; } exUsed[L] = 1; nm++; }
    if (ok && exDfs(j + 1, d)) return true;
    for (int t = 0; t < nm; t++) { int a = exEnds[j][t]; exUsed[P - (a + exDelta[a])] = 0; }
    if (EXN > EXCAP) return false; }
  return false; }
static int extendable(const VI& at) {
  exAt = at; exM = at.size(); exR = n - exM; VI pos; posOf(at, pos);
  exEnds.assign(exM, {}); for (int i = 0; i < exM; i++) for (int y : A[at[i]]) if (pos[y] >= 0 && pos[y] < i) exEnds[i].push_back(pos[y]);
  exNewV.clear(); { vector<char> seen(n, 0); VI q; for (int v = 0; v < n; v++) if (pos[v] >= 0) { seen[v] = 1; q.push_back(v); }
    for (size_t i = 0; i < q.size(); i++) for (int y : A[q[i]]) if (!seen[y]) { seen[y] = 1; q.push_back(y); exNewV.push_back(y); } }
  exPos.assign(n, -1); for (int v = 0; v < n; v++) if (pos[v] >= 0) exPos[v] = 1;
  exFinal.assign(n, -1); exDelta.assign(exM, 0); exUsed.assign(n + 1, 0); EXN = 0;
  bool r = exDfs(0, 0); if (r) return 1; return EXN > EXCAP ? -1 : 0; }


// stages of the near-miss move N on a line: b4 = (sorted gap, waiting parent one dot short) pairs, i.e. first leaf
// possible (B4); shad = of those, how many have a repair gap with the B1 shadow (k brackets plus exactly one row-D
// bracket); par = of those, how many also have an unplaced child on a dot at distance D+2 from that repair gap.
static void nStages(const VI& at, int& b4, int& shad, int& par) {
  b4 = shad = par = 0; int m = at.size(); VI pos; posOf(at, pos); vector<pair<int,int>> sg; sortedGaps(at, sg);
  VI kids0, kids1, tpos; vector<pair<int,int>> B1;
  for (auto& x : sg) { int g = x.first, kk = x.second; int D = m - 1 - kk; if (D < 1) continue;
    for (int p : {g - D, g + D - 1}) { if (p < 0 || p >= m) continue; if (lam(g, p) != D) continue;
      kidReps(at[p], pos, kids0); for (int c1 : kids0) { b4++;
        Mv m1{1, {g, -1}, {c1, -1}, 0}; VI t = applyIns(at, m1); posOf(t, tpos); bracketsOf(t, tpos, B1); int m1n = m + 1;
        VI kl(m1n + 2, 0), kd(m1n + 2, 0), ko(m1n + 2, 0); int nlong = 0;
        for (auto& b : B1) { int L = b.second - b.first; VI& arr = L >= D + 2 ? kl : (L == D ? kd : ko); if (L >= D + 2) nlong++; arr[b.first + 1]++; arr[b.second + 1]--; }
        int cl = 0, cd = 0, co = 0; bool anyS = false, anyP = false;
        for (int g2 = 0; g2 <= m1n; g2++) { cl += kl[g2]; cd += kd[g2]; co += ko[g2]; if (!(cl == nlong && cd == 1 && co == 0)) continue; anyS = true;
          int e = D + 2; for (int q : {g2 - e, g2 + e - 1}) { if (q < 0 || q >= m1n) continue; if (lam(g2, q) != e) continue; if (t[q] == c1) continue;
            kidReps(t[q], tpos, kids1, c1); if (!kids1.empty()) anyP = true; } }
        shad += anyS; par += anyP; break; } } } }

// features of a line for mining: key=value, tab separated
static int EXTON = 1;
static string feat(const VI& at, int live) {
  int m = at.size(), r = n - m; VI pos; posOf(at, pos); vector<pair<int,int>> sg; sortedGaps(at, sg);
  string ks; for (auto& x : sg) ks += to_string(x.second) + ":" + to_string(x.first) + ",";
  // waiting parents
  int W = 0, Wok = 0, Wshort = 0, Wfar = 0, Wend = 0, kidsEnd = 0, missLeaf = 0, missDeep = 0, missHubLeaf = 0, missTip = 0;
  string offs;
  for (int s = 0; s < m; s++) { int v = at[s]; int kids = 0; for (int y : A[v]) if (pos[y] < 0) kids++; if (!kids) continue; W++;
    bool ok = false, sh = false, fa = false; int best = 1 << 20;
    for (auto& x : sg) { int o = lam(x.first, s) - (m - x.second); if (o == 0) ok = true; if (o == -1) sh = true; if (o == 1) fa = true; if (abs(o) < abs(best)) best = o; }
    Wok += ok; Wshort += sh; Wfar += fa; if (s == 0 || s == m - 1) { Wend++; kidsEnd += kids; }
    offs += to_string(s) + "/" + to_string(kids) + "/" + to_string((int)A[v].size()) + "/" + (ok ? "0" : to_string(best)) + ","; }
  for (int v = 0; v < n; v++) if (pos[v] < 0) { bool leaf = A[v].size() == 1; int par = -1; for (int y : A[v]) if (pos[y] >= 0) par = y;
    missLeaf += leaf; if (par < 0) missDeep++; else if (leaf && A[par].size() >= 3) missHubLeaf++; else if (leaf) missTip++; }
  vector<Mv> mv; genForward(at, 0, mv); int nT = 0, nN = 0; for (auto& x : mv) (x.nv == 1 ? nT : nN)++;
  int ex = (EXTON && r <= 8) ? extendable(at) : -2;
  // charges (T5) of the leaves of the line: e = c(x) + d - (m-1)
  vector<pair<int,int>> B; bracketsOf(at, pos, B); VI cov(m, 0); for (auto& b : B) for (int x = b.first + 1; x < b.second; x++) cov[x]++;
  int zeroCh = 0, posCh = 0, negCh = 0; for (int x = 0; x < m; x++) { int dg = 0, d = 0; for (auto& b : B) if (b.first == x || b.second == x) { dg++; d = b.second - b.first; }
    if (dg != 1) continue; int e = cov[x] + d - (m - 1); if (e == 0) zeroCh++; else if (e > 0) posCh++; else negCh++; }
  int b4, shd, npar; nStages(at, b4, shd, npar);
  char buf[600]; snprintf(buf, sizeof buf, "b4=%d\tshad=%d\tnpar=%d\tn=%d\tm=%d\tr=%d\tlive=%d\text=%d\tnT=%d\tnN=%d\tnsg=%zu\tW=%d\tWok=%d\tWshort=%d\tWfar=%d\tWend=%d\tkidsEnd=%d\tmissLeaf=%d\tmissDeep=%d\tmissHubLeaf=%d\tmissTip=%d\tch0=%d\tchp=%d\tchn=%d",
    b4, shd, npar, n, m, r, live, ex, nT, nN, sg.size(), W, Wok, Wshort, Wfar, Wend, kidsEnd, missLeaf, missDeep, missHubLeaf, missTip, zeroCh, posCh, negCh);
  string line; for (int v : at) line += to_string(v) + " ";
  return string(buf) + "\tsg=" + ks + "\toffs=" + offs + "\tline=" + line;
}
// check of the sorted-gap evolution rule under single (T2) inserts; also counts sorted gaps created by N moves
static long SGN = 0, SGBAD = 0, NMOV = 0, NNEW = 0, NNEWMAX = 0; static map<int,long> NNEWHIST;
static void sgCheck(const VI& at, const vector<Mv>& mv) {
  vector<pair<int,int>> sg; sortedGaps(at, sg); int m = at.size(); map<int,int> oldk; for (auto& x : sg) oldk[x.first] = x.second;
  VI pos; posOf(at, pos);
  for (auto& x : mv) { VI b = applyIns(at, x); vector<pair<int,int>> sg2; sortedGaps(b, sg2); map<int,int> newk; for (auto& y : sg2) newk[y.first] = y.second;
    if (x.nv == 2) { NMOV++; int cnt = 0; // sorted gaps of b not explained as images of old sorted gaps or gaps next to new dots
      set<int> img; for (auto& o : oldk) { int g = o.first; int gg = g + (g > x.s[0]) ; gg += (gg > x.s[1]); img.insert(gg); img.insert(gg+1); img.insert(gg-1); }
      for (auto& y : newk) if (!img.count(y.first) && y.first != x.s[0] && y.first != x.s[0] + 1 && y.first != x.s[1] && y.first != x.s[1] + 1) cnt++;
      NNEWHIST[cnt]++; continue; }
    SGN++; int g0 = x.s[0]; int k0 = oldk.count(g0) ? oldk[g0] : -99; int par = -1; for (int y : A[x.v[0]]) if (pos[y] >= 0) par = y;
    int ps = pos[par] + (pos[par] >= g0); int lo = min(g0, ps), hi = max(g0, ps);
    map<int,int> pred; bool bad = (k0 < 0);
    for (auto& o : oldk) { int g = o.first, k = o.second; if (g == g0) continue; int gg = g > g0 ? g + 1 : g; bool c = lo < gg && gg <= hi;
      if (k < k0 && !c) pred[gg] = k; else if (k > k0 && c) pred[gg] = k + 1; else if (k == k0) pred[gg] = k + c; }
    { bool cl = lo < g0 && g0 <= hi, cr = lo < g0 + 1 && g0 + 1 <= hi; pred[g0] = k0 + cl; pred[g0 + 1] = k0 + cr; }
    if (pred != newk) bad = true;
    if (bad) { SGBAD++; if (SGBAD < 5) fprintf(stderr, "SGCHECK mismatch m=%d g0=%d k0=%d\n", m, g0, k0); } }
}
// exact classification of every reachable line (class as chosen, no rule), status memo by line hash
static int ROWSMIN = 0; static map<tuple<int,int,int>, long> SUMC; static bool RESERVEMODE = false; static unordered_map<u64, char> ST; static vector<pair<VI,char>> NEAR; static int RMAX = 4;
static vector<VI> FULL; static unordered_set<u64> FULLSEEN; static int OPSMAX = 0; static int SAMPLEK = 0; static VI SLIST; static double SAMPLECAP = 5; static vector<pair<VI,char>> OPEN;
static bool clsLive(const VI& at) {
  if ((int)at.size() == n) { if (FULLSEEN.insert(lineHash(at, 0)).second) FULL.push_back(at); return true; }
  u64 h = lineHash(at, 0); auto it = ST.find(h); if (it != ST.end()) return it->second;
  vector<Mv> mv; genForward(at, 0, mv); bool live = false;
  if (getenv("SGCHECK")) sgCheck(at, mv);
  for (auto& x : mv) { VI b = applyIns(at, x); if (clsLive(b)) live = true; }
  ST[h] = live; if (n - (int)at.size() <= RMAX) NEAR.push_back({at, (char)live}); if ((int)at.size() <= OPSMAX) OPEN.push_back({at, (char)live}); return live; }
// big-search dump: certified dead lines (fully explored, uncapped) and live lines (on the found chain) near the end
static FILE* DUMPF = nullptr; static map<int,int> DUMPCNT; static unordered_set<u64> DUMPSEEN; static int DUMPMAX = 200; static string DUMPTAG;
static void dumpLine(const VI& at, int live) { int r = n - at.size(); if (!DUMPF || r > RMAX || r < 1) return; if (!live && PINV >= 0) return;   // pinned restarts forbid the left end gap: their dead lines are not dead in the class
  u64 h = lineHash(at, 0) ^ (u64)live; if (!DUMPSEEN.insert(h).second) return; int key = r * 2 + live; if (DUMPCNT[key]++ >= DUMPMAX) return;
  fprintf(DUMPF, "tag=%s\t%s\n", DUMPTAG.c_str(), feat(at, live).c_str()); fflush(DUMPF); }

// ---------------- method: DFS with restarts ----------------
static unordered_set<u64> DEAD; static long DFSCAP; static vector<VI> PATH; static bool DFSCAPPED;
static double NOISE = 3; static int RESK = 0, PINK = 0; static bool PINMIX = false;
static int FMAX = 0;
static bool finishReservoir(const VI& at, int nTwo, vector<VI>& tail) {   // RESV on an end slot: add its held leaves
  tail.clear(); if (at[0] != RESV && at.back() != RESV) return false; VI cur = at; VI pos;
  for (int c : A[RESV]) if (RESERVED[c]) { posOf(cur, pos); if (pos[c] >= 0) continue; int m = cur.size();
      Mv mv{1, {cur[0] == RESV ? m : 0, -1}, {c, -1}, 0}; VI b = applyIns(cur, mv); VI bp; posOf(b, bp);
      if (!ruleOK(b, bp, mv, nTwo, m)) return false; tail.push_back(b); cur = b; }
  return true; }
static string OLDESTDEAD, FROMSPEC; static vector<VI> FROMLINE; static vector<VI> DEEPPATH; static int DIVEMAX = 0; static long DEATHCAP = 0; static long SAMPLEEXT = 0; static int PRUNER = 0; static long NEXTCALLS = 0, NEXTPRUNED = 0;
static bool dfs(const VI& at, int nTwo) {
  if (getenv("SHOWSTUCK") && (int)at.size() > FMAX && (int)at.size() >= n - 4) { VI pos; posOf(at, pos);
    fprintf(stderr, "stuck-candidate m=%zu ends: %d(%d unplaced kids) %d(%d) | unplaced:", at.size(), at[0], 0, at.back(), 0);
    for (int v = 0; v < n; v++) if (pos[v] < 0) { int p = -1; for (int y : A[v]) if (pos[y] >= 0) p = y; fprintf(stderr, " %d[par slot %d deg %zu]", v, p >= 0 ? pos[p] : -1, A[v].size()); }
    fprintf(stderr, "\n"); }
  if ((int)at.size() > DIVEMAX && PINV < 0) { DEEPPATH = PATH; DIVEMAX = at.size(); }
  FMAX = max(FMAX, (int)at.size());
  if (SAMPLEEXT > 0 && n - (int)at.size() >= 1 && n - (int)at.size() <= 20 && (rng() % 100000) < SAMPLEEXT) {
    auto t0 = Clock::now(); int e = extendable(at); double el = chrono::duration<double>(Clock::now() - t0).count();
    fprintf(stderr, "sampleext r %d ext %d nodes %ld sec %.4f\n", (int)(n - at.size()), e, EXN, el); }
  if (PRUNER > 0 && n - (int)at.size() <= PRUNER && n - (int)at.size() >= 2) { int e = extendable(at); NEXTCALLS++; if (e == 0) { NEXTPRUNED++; return false; } }
  if ((int)at.size() == n) return true;
  if (RESV >= 0 && (int)at.size() + NRES == n) { vector<VI> tail; if (finishReservoir(at, nTwo, tail)) { for (auto& t : tail) PATH.push_back(t); return true; } return false; }
  if (timeUp()) { DFSCAPPED = true; return false; }
  if (++NODES > DFSCAP) { DFSCAPPED = true; return false; }
  u64 h = lineHash(at, nTwo) ^ ((u64)(RESV + 2) * 0xa0761d6478bd642fULL) ^ ((u64)(PINV + 2) * 0xe7037ed1a0b428dbULL); if (DEAD.count(h)) return false;
  vector<Mv> mv; genForward(at, nTwo, mv);
  if (getenv("CHECKN") && CLS == 1) { vector<Mv> g2; FORCEGENERIC = true; genForward(at, nTwo, g2); FORCEGENERIC = false;
    VI pp; posOf(at, pp); auto key = [&](const Mv& x) { vector<u64> r; for (int t = 0; t < x.nv; t++) { int par = -1; for (int y : A[x.v[t]]) if (pp[y] >= 0) par = y; r.push_back((u64)x.s[t] * 1000003ULL ^ rh(x.v[t], par)); } sort(r.begin(), r.end()); u64 h = x.nv; for (auto z : r) h = h * 0x9e3779b97f4a7c15ULL + z; return h; };
    set<u64> a, b; for (auto& x : mv) a.insert(key(x)); for (auto& x : g2) if (x.nv == 1 || (x.flags & 1)) b.insert(key(x));
    static long nchk = 0, nbad = 0; nchk++; if (a != b) { nbad++; fprintf(stderr, "CHECKN mismatch m=%zu direct %zu generic %zu\n", at.size(), a.size(), b.size()); }
    if (nchk % 20000 == 0) fprintf(stderr, "CHECKN %ld states, %ld mismatches\n", nchk, nbad); }
  vector<pair<double, VI>> ch; ch.reserve(mv.size());
  for (auto& x : mv) { VI b = applyIns(at, x); ch.push_back({-(double)score(b, nTwo + (x.nv == 2)) - NOISE * 100 * (rng() % 1000) / 1000.0, b}); }
  vector<int> ord(ch.size()); iota(ord.begin(), ord.end(), 0); sort(ord.begin(), ord.end(), [&](int a, int b) { return ch[a].first < ch[b].first; });
  bool capBefore = DFSCAPPED;
  for (int i : ord) { int t = nTwo + (ch[i].second.size() == at.size() + 2); PATH.push_back(ch[i].second);
    if (dfs(ch[i].second, t)) return true; PATH.pop_back(); if (DFSCAPPED && !capBefore) return false; }
  DEAD.insert(h); dumpLine(at, 0); return false;
}
static long luby(int i) { int k = 1; while ((1L << k) - 1 < i + 1) k++; if ((1L << k) - 1 == i + 1) return 1L << (k - 1); return luby(i - (1 << (k - 1)) + 1); }
static Result runDFS(long baseCap, bool exhaust) {
  Result R; R.method = "dfs"; DEAD.clear(); auto SE = startEdges(); auto ce = centreEdge();
  if (exhaust) { bool anyCap = false;
    for (auto& e : SE) { VI at = {e.first, e.second}; PATH = {at}; DFSCAP = LONG_MAX; DFSCAPPED = false;
      if (dfs(at, 0)) { R.found = true; R.chain = PATH; return R; } if (DFSCAPPED) { anyCap = true; break; } }
    R.exhausted = !anyCap; return R; }
  VI resC; if (RESK > 0) {   // reservoir candidates: most leaf children first
    vector<pair<int,int>> c; for (int v = 0; v < n; v++) { int l = 0; for (int y : A[v]) if (A[y].size() == 1) l++; if (l > 0) c.push_back({-l, v}); }
    sort(c.begin(), c.end()); for (int i = 0; i < (int)c.size() && i < RESK; i++) resC.push_back(c[i].second); }
  for (int r = 0; !timeUp(); r++) {
    if (!resC.empty()) { RESV = resC[r % resC.size()]; RESERVED.assign(n, 0); NRES = 0;
      for (int y : A[RESV]) if (A[y].size() == 1) { RESERVED[y] = 1; NRES++; } if (NRES >= n - 2) RESV = -1; }
    pair<int,int> e = r == 0 ? ce : SE[rng() % SE.size()]; if (rng() & 1) swap(e.first, e.second);
    PINV = -1;
    if (PINK > 0 && (!PINMIX || r % 2 == 1)) { vector<pair<int,int>> c; for (int v = 0; v < n; v++) { int l = 0; for (int y : A[v]) if (A[y].size() == 1) l++; c.push_back({-l, v}); }
      sort(c.begin(), c.end()); PINV = c[(r / (PINMIX ? 2 : 1)) % min(PINK, (int)c.size())].second; int y = A[PINV][rng() % A[PINV].size()]; e = {PINV, y};
      if (!RULE.startOk(e.first, e.second)) { PINV = -1; continue; } }
    if (RESV >= 0 && (RESERVED[e.first] || RESERVED[e.second])) continue;
    VI at = {e.first, e.second}; PATH = {at}; DFSCAP = NODES + baseCap * luby(r); DFSCAPPED = false;
    if (dfs(at, 0)) { R.found = true; R.chain = PATH; return R; } }
  return R; }


// ---------------- method: jump (re-dive from a random cut of the best dive) ----------------
// Motivation (death depth): failed dives are dead from about the middle on, while DFS backtracking spends its budget
// in the last few levels. Here each step cuts the current best dive at a uniformly random depth and re-dives from
// there with a small DFS budget; the new dive replaces the current one if it reaches at least as many dots.
static long JUMPCAP = 200; static double JUMPFRESH = 0.1;
static Result runJump() {
  Result R; R.method = "jump"; DEAD.clear(); auto SE = startEdges(); auto ce = centreEdge();
  vector<VI> cur; int curBest = 0;
  for (int it = 0; !timeUp(); it++) {
    vector<VI> prefix; PINV = -1;
    if (cur.empty() || (rng() % 1000) < JUMPFRESH * 1000) { pair<int,int> e = it == 0 ? ce : SE[rng() % SE.size()]; if (rng() & 1) swap(e.first, e.second); prefix = {{e.first, e.second}}; }
    else { int c = rng() % cur.size(); prefix.assign(cur.begin(), cur.begin() + c + 1); }
    VI at = prefix.back(); int nTwo = 0; for (size_t i = 1; i < prefix.size(); i++) nTwo += prefix[i].size() == prefix[i - 1].size() + 2;
    PATH = {at}; DFSCAP = NODES + JUMPCAP; DFSCAPPED = false; FMAX = max(FMAX, (int)at.size());
    int before = FMAX; (void)before;
    // track the deepest line of this dive
    bool ok = dfs(at, nTwo);
    vector<VI> full = prefix; full.insert(full.end(), PATH.begin() + 1, PATH.end());
    if (ok) { R.found = true; R.chain = full; return R; }
    // PATH after a failed dfs is back to {at}; use DEEPPATH (deepest unpinned path) of this dive if it starts at `at`
    if (!DEEPPATH.empty() && DEEPPATH[0] == at) { vector<VI> cand = prefix; cand.insert(cand.end(), DEEPPATH.begin() + 1, DEEPPATH.end());
      if ((int)cand.back().size() >= curBest || cur.empty()) { cur = cand; curBest = cand.back().size(); } }
    DEEPPATH.clear(); DIVEMAX = 0;
  }
  return R; }

// ---------------- method: nested Monte Carlo search (Cazenave 2009) ----------------
// level 0 = one randomised greedy dive (children ranked by the line score plus noise); level L: at each step try every
// child with a level L-1 search and follow the best sequence seen so far. Value = number of dots reached.
static void childrenScored(const VI& at, int nTwo, vector<pair<double, pair<VI,int>>>& ch) {
  vector<Mv> mv; genForward(at, nTwo, mv); NODES++; ch.clear();
  for (auto& x : mv) { VI b = applyIns(at, x); int t = nTwo + (x.nv == 2);
    ch.push_back({(double)score(b, t) + NOISE * 100 * (rng() % 1000) / 1000.0, {b, t}}); } }
static int rollout(VI at, int nTwo, vector<VI>& seq) {
  vector<pair<double, pair<VI,int>>> ch;
  while ((int)at.size() < n && !timeUp()) {
    if (RESV >= 0 && (int)at.size() + NRES == n) { vector<VI> tail; if (finishReservoir(at, nTwo, tail)) { for (auto& t : tail) seq.push_back(t); return n; } break; }
    childrenScored(at, nTwo, ch); if (ch.empty()) break;
    int bi = 0; for (int i = 1; i < (int)ch.size(); i++) if (ch[i].first > ch[bi].first) bi = i;
    at = ch[bi].second.first; nTwo = ch[bi].second.second; seq.push_back(at); }
  return at.size(); }
static int nmcs(int level, VI at, int nTwo, vector<VI>& out) {
  if (level == 0) return rollout(at, nTwo, out);
  vector<VI> best; int bestVal = -1; vector<VI> seq; vector<int> seqT; vector<pair<double, pair<VI,int>>> ch;
  while ((int)at.size() < n && !timeUp()) {
    childrenScored(at, nTwo, ch); if (ch.empty()) break;
    for (auto& c : ch) { vector<VI> s = {c.second.first}; int v = nmcs(level - 1, c.second.first, c.second.second, s);
      if (v > bestVal) { bestVal = v; best = seq; best.insert(best.end(), s.begin(), s.end()); }
      if (bestVal == n || timeUp()) break; }
    if (bestVal == n || best.size() <= seq.size()) break;
    VI nxt = best[seq.size()]; nTwo += (nxt.size() == at.size() + 2); at = nxt; seq.push_back(nxt); }
  if (bestVal < (int)at.size()) { best = seq; bestVal = at.size(); }
  out.insert(out.end(), best.begin(), best.end()); return bestVal; }
static int NMCSLEVEL = 1;
static Result runNMCS() {
  Result R; R.method = "nmcs"; auto SE = startEdges(); auto ce = centreEdge();
  for (int r = 0; !timeUp(); r++) {
    pair<int,int> e = r == 0 ? ce : SE[rng() % SE.size()]; if (rng() & 1) swap(e.first, e.second);
    VI at = {e.first, e.second}; vector<VI> seq = {at}; int v = nmcs(NMCSLEVEL, at, 0, seq); FMAX = max(FMAX, v);
    if (v == n) { R.found = true; R.chain = seq; return R; } }
  return R; }

// ---------------- method: beam over sizes ----------------
struct BNode { VI at; int par; int nTwo; long score; };
static Result runBeam(int W0) {
  Result R; R.method = "beam"; auto SE = startEdges();
  for (long W = W0; !timeUp(); W = min(W * 2, 1L << 40)) {
    bool truncated = false; vector<BNode> pool; vector<vector<int>> level(n + 1); vector<unordered_set<u64>> seen(n + 1);
    for (auto& e : SE) { VI at = {e.first, e.second}; u64 h = lineHash(at, 0); if (seen[2].insert(h).second) { pool.push_back({at, -1, 0, 0}); level[2].push_back(pool.size() - 1); } }
    vector<Mv> mv;
    for (int m = 2; m < n && !timeUp(); m++) {
      // select the best W of level m (already complete: fed by m-1 and m-2)
      auto& L = level[m];
      for (int id : L) pool[id].score = score(pool[id].at, pool[id].nTwo) * 1000 + (long)(rng() % 1000);
      sort(L.begin(), L.end(), [&](int a, int b) { return pool[a].score > pool[b].score; });
      if ((long)L.size() > W) { L.resize(W); truncated = true; }
      for (int id : L) { if (timeUp()) break; VI at = pool[id].at; int t = pool[id].nTwo; genForward(at, t, mv); NODES++;
        for (auto& x : mv) { VI b = applyIns(at, x); int tt = t + (x.nv == 2); u64 h = lineHash(b, tt);
          if (!seen[b.size()].insert(h).second) continue; pool.push_back({b, id, tt, 0}); level[b.size()].push_back(pool.size() - 1);
          if ((int)b.size() == n) { vector<VI> ch; for (int c = pool.size() - 1; c >= 0; c = pool[c].par) ch.push_back(pool[c].at); reverse(ch.begin(), ch.end());
            R.found = true; R.chain = ch; return R; } } }
      if (level[m + 1].empty() && (m + 2 > n || level[m + 2].empty())) break;   // beam died
      vector<int>().swap(level[m]);
    }
    if (!truncated && !timeUp()) { R.exhausted = true; return R; }   // nothing was cut: the whole reachable set was seen
  }
  return R; }

// ---------------- method: backward peel from annealed graceful lines ----------------
static bool annealLine(VI& lab, long iters) {   // lab[v] = slot; graceful labelling of the whole tree
  lab.resize(n); iota(lab.begin(), lab.end(), 0); shuffle(lab.begin(), lab.end(), rng);
  VI cnt(n, 0); int distinct = 0; for (auto& e : TE) if (!cnt[abs(lab[e.first] - lab[e.second])]++) distinct++;
  double T = 2.0; VI inc;
  for (long it = 0; it < iters; it++) {
    if (distinct == n - 1) return true;
    int x = rng() % n, y = rng() % n; if (x == y) continue;
    inc.clear(); for (int z : A[x]) inc.push_back(z);
    auto delta = [&](int sign) { int d = 0;   // apply removal (sign=-1) or addition (+1) of edges at x and y
      for (int z : A[x]) { int L = abs(lab[x] - lab[z]); if (sign < 0) { if (--cnt[L] == 0) d--; } else { if (cnt[L]++ == 0) d++; } }
      for (int z : A[y]) if (z != x) { int L = abs(lab[y] - lab[z]); if (sign < 0) { if (--cnt[L] == 0) d--; } else { if (cnt[L]++ == 0) d++; } }
      return d; };
    int d1 = delta(-1); swap(lab[x], lab[y]); int d2 = delta(+1); int dd = d1 + d2;
    if (dd >= 0 || (rng() % 1000000) < 1e6 * exp(dd / T)) distinct += dd;
    else { delta(-1); swap(lab[x], lab[y]); delta(+1); }
    T = max(0.15, T * 0.99999);
  }
  return distinct == n - 1;
}
static int BMIN; static vector<VI> BPATH; static long BCAP; static bool BCAPPED;
static bool bdfs(const VI& at, int nTwoAbove) {   // BPATH holds lines from the top down
  BMIN = min(BMIN, (int)at.size());
  if (at.size() == 2) return RULE.startOk(at[0], at[1]);
  if (timeUp() || ++NODES > BCAP) { BCAPPED = true; return false; }
  u64 h = lineHash(at, nTwoAbove) ^ 0x5555; if (DEAD.count(h)) return false;
  vector<Mv> mv; genBackward(at, nTwoAbove, mv);
  vector<pair<double, VI>> ch;
  for (auto& x : mv) { VI s = applyDel(at, x); double sc = (s.size() == 2 ? 1e9 : 0) + (rng() % 1000);
    ch.push_back({-sc, s}); }
  sort(ch.begin(), ch.end(), [](auto& a, auto& b) { return a.first < b.first; });
  bool capBefore = BCAPPED;
  for (auto& c : ch) { int t = nTwoAbove + (c.second.size() + 2 == at.size()); BPATH.push_back(c.second);
    if (bdfs(c.second, t)) return true; BPATH.pop_back(); if (BCAPPED && !capBefore) return false; }
  DEAD.insert(h); return false; }
static long BACKITERS = 0; static int BACKDEPTHBEST = 0;
static Result runBack(long capPerLine) {
  Result R; R.method = "back"; DEAD.clear();
  if (BACKITERS == 0) BACKITERS = 400000L * n;
  while (!timeUp()) {
    VI lab; if (!annealLine(lab, BACKITERS)) continue;
    VI at(n); for (int v = 0; v < n; v++) at[lab[v]] = v;
    BPATH = {at}; BCAP = NODES + capPerLine; BCAPPED = false; BMIN = n; long n0 = NODES;
    bool ok = bdfs(at, 0); if (getenv("BACKSTAT")) fprintf(stderr, "backline n %d reached %d nodes %ld capped %d\n", n, BMIN, NODES - n0, (int)BCAPPED);
    if (ok) { reverse(BPATH.begin(), BPATH.end()); R.found = true; R.chain = BPATH; return R; }
  }
  return R; }

// ---------------- main ----------------
int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: bigbuild T|N|B|A [--cap SEC] [--seed S] [--rule SPEC] [--method dfs|beam|back|mix] [--beam W] [--chain FILE] [--exhaust]\n"); return 2; }
  string c = argv[1]; CLS = c == "T" ? 0 : c == "N" ? 1 : c == "B" ? 2 : c == "A" ? 3 : -1; if (CLS < 0) { fprintf(stderr, "bad class\n"); return 2; }
  double cap = 10; u64 seed = 1; string ruleSpec, method = "dfs", chainFile, tagp = "t"; int beamW = 8; bool exhaust = false, verbose = false; long dfsCap = 1000, backCap = 20000; int pinOpt = -1; bool pinmixOpt = false, nopinmix = false; bool classifyMode = false; 
  for (int i = 2; i < argc; i++) { string a = argv[i];
    auto nx = [&]() { if (i + 1 >= argc) { fprintf(stderr, "missing value for %s\n", a.c_str()); exit(2); } return string(argv[++i]); };
    if (a == "--cap") cap = stod(nx()); else if (a == "--seed") seed = stoull(nx()); else if (a == "--rule") ruleSpec = nx();
    else if (a == "--method") method = nx(); else if (a == "--beam") beamW = stoi(nx()); else if (a == "--chain") chainFile = nx();
    else if (a == "--tag") tagp = nx(); else if (a == "--exhaust") exhaust = true; else if (a == "-v") verbose = true;
    else if (a == "--dfscap") dfsCap = stol(nx()); else if (a == "--backcap") backCap = stol(nx()); else if (a == "--scorew") SCOREW = stoi(nx());
    else if (a == "--noise") NOISE = stod(nx()); else if (a == "--score") SCOREMODE = stoi(nx()); else if (a == "--weights") { string w = nx(); for (char& ch : w) if (ch == ',') ch = ' '; stringstream ws(w); for (int q = 0; q < 6; q++) ws >> WTS[q]; }
    else if (a == "--pin") pinOpt = stoi(nx()); else if (a == "--pinmix") pinmixOpt = true; else if (a == "--nopinmix") nopinmix = true;
    else if (a == "--sample") { SAMPLEK = stoi(nx()); string l = nx(); for (char& ch : l) if (ch == ',') ch = ' '; stringstream q(l); int v; while (q >> v) SLIST.push_back(v); sort(SLIST.begin(), SLIST.end()); SAMPLECAP = stod(nx()); } else if (a == "--qw") QW = stod(nx()); else if (a == "--opening") { classifyMode = true; OPSMAX = stoi(nx()); RMAX = 0; ROWSMIN = 1000; EXTON = 0; } else if (a == "--classify") { classifyMode = true; RMAX = stoi(nx()); } else if (a == "--dump") { DUMPF = fopen(nx().c_str(), "a"); RMAX = stoi(nx()); } else if (a == "--noext") EXTON = 0; else if (a == "--rowsmin") ROWSMIN = stoi(nx()); else if (a == "--reserve2") { RESERVEMODE = true; classifyMode = true; RMAX = 0; NOAUT = true; } else if (a == "--ew") EW = stod(nx()); else if (a == "--hw") HW = stod(nx()); else if (a == "--gw") GW = stod(nx()); else if (a == "--death") DEATHCAP = stol(nx()); else if (a == "--from") FROMSPEC = nx(); else if (a == "--generic") FORCEGENERIC = true; else if (a == "--jumpcap") JUMPCAP = stol(nx()); else if (a == "--jumpfresh") JUMPFRESH = stod(nx()); else if (a == "--sampleext") SAMPLEEXT = stol(nx()); else if (a == "--prune") PRUNER = stoi(nx()); else if (a == "--excap") EXCAP = stol(nx());
    else if (a == "--level") NMCSLEVEL = stoi(nx()); else if (a == "--reserve") RESK = stoi(nx()); else if (a == "--resbonus") RESBONUS = stol(nx());
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 2; } }
  // defaults found by the coarse scan: pin a leaf-rich vertex at slot 0 on (every / every other) restart
  PINK = pinOpt >= 0 ? pinOpt : 2; PINMIX = pinmixOpt || !nopinmix;
  FILE* cf = chainFile.empty() ? nullptr : fopen(chainFile.c_str(), "a");
  string line; int idx = 0;
  while (getline(cin, line)) {
    if (line.empty() || line[0] == '#') continue; string tag = tagp + to_string(idx++);
    TE.clear(); n = 0;
    { stringstream ss(line); string first; ss >> first;
      if (first == "TREE") { int nn, root; ss >> tag >> nn >> root; int a, b; while (ss >> a >> b) TE.push_back({a, b}); }
      else { string s = line; for (char& ch : s) if (ch == '-') ch = ' '; stringstream s2(s); int a, b; while (s2 >> a >> b) TE.push_back({a, b}); } }
    for (auto& e : TE) n = max(n, max(e.first, e.second) + 1);
    if ((int)TE.size() != n - 1) { printf("tree %s n %d result BADINPUT (not a tree: %zu edges)\n", tag.c_str(), n, TE.size()); fflush(stdout); continue; }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear();
    DIST.assign(n, vector<short>(n, -1)); for (int s = 0; s < n; s++) { VI q = {s}; DIST[s][s] = 0; for (size_t i = 0; i < q.size(); i++) for (int y : A[q[i]]) if (DIST[s][y] < 0) { DIST[s][y] = DIST[s][q[i]] + 1; q.push_back(y); } }
    rng.seed(seed * 1000003ULL + idx); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng();
    HUBLEAF.assign(n, 0); for (int v = 0; v < n; v++) if (A[v].size() == 1) { int p = A[v][0]; int l = 0; for (int y : A[p]) if (A[y].size() == 1) l++; if (l >= 2) HUBLEAF[v] = 1; }
    RuleCtx C{n, &A, &DIST}; RULE = makeRule(ruleSpec, C); initQ();
    auto t0 = Clock::now(); NODES = 0; Result R;
    auto until = [&](double frac) { DEADLINE = t0 + chrono::milliseconds((long)(cap * 1000 * frac)); };
    DUMPTAG = tag; DUMPCNT.clear(); DUMPSEEN.clear();
    if (classifyMode) { ST.clear(); NEAR.clear(); OPEN.clear(); auto SE = startEdges(); bool any = false;
      for (auto& e : SE) { VI at = {e.first, e.second}; if (clsLive(at)) any = true; }
      if (OPSMAX > 0) { printf("T %s %d", tag.c_str(), n); for (auto& e : TE) printf(" %d-%d", e.first, e.second); printf(" buildable %d lines %zu\n", (int)any, ST.size());
        for (auto& x : OPEN) { printf("O %s %zu %d ", tag.c_str(), x.first.size(), (int)x.second); for (size_t i = 0; i < x.first.size(); i++) printf(i ? ",%d" : "%d", x.first[i]); printf("\n"); }
        fflush(stdout); continue; }
      if (RESERVEMODE) { // P: v on an end slot of some buildable line; R2(w,v): w on an end slot and v has a T2 slot not at w's outer end gap
        vector<char> P(n, 0); vector<vector<char>> R2(n, vector<char>(n, 0)); vector<char> PT(n, 0);
        for (auto& L : FULL) { int m = L.size(); vector<pair<int,int>> sg; sortedGaps(L, sg); VI pos; posOf(L, pos);
          P[L[0]] = P[L[m - 1]] = 1;
          for (int v = 0; v < n; v++) { int s = pos[v]; for (auto& x : sg) if (lam(x.first, s) == m - x.second) { PT[v] = 1;
              int g = x.first; if (g != 0) R2[L[0]][v] = 1; if (g != m) R2[L[m - 1]][v] = 1; } } }
        // Q2(w,v): v has a T2 slot in L, and after a leaf on v there, w has a T2 slot in the new line
        vector<vector<char>> Q2(n, vector<char>(n, 0));
        for (auto& L : FULL) { int m = L.size(); vector<pair<int,int>> sg; sortedGaps(L, sg); VI pos; posOf(L, pos);
          for (int v = 0; v < n; v++) { int s = pos[v]; for (auto& x : sg) if (lam(x.first, s) == m - x.second) {
              VI L2 = L; L2.insert(L2.begin() + x.first, -1); int m2 = m + 1;
              // sorted gaps of L2: the -1 dot is a leaf on v; compute brackets directly
              vector<pair<int,int>> B; for (int i = 0; i < m2; i++) for (int j = i + 1; j < m2; j++) { int a = L2[i], b = L2[j];
                bool e = (a == -1 && b == v) || (b == -1 && a == v) || (a >= 0 && b >= 0 && find(A[a].begin(), A[a].end(), b) != A[a].end()); if (e) B.push_back({i, j}); }
              VI byLen(m2, -1); bool okg = true; for (int j = 0; j < (int)B.size(); j++) { int len = B[j].second - B[j].first; if (byLen[len] >= 0) okg = false; byLen[len] = j; }
              if (!okg) { fprintf(stderr, "Q2: insert not graceful\n"); continue; }
              VI k(m2 + 2, 0); for (auto& b : B) { k[b.first + 1]++; k[b.second + 1]--; } for (int g = 1; g <= m2; g++) k[g] += k[g - 1];
              VI Ilo(m2, 0), Ihi(m2, m2); { int lo = 0, hi = m2; for (int j = 1; j < m2; j++) { auto& b = B[byLen[m2 - j]]; lo = max(lo, b.first + 1); hi = min(hi, b.second); Ilo[j] = lo; Ihi[j] = hi; } }
              for (int g = 0; g <= m2; g++) { int kk = k[g]; if (!(kk < m2 && Ilo[kk] <= g && g <= Ihi[kk])) continue;
                for (int q = 0; q < m2; q++) if (L2[q] >= 0 && lam(g, q) == m2 - kk) Q2[L2[q]][v] = 1; } } } }
        int badQ = 0; string exq; for (int v = 0; v < n; v++) for (int w = 0; w < n; w++) if (w != v && !Q2[w][v]) { badQ++; if (exq.size() < 40) exq += to_string(w) + ">" + to_string(v) + " "; }
        int badP = 0, badR = 0, badT = 0; string ex;
        for (int v = 0; v < n; v++) { badP += !P[v]; badT += !PT[v]; for (int w = 0; w < n; w++) if (!R2[w][v]) { badR++; if (ex.size() < 40) ex += to_string(w) + ">" + to_string(v) + " "; } }
        printf("RESERVE %s n %d full %zu P_fail %d R2_fail %d port_fail %d Q2_fail %d exQ %s\n", tag.c_str(), n, FULL.size(), badP, badR, badT, badQ, exq.c_str()); fflush(stdout);
        FULL.clear(); FULLSEEN.clear(); continue; }
      long nl = 0, nd = 0; for (auto& x : NEAR) { if (x.second) nl++; else nd++; int rr = n - x.first.size();
        if (rr >= ROWSMIN) printf("tag=%s\t%s\n", tag.c_str(), feat(x.first, x.second).c_str());
        else { int e = EXTON ? extendable(x.first) : -2; SUMC[{rr, (int)x.second, e}]++; } }
      if (getenv("SGCHECK")) { fprintf(stderr, "SGCHECK T2 inserts %ld mismatches %ld; N moves %ld, new sorted gaps away from the new dots:", SGN, SGBAD, NMOV); for (auto& z : NNEWHIST) fprintf(stderr, " %d:%ld", z.first, z.second); fprintf(stderr, "\n"); }
      printf("TREE %s n %d buildable %d lines %zu near_live %ld near_dead %ld\n", tag.c_str(), n, (int)any, ST.size(), nl, nd); fflush(stdout); continue; }
    if (SAMPLEK > 0) {   // sampled openings: random class walks, liveness decided by restarted search from the opening
      printf("T %s %d", tag.c_str(), n); for (auto& e : TE) printf(" %d-%d", e.first, e.second); printf("\n"); fflush(stdout);
      auto SE = startEdges(); DEAD.clear(); PINV = -1; RESV = -1; int smax = *max_element(SLIST.begin(), SLIST.end());
      for (int k = 0; k < SAMPLEK; k++) {
        pair<int,int> e = SE[rng() % SE.size()]; if (rng() & 1) swap(e.first, e.second); VI at = {e.first, e.second};
        vector<VI> rec; size_t si = 0; while (si < SLIST.size() && SLIST[si] <= 2) { rec.push_back(at); si++; }
        while ((int)at.size() < smax) { vector<Mv> mv; genForward(at, 0, mv); if (mv.empty()) break;
          vector<Mv> one, two; for (auto& x : mv) (x.nv == 1 ? one : two).push_back(x);
          const vector<Mv>& pick = (!one.empty() && (two.empty() || (rng() & 1))) ? one : two; at = applyIns(at, pick[rng() % pick.size()]);
          while (si < SLIST.size() && (int)at.size() >= SLIST[si]) { rec.push_back(at); si++; } }
        // decide deepest first; a live line makes every earlier line of the walk live
        vector<string> st(rec.size(), "U"); bool liveBelow = false;
        for (int i = (int)rec.size() - 1; i >= 0; i--) { if (liveBelow) { st[i] = "Li"; continue; }
          auto t1 = Clock::now(); DEADLINE = t1 + chrono::milliseconds((long)(SAMPLECAP * 1000)); string res = "U";
          for (int r = 0; !timeUp(); r++) { PATH = {rec[i]}; DFSCAP = NODES + 1000 * luby(r); DFSCAPPED = false;
            if (dfs(rec[i], 0)) { res = "L"; break; } if (!DFSCAPPED) { res = "D"; break; } }
          st[i] = res; if (res == "L") liveBelow = true; }
        for (size_t i = 0; i < rec.size(); i++) { printf("S %s %d %d %zu %s ", tag.c_str(), n, k, rec[i].size(), st[i].c_str());
          for (size_t j = 0; j < rec[i].size(); j++) printf(j ? ",%d" : "%d", rec[i][j]); printf("\n"); }
        fflush(stdout); }
      continue; }
    if (!FROMSPEC.empty()) { string s = FROMSPEC; for (char& ch : s) if (ch == ',') ch = ' '; stringstream fs(s); VI at; int v; while (fs >> v) at.push_back(v);
      DEADLINE = t0 + chrono::milliseconds((long)(cap * 1000)); PATH = {at}; DFSCAP = LONG_MAX; DFSCAPPED = false; PINV = -1; bool ok = dfs(at, 0);
      printf("from %s m %zu result %s nodes %ld\n", tag.c_str(), at.size(), ok ? "LIVE" : DFSCAPPED ? "UNDECIDED" : "DEAD", NODES); fflush(stdout); continue; }
    if (exhaust) { until(1.0); R = runDFS(0, true); }
    else if (method == "dfs") { until(1.0); R = runDFS(dfsCap, false); }
    else if (method == "beam") { until(1.0); R = runBeam(beamW); }
    else if (method == "back") { until(1.0); R = runBack(backCap); }
    else if (method == "nmcs") { until(1.0); R = runNMCS(); }
    else if (method == "jump") { until(1.0); R = runJump(); }
    else if (method == "mix") { until(0.5); R = runBeam(beamW); if (!R.found) { until(0.75); R = runBack(backCap); } if (!R.found) { until(1.0); R = runDFS(dfsCap, false); } }
    else { fprintf(stderr, "bad method\n"); return 2; }
    RESV = -1; PINV = -1;
    if (DEATHCAP > 0 && !R.found && !DEEPPATH.empty()) {   // walk back along the deepest unpinned path, decide each line exactly
      string s; int firstLive = -1; vector<VI> DP = DEEPPATH; int fm = FMAX;
      for (int i = (int)DP.size() - 1; i >= 0; i--) { VI at = DP[i]; long n0 = NODES; PATH = {at}; DFSCAP = NODES + DEATHCAP; DFSCAPPED = false;
        DEADLINE = Clock::now() + chrono::seconds(3600); bool ok = dfs(at, 0); int r = n - at.size();
        s += " " + to_string(r) + (ok ? "L" : DFSCAPPED ? "?" : "D"); (void)n0;
        if (!ok && !DFSCAPPED) { OLDESTDEAD = ""; for (int v : at) OLDESTDEAD += to_string(v) + " "; }
        if (ok) { firstLive = r;
          if (getenv("CHILDREN")) {   // decide every child of the first live ancestor: which moves kill?
            vector<Mv> mv; genForward(at, 0, mv); VI pos; posOf(at, pos);
            auto summ = [&](const VI& L, int& nsg, int& W, int& S, int& endp) { vector<pair<int,int>> sg; sortedGaps(L, sg); nsg = sg.size(); int m = L.size(); VI ps; posOf(L, ps);
              W = S = endp = 0; for (int s2 = 0; s2 < m; s2++) { bool w = false; for (int y : A[L[s2]]) if (ps[y] < 0) w = true; if (!w) continue; W++;
                if (s2 == 0 || s2 == m - 1) endp = 1; for (auto& x : sg) if (lam(x.first, s2) == m - x.second) { S++; break; } } };
            int nsg0, W0, S0, e0; summ(at, nsg0, W0, S0, e0);
            for (auto& x : mv) { VI b = applyIns(at, x); PATH = {b}; DFSCAP = NODES + DEATHCAP; DFSCAPPED = false; bool okc = dfs(b, x.nv == 2);
              int nsg1, W1, S1, e1; summ(b, nsg1, W1, S1, e1); VI bp; posOf(b, bp);
              string kinds; for (int t = 0; t < x.nv; t++) { int v = x.v[t]; int par = -1; for (int y : A[v]) if (pos[y] >= 0) par = y;
                int lk = 0; for (int y : A[par]) if (A[y].size() == 1) lk++;
                kinds += A[v].size() > 1 ? "inner" : (lk >= 2 ? "hubleaf" : "tip"); kinds += (pos[par] == 0 || pos[par] == (int)at.size() - 1) ? "@end" : "@in"; kinds += t + 1 < x.nv ? "+" : ""; }
              printf("child %s r %d status %s nv %d kinds %s nsg %d %d W %d %d S %d %d endport %d %d\n", tag.c_str(), r, okc ? "L" : DFSCAPPED ? "?" : "D", x.nv, kinds.c_str(), nsg0, nsg1, W0, W1, S0, S1, e0, e1); }
          }
          break; } if (DFSCAPPED) break; }
      printf("death %s n %d deepest %d path:%s firstlive_r %d oldestdead %s\n", tag.c_str(), n, fm, s.c_str(), firstLive, OLDESTDEAD.c_str()); OLDESTDEAD = ""; }
    DEEPPATH.clear(); DIVEMAX = 0;
    double el = chrono::duration<double>(Clock::now() - t0).count();
    const char* res = "UNDECIDED";
    if (R.found) { if (!checkChain(R.chain)) { fprintf(stderr, "INTERNAL: chain failed the re-check for %s\n", tag.c_str()); res = "BADCHAIN"; } else { res = "FOUND"; if (cf) writeChain(cf, tag, R.chain); for (auto& L : R.chain) dumpLine(L, 1); } }
    else if (R.exhausted) res = "NONE";
    if (R.found && getenv("SELFTEST")) { int bad = 0;   // every step of the chain must be found again by the peel generator
      for (size_t i = R.chain.size() - 1; i >= 1; i--) { vector<Mv> mv; genBackward(R.chain[i], 0, mv); bool hit = false;
        VI pm = R.chain[i - 1]; reverse(pm.begin(), pm.end());
        for (auto& x : mv) { VI s = applyDel(R.chain[i], x); if (s == R.chain[i - 1] || s == pm) hit = true; }
        if (!hit) bad++; }
      fprintf(stderr, "selftest %s: %d steps missed by genBackward\n", tag.c_str(), bad); }
    printf("tree %s n %d result %s time %.2f method %s two %d nodes %ld maxdots %d\n", tag.c_str(), n, res, el, R.method.c_str(), R.found ? countTwo(R.chain) : -1, NODES, FMAX); FMAX = 0; fflush(stdout);
  }
  for (auto& z : SUMC) printf("tag=SUMMARY\tr=%d\tlive=%d\text=%d\tcount=%ld\n", get<0>(z.first), get<1>(z.first), get<2>(z.first), z.second);
  if (cf) fclose(cf);
}
