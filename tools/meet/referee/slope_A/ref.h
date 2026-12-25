// Referee A on A'-26: common part, written from the definitions only (nothing taken from src/catpos/slope).
// A word is a vector of letters. Labellings are tested by verify() with plain vectors. Row masks hold PLACES of one
// side (at most 28 in a table, 57 above), never sums; widths are asserted.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef vector<unsigned char> W;
#define CHECK(c) do{ if(!(c)){ fprintf(stderr,"CHECK failed %s:%d %s\n",__FILE__,__LINE__,#c); abort(); } }while(0)

static int CA=26, CB=100, M0=27, FLAT=38;             // slope, shortest piece, q>=4 up to FLAT
inline int mu(int m){ return CA*m/CB-3; }
inline int thr(int m){ return m<=FLAT? 4 : mu(m); }   // what is known (for smaller sizes) or claimed

struct Sz{ int L,n,A,B; };                            // A = side of step 0
inline Sz sizes(const W&w){ Sz s{(int)w.size(),0,0,0}; for(int i=0;i<s.L;i++){ int a=1,b=w[i]; if(i&1) swap(a,b); s.A+=a; s.B+=b; } s.n=s.A+s.B; return s; }
inline string str(const W&w){ string s; for(auto c:w) s+=char('0'+c); return s; }
inline W word(const string&s){ W w; for(char c:s) w.push_back(c-'0'); return w; }

// The parity rule, section 2 of aprime. returns true if the demand is allowed.
inline bool allowed(const W&w,int p,int q){
  int L=w.size(); Sz s=sizes(w); vector<int> place(L,-1);
  int side[2]={s.A,s.B};
  place[0]=p; place[L-1]=q;
  auto force=[&](int e,int nb,int pl){ if(w[e]) return; if(nb==0||nb==L-1) return; int se=side[e&1], sn=side[nb&1];
    if(pl==0) place[nb]=0; else if(pl==se-1) place[nb]=sn-1; };
  if(L>=3){ force(0,1,p); force(L-1,L-2,q); }
  int D=((s.A-1)*(s.B-1))&1;
  for(int i=0;i<L;i++){ int deg=(i>0)+(i<L-1)+w[i]; if(deg!=2) continue; if(place[i]<0) return true; D^=place[i]&1; }
  return D==0;
}

// labelling: pl[i] place of step i, lf[i] place of its leaf (-1 if bare). Tested from the definition.
struct Lab{ vector<int> pl,lf; };
inline bool verify(const W&w,const Lab&l,int p,int q){
  Sz s=sizes(w); if((int)l.pl.size()!=s.L||(int)l.lf.size()!=s.L) return false;
  vector<vector<int>> seen(2); seen[0].assign(s.A,0); seen[1].assign(s.B,0); vector<int> sum(s.n-1,0);
  auto put=[&](int side,int x){ if(x<0||x>=(int)seen[side].size()||seen[side][x]) return false; seen[side][x]=1; return true; };
  auto add=[&](int x){ if(x<0||x>=s.n-1||sum[x]) return false; sum[x]=1; return true; };
  for(int i=0;i<s.L;i++){ if(!put(i&1,l.pl[i])) return false; if(w[i]){ if(!put(!(i&1),l.lf[i])) return false; if(!add(l.pl[i]+l.lf[i])) return false; } else if(l.lf[i]!=-1) return false;
    if(i&&!add(l.pl[i]+l.pl[i-1])) return false; }
  for(int k=0;k<2;k++) for(int v:seen[k]) if(!v) return false;
  for(int v:sum) if(!v) return false;
  return l.pl[0]==p&&l.pl[s.L-1]==q;
}

