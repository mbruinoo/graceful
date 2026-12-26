// THREE/slope: lists, for the demands the one-cut walk does not close, every word that no single cut settles.
// Based on walk.cpp (reader B). A subtree is dropped only when a cut in the part already read settles it whatever follows.
// Base of A' without listing words. For each demand (n, side of the last step, its size G, p, q) read words from the first step
// (walk A) or from the last step (walk B). At each point ask: does a cut HERE work, whatever the unread rest is? If so, stop.
// "Whatever the rest is": A' for the rest (smaller size), allowed because the rest has a bare inner step not beside a bare end;
// the rests without one, (-,0,00) 1^j (-,0,00), are taken one by one.
#include "solve.h"
static Tables T; typedef u128 M; // sets of d
static M rng(int a, int b) { if (a < 0) a = 0; if (b <= a) return 0; return ((M(1) << b) - 1) & ~((M(1) << a) - 1); } // a..b-1
static bool ENDS = false; // own lead: the first step is free, the last one is asked for ANY place q (p is ignored)
static bool zed(W w) { return !w.at(0) && w.b == (((1ull << w.L) - 1) & ~1ull); } // 0 1^k: the last step is the only two-node, odd places are excluded
struct Piece { int n, P, O; }; // P = nodes on the side of its node at the cut, O = nodes on the side of its outer end
// depths of z that are fine for x: first step on p
static M okxGen(const Piece& x) { if (ENDS) return x.n < 18 ? 0 : rng(0, x.P); return x.n < 18 ? 0 : rng(0, x.P - mu(x.n)); }
// places of u that are fine for y: last step on c
static M okyGen(const Piece& y, int c) { if (y.n < 18 || c < 0 || c >= y.O) return 0; M r = 0; if (c < 2) r |= rng(mu(y.n), y.P); if (c >= mu(y.n)) r |= rng(0, min(2, y.P)); return r; }
static M okxW(W x, int p) { int S[2]; x.sides(S); if (ENDS) { int P = S[(x.L - 1) & 1]; M r = 0; if (x.n() <= T.N) { for (int a = 0; a < S[0]; a++) for (uint32_t m = T.row(x)[a]; m; m &= m - 1) r |= M(1) << (P - 1 - __builtin_ctz(m)); return r; }
    for (int e = 0; e < P; e++) if (!(zed(x) && e % 2)) r |= M(1) << (P - 1 - e); return r; }
  if (p >= S[0]) return 0; int P = S[(x.L - 1) & 1]; M r = 0; int n = x.n();
  if (n <= T.N) { for (uint32_t m = T.row(x)[p]; m; m &= m - 1) r |= M(1) << (P - 1 - __builtin_ctz(m)); return r; }
  for (int e = mu(n); e < P; e++) if (!excluded(x, p, e)) r |= M(1) << (P - 1 - e); return r; }
static M okyR(W yr, int c) { int S[2]; yr.sides(S); if (c < 0 || c >= S[0]) return 0; int Q = S[(yr.L - 1) & 1], n = yr.n(); M r = 0; // yr = y read from its last step
  if (n <= T.N) { return T.row(yr)[c]; }
  if (c < 2) for (int d = mu(n); d < Q; d++) if (!excluded(yr, c, d)) r |= M(1) << d;
  if (c >= mu(n)) for (int d = 0; d < 2 && d < Q; d++) if (!excluded(yr, c, d)) r |= M(1) << d; return r; }
