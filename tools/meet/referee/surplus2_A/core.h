// Referee A, surplus 2. Own core: words, sides, demands ("allowed"), joins of tables, search. Written from the text of
// SURPLUS2.md and wide_24dec.md §§1-3 only. No code from the writer, reader B or the earlier referee A.
// Hygiene: a word is a vector of letters (never packed for arithmetic; the table key is used for words of at most 30 nodes);
// sums are kept in byte arrays, never in a mask; masks are used for PLACES of one side only and every entry point asserts side <= 62.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <random>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32; typedef std::vector<char> Vec;
#define REQ(c) do{ if(!(c)){ fprintf(stderr,"REQ failed %s:%d %s\n",__FILE__,__LINE__,#c); abort(); } }while(0)

struct Word{ int L=0,n=0,m[2]={0,0}; Vec a;      // a[i]=1 leafed, 0 bare; side of spine i is i&1
  Word(){} explicit Word(const std::string&s){ for(char c:s) a.push_back(c-'0'); fin(); }
  explicit Word(const Vec&v):a(v){ fin(); }
  void fin(){ L=a.size(); m[0]=m[1]=0; for(int i=0;i<L;i++){ m[i&1]++; if(a[i]) m[!(i&1)]++; } n=m[0]+m[1]; }
  std::string str()const{ std::string s; for(char c:a) s+=char('0'+c); return s; }
  Word rev()const{ return Word(Vec(a.rbegin(),a.rend())); }
  Word sub(int i,int j)const{ return Word(Vec(a.begin()+i,a.begin()+j)); }
};
// node = 2*step (spine) or 2*step+1 (leaf)
static inline int sideOf(int v){ return ((v>>1)&1)^(v&1); }
static inline bool isNode(const Word&w,int v){ return !(v&1)||w.a[v>>1]; }

// class U2: no 000; one naming of the sides with every interior stretch (0s on O)-(0s on E) <= B
static inline bool inClass(const Vec&a,int B=2){ int L=a.size();
  for(int i=0;i+2<L;i++) if(!a[i]&&!a[i+1]&&!a[i+2]) return false;
  for(int o=0;o<2;o++){ int cur=0,mx=0; for(int i=1;i<L-1;i++){ if(!a[i]) cur+=((i&1)==o)?1:-1; if(cur<0)cur=0; mx=std::max(mx,cur);} if(mx<=B) return true; }
  return false; }

// ---- wishes: k = 2*half+parity; half 0: "not on the first 5", half 1: "not on the last 5"; k=4: no wish
static inline bool wishOK(int k,int pl,int size){ if(k==4) return true; if((pl&1)!=(k&1)) return false; return (k>>1)?(pl<=size-6):(pl>=5); }
static inline u64 wishMask(int k,int size){ REQ(size<=62); u64 r=0; for(int j=0;j<size;j++) if(wishOK(k,j,size)) r|=1ull<<j; return r; }
static inline int flipWish(int k,int size){ if(k==4) return 4; int par=(size-1-(k&1))&1; return 2*(1-(k>>1))+par; }

// ---- tight shapes at the left end, v on place 0. Returns forced (step,parity) pairs
struct Forced{ int c=0; int st[3],par[3]; };
static inline Forced forcedLeft(const Vec&a,int v,int w1){ Forced F; int L=a.size(),s=v>>1; bool leaf=v&1;
  auto rest=[&](int i){ for(;i<L-1;i++) if(!a[i]) return false; return true; };
  auto run=[&](int i){ int r=0; while(i+r<L-1&&!a[i+r]) r++; return r; };
  if(s==0&&leaf){ int r=run(1); if(r<=2&&rest(1+r)){ F.st[F.c]=0;F.par[F.c++]=0; for(int j=0;j<r;j++){F.st[F.c]=1+j;F.par[F.c++]=1;} } }      // I
  else if(s==0&&!leaf&&!a[0]){ int r=run(1); if(r>=1&&r<=2&&rest(1+r)){ for(int j=0;j<r;j++){F.st[F.c]=1+j;F.par[F.c++]=j&1;} } }             // II
  else if(s==1&&leaf){ int r=run(2); if(r>=1&&r<=2&&rest(2+r)){ bool ex=(r==1)?(w1==3):(w1==2||w1==3);                                      // III
      if(!ex) for(int j=0;j<r;j++){F.st[F.c]=2+j;F.par[F.c++]=1;} } }
  else if(s==1&&!leaf&&L>4&&!a[1]&&!a[2]&&rest(3)){ if(w1!=2){ F.st[F.c]=2;F.par[F.c++]=0; } }                                              // IV
  return F; }