// Search for one demand. Nodes: step i = i, leaf of i = L+i. Always make the smallest or the largest missing sum.
// Plain byte arrays; sizes asserted. A result is accepted only after verify().
struct Search{
  static const int MX=400; int L,N,A,B,n,ne; int size[2]; short nb[MX][3]; int dg[MX]; short side[MX],place[MX],at[2][MX]; unsigned char used[MX]; short E[MX][2]; short tr[MX],ts[MX]; int nt,ns; long budget; u64 z;
  Search(unsigned seed=1){ z=seed*0x9E3779B97F4A7C15ull+77; }
  u32 rnd(){ z^=z<<13; z^=z>>7; z^=z<<17; return z>>20; }
  bool lab(int v,int x){ int k=side[v]; if(x<0||x>=size[k]||at[k][x]>=0) return false; place[v]=x; at[k][x]=v; tr[nt++]=v;
    for(int j=0;j<dg[v];j++){ int u=nb[v][j]; if(place[u]>=0){ int s=x+place[u]; if(used[s]) return false; used[s]=1; ts[ns++]=s; } } return true; }
  void undo(int t0,int s0){ while(ns>s0) used[ts[--ns]]=0; while(nt>t0){ int v=tr[--nt]; at[side[v]][place[v]]=-1; place[v]=-1; } }
  struct Mv{short v,x,u,y;};
  int moves(int s,Mv*m,int cap){ int c=0;
    for(int e=0;e<ne&&c<cap;e++){ int a=E[e][0],b=E[e][1],pa=place[a],pb=place[b],Sa=side[a],Sb=side[b];
      if(pa>=0){ if(pb>=0) continue; int y=s-pa; if(y>=0&&y<size[Sb]&&at[Sb][y]<0) m[c++]={(short)b,(short)y,-1,0}; }
      else if(pb>=0){ int x=s-pb; if(x>=0&&x<size[Sa]&&at[Sa][x]<0) m[c++]={(short)a,(short)x,-1,0}; }
      else for(int x=max(0,s-size[Sb]+1);x<size[Sa]&&x<=s&&c<cap;x++) if(at[Sa][x]<0&&at[Sb][s-x]<0) m[c++]={(short)a,(short)x,(short)b,(short)(s-x)}; }
    return c; }
  bool go(int lo,int hi){
    if(--budget<0) return false;
    while(lo<=hi&&used[lo]) lo++; while(hi>=lo&&used[hi]) hi--;
    if(lo>hi) return true;
    static const int C=1200; Mv m1[C],m2[C],*m=m1; int c=moves(lo,m1,C); CHECK(c<C); if(!c) return false;
    if(hi!=lo){ int c2=moves(hi,m2,c+1); if(!c2) return false; if(c2<c){ m=m2; c=c2; } }
    for(int i=c-1;i>0;i--) swap(m[i],m[rnd()%(i+1)]);
    for(int i=0;i<c;i++){ int t0=nt,s0=ns; if(lab(m[i].v,m[i].x)&&(m[i].u<0||lab(m[i].u,m[i].y))&&go(lo,hi)) return true; undo(t0,s0); if(budget<0) return false; }
    return false; }
  // 1 found (tested), 0 complete search without result, -1 budget spent
  int run(const W&w,int p,int q,Lab&out,long bud,int restarts){
    Sz s=sizes(w); L=s.L; A=s.A; B=s.B; n=s.n; N=2*L; CHECK(N<=MX); size[0]=A; size[1]=B; ne=0; for(int i=0;i<N;i++) dg[i]=0;
    auto edge=[&](int a,int b){ nb[a][dg[a]++]=b; nb[b][dg[b]++]=a; E[ne][0]=a; E[ne++][1]=b; };
    for(int i=0;i<L;i++){ side[i]=i&1; side[L+i]=!(i&1); if(i) edge(i-1,i); if(w[i]) edge(i,L+i); }
    for(int r=0;r<restarts;r++){
      for(int i=0;i<N;i++) place[i]=-1; for(int k=0;k<2;k++) for(int x=0;x<size[k];x++) at[k][x]=-1; for(int i=0;i<n;i++) used[i]=0; nt=ns=0; budget=bud<<min(r/4,12);
      if(L==1&&p!=q) return 0; if(!lab(0,p)) return 0; if(L>1&&!lab(L-1,q)) return 0;
      if(go(0,n-2)){ out.pl.assign(L,-1); out.lf.assign(L,-1); for(int i=0;i<L;i++){ out.pl[i]=place[i]; if(w[i]) out.lf[i]=place[L+i]; }
        CHECK(verify(w,out,p,q)); return 1; }
      if(budget>=0) return 0; }
    return -1; }
};

