// All graceful lines with v on slot 0, deg v >= 3, sorted into rows (rooted tree, p) by readiness at p.
#pragma once
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned char u8;
static inline u64 mix(u64 x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct Line{ u8 a[16]; bool operator<(const Line&o)const{return memcmp(a,o.a,16)<0;} bool operator==(const Line&o)const{return !memcmp(a,o.a,16);} };
// a[l] = left end of the arc of length l (1..N), a[0]=0
struct Tree{ int n; vector<int> adj[17]; };
static void build(const Line&L,int N,Tree&t){t.n=N+1;for(int i=0;i<=N;i++)t.adj[i].clear();for(int l=1;l<=N;l++){int x=L.a[l];t.adj[x].push_back(x+l);t.adj[x+l].push_back(x);}}
static u64 hsh(const Tree&t,int x,int par,int mark,int skip=-1){u64 s=x==mark?0x9e3779b97f4a7c15ULL:0x1234567;for(int c:t.adj[x])if(c!=par&&c!=skip)s+=mix(hsh(t,c,x,mark,skip)*3+0x77);return mix(s);}
static string nm(const Tree&t,int x,int par,int mark,int skip=-1){vector<string>v;for(int c:t.adj[x])if(c!=par&&c!=skip)v.push_back(nm(t,c,x,mark,skip));sort(v.begin(),v.end(),[](const string&a,const string&b){return a.size()!=b.size()?a.size()>b.size():a<b;});string s=x==mark?"[":"(";for(auto&q:v)s+=q;return s+(x==mark?"]":")");}
// slots p at which the line is ready (not v), as a bitmask
static unsigned readyMask(const u8*a,int N){unsigned m=0;int cov[18]={0},mn[18];for(int g=0;g<18;g++)mn[g]=99;
  for(int l=N;l>=1;l--)for(int g=a[l]+1;g<=a[l]+l;g++){cov[g]++;mn[g]=l;}
  for(int g=1;g<=N;g++){int k=cov[g];if(k==0||mn[g]==N-k+1){int p=g-(N+1-k);if(p>0)m|=1u<<p;p=g+N-k;if(p<=N)m|=1u<<p;}}return m;}
struct Row{ string name; vector<Line> L; };
typedef unordered_map<u64,Row> Rows;
struct Enum{ int N;int mindeg; function<void(const Line&)> f; Line L; int uf[17]; int deg0;
  int find(int x){while(uf[x]!=x)x=uf[x];return x;}
  void rec(int l){ if(l==0){if(deg0>=mindeg)f(L);return;}
    if(deg0+l<mindeg)return;
    for(int i=0;i+l<=N;i++){int a=find(i),b=find(i+l);if(a==b)continue;uf[a]=b;L.a[l]=i;deg0+=i==0;rec(l-1);deg0-=i==0;uf[a]=a;}}
  void run(int split,int id,int cnt){memset(&L,0,16);for(int i=0;i<=N;i++)uf[i]=i;deg0=1;uf[0]=N;L.a[N]=0;
    // split on first two free arcs
    int c=0;for(int i=0;i<2&&N>=4;i++)for(int j=0;j<3;j++)for(int k=0;k<4;k++){if(c++%cnt!=id)continue;int s[17];memcpy(s,uf,sizeof s);int d=deg0;bool ok=true;int x[3]={i,j,k};
      for(int q=0;q<3&&ok;q++){int l=N-1-q;int a=find(x[q]),b=find(x[q]+l);if(a==b)ok=false;else{uf[a]=b;L.a[l]=x[q];deg0+=x[q]==0;}}
      if(ok)rec(N-4);memcpy(uf,s,sizeof s);deg0=d;}}
};
static void collect(int n,Rows&R,int mindeg=3,bool leafp=false){int N=n-1;int T=omp_get_max_threads();vector<Rows> part(T);
  #pragma omp parallel for schedule(static,1)
  for(int id=0;id<T;id++){Rows&P=part[id];Tree t;Enum e;e.N=N;e.mindeg=mindeg;e.f=[&](const Line&L){unsigned m=readyMask(L.a,N);if(!m)return;build(L,N,t);
      for(int p=1;p<=N;p++)if(m>>p&1){if(!leafp&&t.adj[p].size()<2)continue;u64 h=hsh(t,0,-1,p);Row&r=P[h];if(r.name.empty())r.name=nm(t,0,-1,p);r.L.push_back(L);}};
    e.run(0,id,T);}
  for(auto&P:part){for(auto&kv:P){Row&r=R[kv.first];if(r.name.empty())r.name=kv.second.name;r.L.insert(r.L.end(),kv.second.L.begin(),kv.second.L.end());}P.clear();}
  for(auto&kv:R){auto&v=kv.second.L;sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}}
// M - z: arcs after lifting the leaf on slot z and closing up; up to two arcs per length
struct Cut{ u8 a[16],b[16]; int slot; };
static Cut lift(const Line&M,int N,int z){Cut c;memset(c.a,255,16);memset(c.b,254,16);c.slot=z;for(int l=1;l<=N;l++){int x=M.a[l],y=x+l;if(x==z||y==z)continue;x-=x>z;y-=y>z;int d=y-x;if(c.a[d]==255)c.a[d]=x;else c.b[d]=x;}return c;}
static inline int same(const Cut&c,const Line&L){__m128i l=_mm_loadu_si128((const __m128i*)L.a);__m128i q=_mm_or_si128(_mm_cmpeq_epi8(l,_mm_loadu_si128((const __m128i*)c.a)),_mm_cmpeq_epi8(l,_mm_loadu_si128((const __m128i*)c.b)));return __builtin_popcount(_mm_movemask_epi8(q)&0xfffe);}