static bool isFree(W x) { for (int i = 1; i < x.L - 1; i++) if (!x.at(i)) { if (i == 1 && !x.at(0)) continue; if (i == x.L - 2 && !x.at(x.L - 1)) continue; return true; } return false; }
static bool fullcut(W w, int p, int q) { for (int c = 1; c < w.L; c++) { W x = w.sub(0, c), y = w.sub(c, w.L); int A[2]; x.sides(A); if (okxW(x, p) & okyR(y.rev(), q - A[(w.L - 1) & 1])) return true; } return false; }
static vector<vector<W>> forms; // rests without a free bare step, by number of nodes
struct Dem { int n, g, G, p, q; }; // g = side of the last step (0 = side of the first)
struct Walk { Dem D; bool B; int S[2]; vector<uint32_t> seen; uint32_t stamp = 0; set<array<u64,4>>* left; vector<array<u64,4>> mine; long steps;
  // letters are read from the outer end of the known piece. Known piece A: x, sides as in w. B: y read backwards, its side 0 is the side g of w.
  int sideOf(int i) { return B ? D.g ^ (i & 1) : i & 1; }
  M known(const Piece& k, int Gk) { return B ? okyGen(k, D.q - (D.G - Gk)) : okxGen(k); }
  M rest(const Piece& r, int Gx) { return B ? okxGen(r) : okyGen(r, D.q - Gx); }
  // one explicit rest r (read from the cut on), known piece either explicit (w) or merged free (cnt)
  bool explicitRest(const W* k, const int cnt[2], int len, int tail, W r) { // sides
    int a[2]; r.sides(a); int s0 = sideOf(len); if (s0) swap(a[0], a[1]); if (a[0] != S[0] - cnt[0] || a[1] != S[1] - cnt[1]) return true; // not a completion
    int endside = sideOf(len + r.L - 1); if (endside != (B ? 0 : D.g)) return true;
    W t{2, (u64)tail}; if (len >= 1) { W j{min(len, 2) + r.L, (len >= 2 ? t.b : t.b >> 1) | r.b << min(len, 2)}; if (!ok000(j)) return true; }
    if (k) { W w{k->L + r.L, k->b | r.b << k->L}; if (B) w = w.rev(); if ((ENDS ? zed(w) && D.q % 2 : excluded(w, D.p, D.q)) || fullcut(w, D.p, D.q)) return true; mine.push_back({(u64)w.L, w.b, (u64)D.p, (u64)D.q}); return true; }
    int c[2] = {cnt[0], cnt[1]}; for (int m = 0; m < r.L; m++) { // cut after m more steps
      if (m) { int s = sideOf(len + m - 1); c[s]++; if (r.at(m - 1)) c[!s]++; }
      int zs = sideOf(len + m - 1); Piece K{c[0] + c[1], c[zs], B ? c[D.g] : c[0]}; W rr = r.sub(m, r.L); int Gk = c[D.g];
      M a1 = known(K, Gk), b1 = B ? okxW(rr.rev(), D.p) : okyR(rr.rev(), D.q - Gk); if (a1 & b1) return true; }
    return false; }
  // k: explicit known piece or null; tail = last two letters (older letter is bit 0)
  bool go(const W* k, int c0, int c1, int len, int tail) { steps++; int cnt[2] = {c0, c1}; int n = c0 + c1, m = D.n - n; if (m <= 0) return false; int R0 = S[0] - c0, R1 = S[1] - c1;
    if (3 * min(R0, R1) < m - 1) return true; // no word has such sides
    if (m < 18 && !(B && 0)) return false;
    if (!k) { size_t h = (((size_t)n * 128 + c0) * 4 + tail) * 2 + (len & 1); if (seen[h] == stamp) return true; seen[h] = stamp; }
    int zs = sideOf(len - 1); Piece R{m, S[!zs] - cnt[!zs], B ? S[0] - c0 : D.G - cnt[D.g]}; M a;
    if (k) a = B ? okyR(*k, D.q - (D.G - cnt[D.g])) : okxW(*k, D.p); else a = known({n, cnt[zs], B ? cnt[D.g] : c0}, cnt[D.g]);
    if (a & rest(R, cnt[D.g])) { for (W r : forms[m]) if (!explicitRest(k, cnt, len, tail, r)) return false; return true; }
    for (int l = 0; l < 2; l++) { if (!l && len >= 2 && tail == 0) continue; int s = sideOf(len); int d[2] = {c0, c1}; d[s]++; if (l) d[!s]++; int t2 = (tail >> 1) | l << 1; if (len == 0) t2 = l << 1;
      if (k) { W w{k->L + 1, k->b | (u64)l << k->L}; bool ex = w.n() <= T.N || !isFree(w); if (!go(ex ? &w : nullptr, d[0], d[1], len + 1, t2)) return false; }
      else if (!go(nullptr, d[0], d[1], len + 1, t2)) return false; }
    return true; }
  bool run(const Dem& d, bool b) { D = d; B = b; S[D.g] = D.G; S[!D.g] = D.n - D.G; if (seen.empty()) seen.assign(128 * 1024 * 8, 0); stamp++; mine.clear(); steps = 0;
    for (int l = 0; l < 2; l++) { W w{1, (u64)l}; int s = sideOf(0); int c[2] = {0, 0}; c[s]++; if (l) c[!s]++; if (!go(&w, c[0], c[1], 1, l << 1)) return false; } return true; } };