// Words without 000 with n nodes, in order (letter 0 before letter 1); cnt[r][s]: ways to add r nodes after s bare steps
#ifndef NTV
#define NTV 42
#endif
static const int NT=NTV;
struct Tab{
  u64 cnt[NT+1][3]; vector<u64> off[NT+1]; vector<u32> rows[NT+1];
  Tab(){ for(int r=0;r<=NT;r++) for(int s=0;s<3;s++) cnt[r][s]= r==0?1:(s<2?cnt[r-1][s+1]:0)+(r>=2?cnt[r-2][0]:0); }
  u64 rank(const unsigned char*w,int L,int n) const { u64 k=0; int s=0,r=n; for(int i=0;i<L;i++){ if(w[i]){ if(s<2) k+=cnt[r-1][s+1]; r-=2; s=0; } else { r--; s++; } } return k; }
  W unrank(int n,u64 k) const { W w; int s=0,r=n; while(r){ u64 z=s<2?cnt[r-1][s+1]:0; if(k<z){ w.push_back(0); r--; s++; } else { k-=z; w.push_back(1); r-=2; s=0; } } return w; }
  u32* row(int n,u64 k){ return &rows[n][off[n][k]]; }
  const u32* get(const unsigned char*w,int L,int n) const { return &rows[n][off[n][rank(w,L,n)]]; }
  void alloc(int n){ u64 c=cnt[n][0]; off[n].resize(c+1); u64 o=0; for(u64 k=0;k<c;k++){ off[n][k]=o; o+=sizes(unrank(n,k)).A; } off[n][c]=o; rows[n].assign(o,0); }
  void save(const char*f,int upto){ FILE*h=fopen(f,"wb"); CHECK(h); for(int n=1;n<=upto;n++) CHECK(fwrite(rows[n].data(),4,rows[n].size(),h)==rows[n].size()); fclose(h); }
  void load(const char*f,int upto){ FILE*h=fopen(f,"rb"); CHECK(h); 
    #pragma omp parallel for schedule(dynamic,1)
    for(int n=upto;n>=1;n--) alloc(n);
    for(int n=1;n<=upto;n++) CHECK(fread(rows[n].data(),4,rows[n].size(),h)==rows[n].size()); fclose(h); }
  // joining rule (J) over every cut; then inside out. w has n nodes, all smaller tables are ready.
  void join(const W&w,const Sz&s,u32*M) const {
    int gs=(s.L-1)&1, G=gs?s.B:s.A; int a[2]={0,0}; CHECK(G<=31&&s.A<=31&&s.B<=31);
    for(int i=1;i<s.L;i++){ a[(i-1)&1]++; a[!((i-1)&1)]+=w[i-1]; int nx=a[0]+a[1]; int P=a[(i-1)&1], Q=(i&1?s.B:s.A)-a[i&1], Gx=a[gs];
      const u32*X=get(w.data(),i,nx),*Y=get(w.data()+i,s.L-i,s.n-nx);
      for(int p=0;p<a[0];p++){ u32 r=X[p],o=0; while(r){ int b=__builtin_ctz(r); r&=r-1; int d=P-1-b; if(d<Q) o|=Y[d]; } M[p]|=o<<Gx; } }
    flip(s,G,M); }
  static void flip(const Sz&s,int G,u32*M){ for(int p=0;p<s.A-1-p;p++){ u32 r=M[p]|rev(M[s.A-1-p],G); M[p]=r; M[s.A-1-p]=rev(r,G);} if(s.A&1){ int p=s.A/2; M[p]|=rev(M[p],G);} }
  static u32 rev(u32 x,int G){ u32 r=0; while(x){ int b=__builtin_ctz(x); x&=x-1; r|=1u<<(G-1-b);} return r; }
  void set(const W&w,int p,int q){ Sz s=sizes(w); int gs=(s.L-1)&1,G=gs?s.B:s.A; W r(w.rbegin(),w.rend()); u32*M=row(s.n,rank(w.data(),s.L,s.n)); M[p]|=1u<<q; M[s.A-1-p]|=1u<<(G-1-q);
    u32*R=row(s.n,rank(r.data(),s.L,s.n)); R[q]|=1u<<p; R[G-1-q]|=1u<<(s.A-1-p); }
};
