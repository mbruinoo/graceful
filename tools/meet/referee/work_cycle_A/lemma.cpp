// Break test of the cycle lemma (section 1). Own code, referee cycle_A.  usage: lemma n | lemma rnd n count seed
// n: EVERY graceful tree on slots 0..n-1 (one position per length; (n-1)! choices, pruned by union-find), v on slot 0.
// For each line: pi is a permutation; every single cycle undone; every union of cycles undone; result checked from scratch.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <random>
#include <atomic>
#include <thread>
using namespace std; typedef long long ll;
struct T{ int N; ll lines=0,cyc=0,uni=0,bad=0,maxdeg=0,maxbad=0; };
static bool tree(int N,const int*p){ // every slot reaches 0, lengths 1..N once
  unsigned long long L[8]={0};
  for(int c=1;c<=N;c++){int d=abs(c-p[c]); if(d<1||d>N||(L[d>>6]>>(d&63)&1))return false; L[d>>6]|=1ull<<(d&63);}
  for(int c=1;c<=N;c++){int x=c,s=0; while(x){x=p[x]; if(++s>N)return false;}} return true; }
static ll dsum(int N,const int*p){ll t=0;for(int c=1;c<=N;c++){int x=c;while(x){x=p[x];t++;}}return t;}
static void degs(int N,const int*p,int*g){memset(g,0,sizeof(int)*(N+1));for(int c=1;c<=N;c++){g[c]++;g[p[c]]++;}}
static void check(T&t,const int*p,bool unions){ int N=t.N; t.lines++;
  int pi[512],id[512],inv[512]; memset(id,-1,sizeof id); memset(inv,0,sizeof inv);
  for(int c=1;c<=N;c++){pi[c]=abs(c-p[c]); if(pi[c]<1||pi[c]>N||inv[pi[c]]){t.bad++;return;} inv[pi[c]]=c;}
  int m=0; for(int c=1;c<=N;c++)if(id[c]<0){int x=c;while(id[x]<0){id[x]=m;x=pi[x];}m++;}
  int g[512],h[512],q[512]; degs(N,p,g); int mx=0; for(int c=0;c<=N;c++)mx=max(mx,g[c]); ll S=dsum(N,p); bool big=g[0]==mx; t.maxdeg+=big;
  auto one=[&](auto in){ int off=0; for(int c=1;c<=N;c++){q[c]=in(id[c])?0:p[c]; if(in(id[c])&&p[c])off++;}
     bool ok=tree(N,q); if(ok){ degs(N,q,h); ok=h[0]==g[0]+off; for(int c=1;c<=N;c++)ok&=h[c]<=g[c];
       ll s=dsum(N,q); ok&= off? s<S : s==S; for(int c=1;c<=N;c++)ok&=abs(c-q[c])==(in(id[c])?c:pi[c]); }
     if(!ok)t.bad++; };
  for(int z=0;z<m;z++){one([&](int i){return i==z;});t.cyc++;}
  if(unions&&m<=20)for(int M=1;M<1<<m;M++)if(M&(M-1)){one([&](int i){return M>>i&1;});t.uni++;} }
static void orient(int N,const int*a,const int*b,int*p){ vector<int> ad[512]; for(int i=1;i<=N;i++){ad[a[i]].push_back(b[i]);ad[b[i]].push_back(a[i]);}
  vector<int> st{0}; p[0]=-1; while(st.size()){int x=st.back();st.pop_back();for(int y:ad[x])if(y!=p[x]){p[y]=x;st.push_back(y);}} }
static void rec(T&t,int d,int*uf,int*a,int*b){ int N=t.N; if(!d){int p[512];orient(N,a,b,p);check(t,p,N<=9);return;}
  int sv[40]; memcpy(sv,uf,sizeof(int)*(N+1));
  for(int i=0;i+d<=N;i++){int x=uf[i],y=uf[i+d]; if(x==y)continue; for(int j=0;j<=N;j++)if(uf[j]==y)uf[j]=x; a[d]=i;b[d]=i+d; rec(t,d-1,uf,a,b); memcpy(uf,sv,sizeof(int)*(N+1));}}
int main(int c,char**v){ if(!strcmp(v[1],"rnd")){ int n=atoi(v[2]),cnt=atoi(v[3]); mt19937_64 r(atoi(v[4])); T t; t.N=n-1; int N=n-1; ll mc=0;
    // random large lines: random pi built from short+long cycles is rarely a tree, so: random parents by length, repaired by local moves
    for(int k=0;k<cnt;k++){ vector<int> uf(n),a(n),b(n); int comps;
      auto comp=[&](){for(int i=0;i<n;i++)uf[i]=i; auto f=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;}; int m=n; for(int d=1;d<=N;d++){int x=f(a[d]),y=f(b[d]); if(x!=y){uf[x]=y;m--;}} return m;};
      for(int d=1;d<=N;d++){a[d]=r()%(n-d);b[d]=a[d]+d;} comps=comp();
      while(comps>1){int d=r()%N+1,o=a[d];a[d]=r()%(n-d);b[d]=a[d]+d;int m=comp(); if(m<=comps)comps=m; else{a[d]=o;b[d]=o+d;}}
      int p[512]; orient(N,a.data(),b.data(),p); check(t,p,false); }
    printf("random n=%d lines=%lld single cycles undone=%lld bad=%lld\n",n,t.lines,t.cyc,t.bad); return 0; }
  int n=atoi(v[1]),N=n-1; vector<T> ts; vector<pair<int,int>> job; for(int i=0;i<2;i++)for(int j=0;j<3;j++)job.push_back({i,j});
  ts.resize(6); vector<thread> th; atomic<int> nx{0};
  for(int w=0;w<4;w++)th.emplace_back([&]{int k; while((k=nx++)<6){ T&t=ts[k]; t.N=N; int uf[40],a[40],b[40]; for(int i=0;i<=N;i++)uf[i]=i;
     auto mg=[&](int d,int i){int x=uf[i],y=uf[i+d]; if(x==y)return false; for(int j=0;j<=N;j++)if(uf[j]==y)uf[j]=x; a[d]=i;b[d]=i+d; return true;};
     mg(N,0); if(mg(N-1,job[k].first)&&mg(N-2,job[k].second)) rec(t,N-3,uf,a,b); }});
  for(auto&x:th)x.join(); T s; s.N=N; for(auto&t:ts){s.lines+=t.lines;s.cyc+=t.cyc;s.uni+=t.uni;s.bad+=t.bad;s.maxdeg+=t.maxdeg;}
  printf("all n=%d lines=%lld (v of largest degree in %lld) single cycles undone=%lld unions undone=%lld bad=%lld\n",n,s.lines,s.maxdeg,s.cyc,s.uni,s.bad); }