// demand (w; v on t; first spine wish w1; last spine wish w2). A wish at v's own step is ignored.
static bool allowedD(const Word&w,int v,int t,int w1,int w2){ int L=w.L,s=v>>1; if(s==0) w1=4; if(s==L-1) w2=4;
  std::vector<signed char> k(L,-1); int mv=w.m[sideOf(v)]; int mf=w.m[0],ml=w.m[(L-1)&1];
  if(!(v&1)) k[s]=t&1; if(w1!=4) k[0]=w1&1; if(w2!=4) k[L-1]=w2&1;
  for(int far=0;far<2;far++) if(t==(far?mv-1:0)) for(int right=0;right<2;right++){
    int a1=far?flipWish(w1,mf):w1, a2=far?flipWish(w2,ml):w2; Forced F;
    if(!right) F=forcedLeft(w.a,v,a1); else { Vec r(w.a.rbegin(),w.a.rend()); F=forcedLeft(r,2*(L-1-s)+(v&1),a2); }
    for(int j=0;j<F.c;j++){ int st=right?L-1-F.st[j]:F.st[j]; int sz=w.m[st&1]; int p=far?((sz-1-F.par[j])&1):F.par[j]; if(k[st]<0) k[st]=p; } }
  int D=((w.m[0]-1)*(w.m[1]-1))&1;
  for(int i=0;i<L;i++){ bool two=(i==0||i==L-1)?(L>1&&w.a[i]):!w.a[i]; if(!two) continue; if(k[i]<0) return true; D^=k[i]; }
  return D==0; }

// ---- a labelling: place of every node, tested from the definition
typedef std::vector<int> Lab;  // indexed by node, -1 if no such node
static bool checkLab(const Word&w,const Lab&p){ std::vector<int> cnt[2]; cnt[0].assign(w.m[0],0); cnt[1].assign(w.m[1],0); std::vector<int> sum(w.n,0);
  for(int v=0;v<2*w.L;v++) if(isNode(w,v)){ int s=sideOf(v); if(p[v]<0||p[v]>=w.m[s]) return false; if(cnt[s][p[v]]++) return false; }
  auto edge=[&](int x,int y){ int q=p[x]+p[y]; if(q<0||q>w.n-2) return false; return sum[q]++==0; };
  for(int i=0;i<w.L;i++){ if(w.a[i]&&!edge(2*i,2*i+1)) return false; if(i+1<w.L&&!edge(2*i,2*i+2)) return false; }
  return true; }

// ---- search: lowest or highest unused sum, whichever has fewer options
struct Search{ const Word*w; int N; std::vector<std::vector<int>> nb; std::vector<int> occ[2]; Lab p; std::vector<char> used; std::vector<u64> can; std::vector<int> sd;
  std::mt19937_64 rng; long budget; int left;
  Search(u64 seed=1):rng(seed){}
  void init(const Word&W){ w=&W; N=2*W.L; REQ(W.m[0]<=62&&W.m[1]<=62); nb.assign(N,{}); sd.assign(N,0); for(int v=0;v<N;v++) sd[v]=sideOf(v);
    for(int i=0;i<W.L;i++){ if(W.a[i]){nb[2*i].push_back(2*i+1);nb[2*i+1].push_back(2*i);} if(i+1<W.L){nb[2*i].push_back(2*i+2);nb[2*i+2].push_back(2*i);} }
    can.assign(N,~0ull); }
  void clear(){ occ[0].assign(w->m[0],-1); occ[1].assign(w->m[1],-1); p.assign(N,-1); used.assign(w->n,0); left=w->n-1; }
  bool put(int v,int pl){ int s=sd[v]; if(pl<0||pl>=w->m[s]||occ[s][pl]>=0||!(can[v]>>pl&1)) return false; int d=0; bool ok=true;
    for(int x:nb[v]) if(p[x]>=0){ int q=p[x]+pl; if(used[q]){ok=false;break;} used[q]=1; d++; }
    if(!ok){ for(int x:nb[v]) if(p[x]>=0&&d>0){ used[p[x]+pl]=0; d--; } return false; }
    left-=d; p[v]=pl; occ[s][pl]=v; return true; }
  void take(int v){ int pl=p[v]; p[v]=-1; occ[sd[v]][pl]=-1; for(int x:nb[v]) if(p[x]>=0){ used[p[x]+pl]=0; left++; } }
  struct Op{ int v,a,x,b; };
  void options(int s,std::vector<Op>&o,int cap){ o.clear(); int A=w->m[0],B=w->m[1];
    for(int i=std::max(0,s-B+1);i<=std::min(A-1,s);i++){ int j=s-i,x=occ[0][i],y=occ[1][j];
      if(x>=0&&y>=0) continue;
      if(x>=0){ for(int z:nb[x]) if(p[z]<0&&(can[z]>>j&1)) o.push_back({z,j,-1,0}); }
      else if(y>=0){ for(int z:nb[y]) if(p[z]<0&&(can[z]>>i&1)) o.push_back({z,i,-1,0}); }
      else for(int v=0;v<N;v++) if(p[v]<0&&sd[v]==0&&isNode(*w,v)&&(can[v]>>i&1)) for(int z:nb[v]) if(p[z]<0&&(can[z]>>j&1)) o.push_back({v,i,z,j});
      if((int)o.size()>cap) return; } }
  template<class F> bool rec(F&&f){ if(left==0) return f(); if(budget--<=0) return false; int lo=0,hi=w->n-2; while(used[lo]) lo++; while(used[hi]) hi--;
    std::vector<Op> a,b; options(lo,a,1<<30); if(a.empty()) return false; if(hi!=lo){ options(hi,b,(int)a.size()); if(b.empty()) return false; if(b.size()<a.size()) a.swap(b); }
    std::shuffle(a.begin(),a.end(),rng);
    for(auto&q:a){ if(!put(q.v,q.a)) continue; if(q.x<0||put(q.x,q.b)){ if(rec(f)) return true; if(q.x>=0) take(q.x); } take(q.v); if(budget<=0) return false; }
    return false; }
  // one labelling with v on t and the wishes
  bool find(int v,int t,u64 m1,u64 m2,int tries,long bud){ int F=0,E=2*(w->L-1); can.assign(N,~0ull); if((v>>1)!=0) can[F]&=m1; if((v>>1)!=w->L-1) can[E]&=m2; can[v]&=1ull<<t;
    for(int r=0;r<tries;r++){ clear(); budget=bud; if(!put(v,t)) return false; if(rec([]{return true;})){ REQ(checkLab(*w,p)); return true; } } return false; }
};

