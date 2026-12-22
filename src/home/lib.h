// lines as 4-bit words: left end of the bracket of length l in nibble l-1. All lines with v on slot 0, v of largest degree (or every v, ALLV=1), grouped by rooted tree.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<vector<int>> Adj;
struct Fam{int n;unordered_map<string,int>id;vector<vector<U>>G;vector<string>nm;};
inline int at(U k,int l){return (k>>(4*(l-1)))&15;}
string code(const Adj&a,int u,int par,int mark=-1){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
void adj(U k,int N,Adj&a){a.assign(N+1,{});for(int l=1;l<=N;l++){int i=at(k,l);a[i].push_back(i+l);a[i+l].push_back(i);}}
bool ALLV=getenv("ALLV")&&*getenv("ALLV")=='1';
Fam fam(int n){Fam F;F.n=n;int N=n-1;vector<int>p(n);iota(p.begin(),p.end(),0);auto fnd=[&](int x){while(p[x]!=x)x=p[x];return x;};Adj a;
 function<void(int,U)>rec=[&](int l,U k){if(!l){int dg[16]={0};for(int t=1;t<=N;t++)dg[at(k,t)]++,dg[at(k,t)+t]++;if(!ALLV)for(int i=1;i<n;i++)if(dg[i]>dg[0])return;adj(k,N,a);string s=code(a,0,-1);auto it=F.id.find(s);if(it==F.id.end()){it=F.id.emplace(s,F.G.size()).first;F.G.push_back({});F.nm.push_back(s);}F.G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;p[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));p[x]=x;}};
 rec(N,0);return F;}
// distance between two lines: number of brackets that change place. VAR 0 plain; 1 the leaves of one node and of v are free; 2 all leaves are free.
struct Dist{int N,var;vector<int>ms(U k)const{vector<int>M;if(!var){M={0};return M;}Adj a;adj(k,N,a);int v0=0,all=0;for(int q=0;q<=N;q++)for(int w:a[q])if(a[w].size()==1&&w){int b=1<<abs(w-q);all|=b;if(!q)v0|=b;}if(var==2){M={all};return M;}M={v0};for(int q=1;q<=N;q++){int z=0;for(int w:a[q])if(w&&a[w].size()==1)z|=1<<abs(w-q);if(z)M.push_back(z|v0);}return M;}
 inline int eq(U a,U b)const{U x=a^b;x|=x>>1;x|=x>>2;x=~x&0x1111111111111111ULL;x&=(N>=16?~0ULL:((1ULL<<(4*N))-1));int r=0;/* compress */x=(x|x>>3)&0x0303030303030303ULL;x=(x|x>>6)&0x000F000F000F000FULL;x=(x|x>>12)&0x000000FF000000FFULL;x=(x|x>>24)&0xFFFF;r=(int)x;return r<<1;}
 inline int d(U a,const vector<int>&A,U b,const vector<int>&B)const{int e=eq(a,b),m=99;for(int p:A)for(int r:B)m=min(m,N-__builtin_popcount(e|(p&r)));return m;}};
