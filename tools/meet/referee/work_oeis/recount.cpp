// Independent recount for OEIS A373721, written from the definition.
// stdin: nauty-gentreeg -p output (parent arrays, 1-based, 0 = no parent).
// For every tree and every node up to symmetry: is there a graceful labelling (labels 0..n-1,
// edge differences 1..n-1 all distinct) with that node on 0?
// Every "yes" is a labelling re-checked by verify(). Every "no" is an exhausted search (solve(), budget off).
// usage: recount n [seed]     prints  F <tree> <node> ...  per failing node kind, and a summary line.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;
static int n; static u32 adj[32]; static int par0[32];
static u64 rs=88172645463325252ULL;
static inline u32 rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (u32)(rs>>32);}
static u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static u64 rh(int v,int p){u64 s=7;for(u32 m=adj[v];m;m&=m-1){int w=__builtin_ctz(m);if(w!=p)s+=mix(rh(w,v));}return mix(s);}
static int lab[32],at[32]; // lab[v]=label or -1, at[l]=vertex or -1
static bool verify(int r){
  u32 L=0,D=0; if(lab[r]!=0)return false;
  for(int v=0;v<n;v++){if(lab[v]<0||lab[v]>=n)return false;L|=1u<<lab[v];
    if(par0[v]>=0)D|=1u<<abs(lab[v]-lab[par0[v]]);}
  return L==(u32)((1ull<<n)-1)&&D==(u32)((1ull<<n)-2);
}
// ---------- stage 1: connected growth from the root, random, small budget (only used for "yes") ----------
static u32 un; // unlabelled vertices
static long budget;
static bool grow(int d,u32 H,u32 U){ // H labels with open neighbours, U free labels
  if(d==0)return true;
  if(--budget<0)return false;
  u32 up=H&(U>>d), dn=H&(U<<d);
  int k=__builtin_popcount(up)+__builtin_popcount(dn);
  if(!k)return false;
  int opt[64],c=0;
  for(u32 m=up;m;m&=m-1)opt[c++]=__builtin_ctz(m);
  for(u32 m=dn;m;m&=m-1)opt[c++]=__builtin_ctz(m)|32;
  while(c){
    int i=rnd()%c,o=opt[i];opt[i]=opt[--c];
    int a=o&31,b=(o&32)?a-d:a+d,p=at[a];
    u32 q=adj[p]&un; u32 leafdone=0;
    while(q){
      int t=rnd()%__builtin_popcount(q);u32 m=q;while(t--)m&=m-1;
      int w=__builtin_ctz(m);q&=~(1u<<w);
      bool leaf=!(adj[w]&(adj[w]-1)); if(leaf){if(leafdone)continue;leafdone=1;}
      lab[w]=b;at[b]=w;un&=~(1u<<w);
      u32 H2=H; if(!(adj[p]&un))H2&=~(1u<<a); if(adj[w]&un)H2|=1u<<b;
      if(grow(d-1,H2,U&~(1u<<b)))return true;
      un|=1u<<w;lab[w]=-1;at[b]=-1;
      if(budget<0)return false;
    }
  }
  return false;
}
static bool stage1(int r,int tries,long bud){
  for(int t=0;t<tries;t++){
    for(int v=0;v<n;v++)lab[v]=at[v]=-1;
    lab[r]=0;at[0]=r;un=((1u<<n)-1)&~(1u<<r);budget=bud;
    if(grow(n-1,adj[r]?1u:0u,((1u<<n)-1)&~1u))return true;
  }
  return false;
}
// ---------- stage 2: complete search, longest missing difference first, loose edges allowed ----------
static int par[32],ncls[32],sub[32];static u64 cls[32];static vector<int> ch[32];
static long nodes;static bool shuffle_;
static void rootat(int v,int p){par[v]=p;ch[v].clear();for(u32 m=adj[v];m;m&=m-1){int w=__builtin_ctz(m);if(w!=p){ch[v].push_back(w);rootat(w,v);}}cls[v]=rh(v,p);}
static u32 US,DS; // free labels, missing differences
static void mark(int v,int s){for(int x=v;x>=0;x=par[x])sub[x]+=s;}
static bool put(int v,int l,u32&got){ // label v; differences to labelled neighbours must be missing ones
  got=0;for(u32 m=adj[v];m;m&=m-1){int w=__builtin_ctz(m);if(lab[w]>=0){u32 b=1u<<abs(l-lab[w]);if(!(DS&b)||(got&b))return false;got|=b;}}
  DS&=~got;lab[v]=l;at[l]=v;US&=~(1u<<l);mark(v,1);return true;}
static void off(int v,u32 got){DS|=got;US|=1u<<lab[v];at[lab[v]]=-1;lab[v]=-1;mark(v,-1);}
static bool canon(int v){ // v is the first choice under swaps of equal, wholly unlabelled sibling branches
  for(int x=v;par[x]>=0&&sub[x]==0;x=par[x])
    for(int y:ch[par[x]]){if(y==x)break;if(sub[y]==0&&cls[y]==cls[x])return false;}
  return true;}