// ---- tables for words with at most TMAX nodes: T[v][t][k] = places of the first spine node met together with v on t and the far wish k
const int TMAX=30;
struct Table{ Word w; std::vector<int> off; std::vector<u32> d; 
  void init(const Word&W){ w=W; off.assign(2*W.L,-1); int o=0; for(int v=0;v<2*W.L;v++) if(isNode(W,v)){ off[v]=o; o+=4*W.m[sideOf(v)]; } d.assign(o,0); REQ(W.m[0]<=31); }
  u32&at(int v,int t,int k){ return d[off[v]+4*t+k]; } u32 at(int v,int t,int k)const{ return d[off[v]+4*t+k]; }
  void addLab(const Lab&p){ int E=2*(w.L-1),me=w.m[(w.L-1)&1]; for(int in=0;in<2;in++){ int f=in?w.m[0]-1-p[0]:p[0], e=in?me-1-p[E]:p[E];
      for(int v=0;v<2*w.L;v++) if(p[v]>=0){ int t=in?w.m[sideOf(v)]-1-p[v]:p[v]; for(int k=0;k<4;k++) if((v>>1)==w.L-1||wishOK(k,e,me)) at(v,t,k)|=1u<<f; } } }
};
static std::vector<int> tabIdx; static std::vector<Table> tabs;
static inline u32 keyOf(const Vec&a){ u32 k=1; for(char c:a) k=k*2+c; return k; }
static const int KMAX=1<<25;
static inline Table* getTab(const Vec&a){ if((int)a.size()>=25) return 0; int i=tabIdx[keyOf(a)]; return i<0?0:&tabs[i]; }
static void allWords(int n,std::vector<Vec>&out,int B=2){ Vec c; auto rec=[&](auto&&self,int left)->void{ if(left==0){ if(inClass(c,B)) out.push_back(c); return; }
    int L=c.size(); for(int b=0;b<2;b++){ if(1+b>left) continue; if(!b&&L>=2&&!c[L-1]&&!c[L-2]) continue; c.push_back(b);
      // prune: a prefix must be in the class
      if(L%4!=3||inClass(c,B)) self(self,left-1-b); c.pop_back(); } }; rec(rec,n); }
static bool saveTabs(const char*f){ FILE*o=fopen(f,"wb"); if(!o) return false; int N=tabs.size(); fwrite(&N,4,1,o); for(auto&t:tabs){ fwrite(&t.w.L,4,1,o); fwrite(t.w.a.data(),1,t.w.L,o); fwrite(t.d.data(),4,t.d.size(),o); } fclose(o); return true; }
static void loadTabs(const char*f){ FILE*o=fopen(f,"rb"); REQ(o); int N; REQ(fread(&N,4,1,o)==1); tabIdx.assign(KMAX,-1); tabs.resize(N); for(int i=0;i<N;i++){ int L; REQ(fread(&L,4,1,o)==1); Vec a(L); REQ((int)fread(a.data(),1,L,o)==L); tabs[i].init(Word(a)); REQ(fread(tabs[i].d.data(),4,tabs[i].d.size(),o)==tabs[i].d.size()); tabIdx[keyOf(a)]=i; } fclose(o); }