struct Lister { Dem D; int S[2]; vector<array<u64,4>> out; long nodes=0; long cap;
  // Merged states (n, c0, last two letters, parity of the number of steps) of FREE beginnings with > T.N nodes:
  // shut(state) = every completion has a cut that works by A' alone, whatever the beginning was. Such subtrees are dropped.
  unordered_map<u64,char> memo; Walk wk;
  bool shut(int c0,int c1,int len,int tail) { int n=c0+c1,m=D.n-n,cnt[2]={c0,c1}; if (m<=0) return false; int R0=S[0]-c0,R1=S[1]-c1; if (R0<0||R1<0||3*min(R0,R1)<m-1) return true; if (m<18) return false;
    u64 h=(((u64)n*256+c0)*4+tail)*2+(len&1); auto it=memo.find(h); if (it!=memo.end()) return it->second; int zs=(len-1)&1; Piece R{m,S[!zs]-cnt[!zs],D.G-cnt[D.g]}; bool r=true;
    if (okxGen({n,cnt[zs],c0}) & okyGen(R,D.q-cnt[D.g])) { for (W f:forms[m]) if (!wk.explicitRest(nullptr,cnt,len,tail,f)) { r=false; break; } }
    else for (int l=0;l<2&&r;l++) { if (!l&&tail==0) continue; int d[2]={c0,c1}; d[len&1]++; if (l) d[!(len&1)]++; r=shut(d[0],d[1],len+1,(tail>>1)|l<<1); }
    return memo[h]=r; }
  long go(W w, int c0, int c1) { if (++nodes > cap) return -1; int n=c0+c1, m=D.n-n; int cnt[2]={c0,c1}, len=w.L; int R0=S[0]-c0, R1=S[1]-c1; if (m==0) { if (((len-1)&1)!=D.g||R0||R1) return 0; if (excluded(w,D.p,D.q)||fullcut(w,D.p,D.q)) return 0; out.push_back({(u64)w.L,w.b,(u64)D.p,(u64)D.q}); return 1; }
    if (m<0||R0<0||R1<0||3*min(R0,R1)<m-1) return 0;
    int tail=len>=2?(w.b>>(len-2)&3):(int)(w.b&1)<<1; bool fr=n>T.N&&isFree(w); u64 key=0;
    // a merged state is only sound if all cuts are judged generically, so it is keyed by the exact word unless the subtree is empty for generic reasons
    int zs=(len-1)&1; M a=okxW(w,D.p); Piece R{m,S[!zs]-cnt[!zs],D.G-cnt[D.g]};
    if (m>=18 && (a & okyGen(R,D.q-cnt[D.g]))) { long t=0; for (W r:forms[m]) { W v{w.L+r.L,w.b|r.b<<w.L}; if (!ok000(v)) continue; int A[2]; v.sides(A); if (A[0]!=S[0]||((v.L-1)&1)!=D.g) continue; if (excluded(v,D.p,D.q)||fullcut(v,D.p,D.q)) continue; out.push_back({(u64)v.L,v.b,(u64)D.p,(u64)D.q}); t++; } return t; }
    (void)key; if (fr&&shut(c0,c1,len,tail)) return 0;
    long t=0; for (int l=0;l<2;l++) { if (!l&&len>=2&&!(w.b>>(len-2)&3)) continue; int d[2]={c0,c1}; d[len&1]++; if (l) d[!(len&1)]++; long r=go({len+1,w.b|(u64)l<<len},d[0],d[1]); if (r<0) return -1; t+=r; } return t; } };
int main(int c, char** v) { if (!T.load(v[1])) return 1; int n0=atoi(v[2]), n1=atoi(v[3]); long cap=c>4?atol(v[4]):20000000; forms.resize(400); (void)n1;
  for (int j=0;j<62;j++) for (int a=0;a<3;a++) for (int b=0;b<3;b++) { W w{a+j+b,((1ull<<j)-1)<<a}; if (w.L<1||w.L>62||!ok000(w)||(!j&&b)) continue; if (w.n()<400) forms[w.n()].push_back(w); }
  for (int n=n0;n<=n1;n++) { vector<Dem> ds; for (int g=0;g<2;g++) for (int G=(n+1)/3;3*G<=2*n+1;G++) { if (3*G<n-1||G<1) continue; for (int p=0;p<2;p++) for (int q=mu(n);q<G;q++) ds.push_back({n,g,G,p,q}); }
    long open=0,words=0,capped=0,steps=0; double t0=omp_get_wtime(); set<array<u64,4>> all;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:open,words,capped,steps)
    for (size_t i=0;i<ds.size();i++) { Walk w; if (w.run(ds[i],false)||w.run(ds[i],true)) { if (!w.mine.empty()) {
        #pragma omp critical
        all.insert(w.mine.begin(),w.mine.end()); } continue; }
      open++; Lister L; L.D=ds[i]; L.cap=cap; L.wk.D=ds[i]; L.wk.B=false; L.wk.S[ds[i].g]=ds[i].G; L.wk.S[!ds[i].g]=n-ds[i].G; L.S[ds[i].g]=ds[i].G; L.S[!ds[i].g]=n-ds[i].G; long r=0; for (int l=0;l<2&&r>=0;l++) { int d[2]={1,l}; long q=L.go({1,(u64)l},d[0],d[1]); r=q<0?-1:r+q; } steps+=L.nodes; if (r<0) { capped++;
          #pragma omp critical
          printf("CAPPED n %d side %d G %d p %d q %d\n",n,ds[i].g,ds[i].G,ds[i].p,ds[i].q); }
      #pragma omp critical
      all.insert(L.out.begin(),L.out.end()); }
    for (auto& z:all) printf("LEFT %s %d %d\n",W{(int)z[0],z[1]}.str().c_str(),(int)z[2],(int)z[3]);
    printf("n %d mu %d demands %zu not closed %ld words left %zu capped %ld steps %ld (%.1fs)\n",n,mu(n),ds.size(),open,all.size(),capped,steps,omp_get_wtime()-t0); fflush(stdout); } }
