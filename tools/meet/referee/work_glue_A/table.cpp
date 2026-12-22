// table.cpp M: every graceful tree line on M dots (by placing brackets longest first, no tree given), v = slot 0.
// For each rooted tree (T, v) that occurs: number of lines, number of P lines (every leaf class of (T, v), v not asked, comes off alone or in a true pair).
// Output: canonical bracket string of (T,v), degree of v, largest degree of T, lines (as tree-shaped placements), P lines.
// Referee glue_A, from scratch. Threads split on the brackets of length M-2, M-3, ...
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned long long u;
int M; struct Rec{long long lines=0,p=0;int d=0,D=0;string s;};
static u mix(u x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
struct W{unordered_map<u,Rec> t;int b[32];signed char comp[32];
 int adj[20][20],dg[20],par[20],ord[20];u h[20],nm[20];
 bool off(int x,int y){ // delete slots x<y (y=99: only x), are the lengths left 1..k-1 ?
   unsigned seen=0;int k=M-(y<99?2:1),c=0;for(int d=1;d<M;d++){int a=b[d],e=a+d;if(a==x||a==y||e==x||e==y)continue;int l=d-(a<x&&x<e)-(a<y&&y<e);if(seen>>l&1)return false;seen|=1u<<l;c++;}return c==k-1;}
 string str(int x,int p){vector<string>v;for(int i=0;i<dg[x];i++)if(adj[x][i]!=p)v.push_back(str(adj[x][i],x));sort(v.rbegin(),v.rend());string s="(";for(auto&z:v)s+=z;return s+")";}
 void leaf(){for(int i=0;i<M;i++)dg[i]=0;for(int d=1;d<M;d++){int a=b[d],e=a+d;adj[a][dg[a]++]=e;adj[e][dg[e]++]=a;}
   int n=0;ord[n++]=0;par[0]=-1;for(int i=0;i<n;i++)for(int j=0;j<dg[ord[i]];j++){int y=adj[ord[i]][j];if(y!=par[ord[i]]){par[y]=ord[i];ord[n++]=y;}}
   for(int i=0;i<M;i++)h[i]=1;for(int i=n-1;i>0;i--){int x=ord[i];h[x]=mix(h[x]);h[par[x]]+=mix(h[x]^0x5555);}h[0]=mix(h[0]);
   nm[0]=7;for(int i=1;i<n;i++){int x=ord[i];nm[x]=mix(nm[par[x]]*31+h[x]);}
   Rec&r=t[h[0]];if(!r.lines){r.s=str(0,-1);r.d=dg[0];for(int i=0;i<M;i++)r.D=max(r.D,dg[i]);}r.lines++;
   int lf[20],k=0;bool one[20];bool sv[20];for(int i=1;i<M;i++)if(dg[i]==1)lf[k++]=i;
   for(int i=0;i<k;i++)sv[i]=one[i]=off(lf[i],99);
   auto spread=[&]{for(int i=0;i<k;i++)if(sv[i])for(int j=0;j<k;j++)if(nm[lf[i]]==nm[lf[j]])sv[j]=true;};spread();
   bool all=true;for(int i=0;i<k&&all;i++)if(!sv[i]&&!one[i]){bool f=false;for(int j=0;j<k&&!f;j++)if(j!=i&&!one[j]&&off(min(lf[i],lf[j]),max(lf[i],lf[j]))){f=true;sv[i]=sv[j]=true;}
      if(f)spread();else {bool g=false;for(int q=0;q<k&&!g;q++)if(q!=i&&nm[lf[q]]==nm[lf[i]])for(int j=0;j<k&&!g;j++)if(j!=q&&!one[j]&&off(min(lf[q],lf[j]),max(lf[q],lf[j])))g=true;if(g){sv[i]=true;spread();}else all=false;}}
   if(all)r.p++;}
 void rec(int d,const signed char*c){if(!d){leaf();return;}for(int a=0;a+d<M;a++)if(c[a]!=c[a+d]){signed char q[20];int x=c[a],y=c[a+d];for(int i=0;i<M;i++)q[i]=c[i]==x?y:c[i];b[d]=a;rec(d-1,q);}}
};
int main(int c,char**v){M=atoi(v[1]);int nt=4;vector<array<int,4>>jobs;
 // first three choices as jobs
 for(int i=0;i<2;i++)for(int j=0;j<3;j++)for(int k=0;k<4;k++)jobs.push_back({i,j,k,0});
 atomic<int>nx{0};vector<W>w(nt);vector<thread>th;
 for(int t=0;t<nt;t++)th.emplace_back([&,t]{int J;while((J=nx++)<(int)jobs.size()){signed char q[20];for(int i=0;i<M;i++)q[i]=i;bool ok=true;auto put=[&](int d,int a){if(d<1)return;if(a+d>=M||q[a]==q[a+d]){ok=false;return;}int x=q[a],y=q[a+d];for(int i=0;i<M;i++)if(q[i]==x)q[i]=y;w[t].b[d]=a;};
   put(M-1,0);if(ok)put(M-2,jobs[J][0]);if(ok)put(M-3,jobs[J][1]);if(ok)put(M-4,jobs[J][2]);if(ok)w[t].rec(M-5,q);}});
 for(auto&x:th)x.join();auto&T=w[0].t;for(int t=1;t<nt;t++)for(auto&e:w[t].t){Rec&r=T[e.first];if(!r.lines)r=e.second;else{r.lines+=e.second.lines;r.p+=e.second.p;}}
 for(auto&e:T)printf("%s %d %d %lld %lld\n",e.second.s.c_str(),e.second.d,e.second.D,e.second.lines,e.second.p);}