static bool feasible(){
  u32 S=US;for(int v=0;v<n;v++)if(lab[v]>=0)for(u32 m=adj[v];m;m&=m-1)if(lab[__builtin_ctz(m)]<0){S|=1u<<lab[v];break;}
  for(u32 m=DS;m;m&=m-1){int d=__builtin_ctz(m);if(!((US&(S>>d))|(S&(US>>d))))return false;}
  return true;}
static bool solve(){
  nodes++; if(budget>=0&&nodes>budget)return false;
  if(!DS)return true;
  if(!feasible())return false;
  int d=31-__builtin_clz(DS);
  struct O{signed char v,l,w,k;};vector<O> o;
  for(int a=0;a+d<n;a++){int b=a+d,p=at[a],q=at[b];
    if(p>=0&&q>=0)continue;
    if(p>=0||q>=0){int t=p>=0?p:q,l=p>=0?b:a;
      for(u32 m=adj[t];m;m&=m-1){int w=__builtin_ctz(m);if(lab[w]<0&&canon(w))o.push_back({(signed char)w,(signed char)l,-1,0});}
    }else for(int v=0;v<n;v++)if(par[v]>=0&&lab[v]<0&&lab[par[v]]<0&&canon(v)){
      o.push_back({(signed char)v,(signed char)a,(signed char)par[v],(signed char)b});
      o.push_back({(signed char)v,(signed char)b,(signed char)par[v],(signed char)a});}
  }
  if(shuffle_)for(size_t i=o.size();i>1;i--)swap(o[i-1],o[rnd()%i]);
  for(auto&x:o){u32 g1,g2;
    if(!put(x.v,x.l,g1))continue;
    if(x.w<0){if(solve())return true;}
    else if(put(x.w,x.k,g2)){if(solve())return true;off(x.w,g2);}
    off(x.v,g1);
    if(budget>=0&&nodes>budget)return false;
  }
  return false;}
static bool stage2(int r,long bud,bool sh){
  rootat(r,-1);for(int v=0;v<n;v++){lab[v]=at[v]=-1;sub[v]=0;}
  US=(1u<<n)-1;DS=US&~1u;nodes=0;budget=bud;shuffle_=sh;u32 g;put(r,0,g);
  return solve();}
int main(int c,char**v){
  n=atoi(v[1]); if(c>2)for(int i=0;i<atoi(v[2]);i++)rs=mix(rs)|1;
  static long T=0,K=0,FT=0,FK=0,s2=0,ex=0,maxn=0,totn=0;vector<char> buf(4096);
  bool force=getenv("FULL")!=0; // FULL=1: skip stage 1 and all covering, complete search for every node kind
  while(fgets(buf.data(),4096,stdin)){
    char*s=buf.data();memset(adj,0,sizeof adj);int k=0;
    for(char*t=strtok(s," \n");t;t=strtok(0," \n")){int p=atoi(t);par0[k]=p-1;if(p){adj[k]|=1u<<(p-1);adj[p-1]|=1u<<k;}k++;}
    if(k!=n){fprintf(stderr,"bad line\n");return 1;}
    T++;u64 h[32];for(int i=0;i<n;i++)h[i]=rh(i,-1);
    u32 done=0;int nf=0;string out;
    for(int r=0;r<n;r++){
      bool first=true;for(int j=0;j<r;j++)if(h[j]==h[r]){first=false;break;}
      if(first)K++;
      if(done>>r&1)continue;
      bool ok=false;
      if(!force)ok=stage1(r,60,300);
      if(!ok&&!force){s2++;for(int t=0;t<6&&!ok;t++)ok=stage2(r,1000<<t,true);}
      if(!ok){ex++;ok=stage2(r,-1,false);maxn=max(maxn,nodes);totn+=nodes;}
      if(ok){
        if(!verify(r)){fprintf(stderr,"VERIFY FAILED\n");return 2;}
        if(force){for(int j=0;j<n;j++)if(h[j]==h[r])done|=1u<<j;continue;}
        int z=at[n-1]; // complement labelling puts z on 0
        for(int j=0;j<n;j++)if(h[j]==h[r]||h[j]==h[z])done|=1u<<j;
      }else{
        nf++;FK++;for(int j=0;j<n;j++)if(h[j]==h[r])done|=1u<<j;
        printf("F %d",r+1);for(int j=0;j<n;j++)printf(" %d",par0[j]+1);printf("\n");
      }
    }
    if(nf)FT++;
  }
  printf("S n=%d trees=%ld kinds=%ld failtrees=%ld failkinds=%ld stage2=%ld exhausted=%ld maxnodes=%ld totnodes=%ld\n",n,T,K,FT,FK,s2,ex,maxn,totn);
}
