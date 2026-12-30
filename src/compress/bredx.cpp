// bredx.cpp: the bred rule with ties free, searched exhaustively over start nodes and ties (30 Dec 2026).
//   g++ -O3 -march=native -fopenmp -o bredx bredx.cpp
//   python3 ../gentrees.py N | ./bredx miss RULE         trees with no success under any start and any ties
//   ./bredx file RULE [TRIES] < trees                     chance of one random try; trees never labelled by TRIES
//   ./bredx settle < trees                                fixed settlings (start + tie order), one deterministic play per tree
//   ./bredx state RULE TRIES < trees                      board blocks along successful plays
// RULES: bred  = longest unused length that fits; score of ties.cpp rule 2
//        words = as worded: going up any branch, going down only the smallest branch (no preference for an upward leaf)
//        grow  = bred but never a shorter length than the longest unused (a growth placement)
//        any   = longest length that fits, any move;  anygrow = longest unused only, any move (Horton / Conjecture B)
//        bundle = bred, and a downward move into a branch that has an equal free sister also ties with the upward moves
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef mt19937_64 R;
typedef __uint128_t B;
static u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
struct Tree{int n;vector<vector<int>>g;};
struct Root{int s;vector<int>par,ord,bl;vector<u64>shape;vector<vector<int>>kids;u64 code;};
static Root root(const Tree&t,int s){Root r;int n=t.n;r.s=s;r.par.assign(n,-1);r.ord={s};r.bl.assign(n,1);r.kids.assign(n,{});r.shape.assign(n,0);
  for(size_t j=0;j<r.ord.size();j++){int v=r.ord[j];for(int u:t.g[v])if(u!=r.par[v]){r.par[u]=v;r.ord.push_back(u);r.kids[v].push_back(u);}}
  for(int j=n-1;j>=0;j--){int v=r.ord[j];u64 h=1;for(int u:r.kids[v]){h+=mix(r.shape[u]);r.bl[v]+=r.bl[u];}r.shape[v]=mix(h);}
  r.code=r.shape[s];return r;}
struct St{vector<int>x;B usedN=0,usedL=0;vector<int>F;int k=1;};
enum{BRED,WORDS,GROW,ANY,ANYGROW,BUNDLE};
struct Mv{int v,y,l;long q;};
static inline bool bit(B m,int i){return (m>>i)&1;}
static int moves(const Tree&t,const Root&r,const St&s,int rule,vector<Mv>&out){
  int n=t.n,N=n-1,top=N;while(bit(s.usedL,top))top--;
  out.clear();long best=LONG_MIN;
  for(int L=top;L>0;L--){ if(bit(s.usedL,L))continue;
    for(int u:s.F){int p=s.x[r.par[u]];for(int up=0;up<2;up++){int y=up?p+L:p-L;if(y<0||y>N||bit(s.usedN,y))continue;
      long q=(long)L*n+(L==top?(long)N*n:0);
      if(rule==BRED||rule==GROW||rule==WORDS||rule==BUNDLE){
        long pen=(long)r.bl[u]*N;
        int leaf=(r.bl[u]==1&&L==top&&rule!=WORDS);
        q+=-pen+pen*(up+leaf);
        if(rule==BUNDLE&&!up&&L==top&&r.bl[u]>1){int par=r.par[u];for(int w:r.kids[par])if(w!=u&&s.x[w]<0&&r.shape[w]==r.shape[u]){q=(long)L*n+(long)N*n;break;}}
      }
      if(q>best){best=q;out.clear();}
      if(q==best)out.push_back({u,y,L,q});}}
    if(rule==GROW||rule==ANYGROW)break;
    if(best>LONG_MIN&&(L==top||rule==ANY))break;}
  return top;}
static void apply(const Tree&t,const Root&r,St&s,const Mv&m){s.x[m.v]=m.y;s.usedN|=(B)1<<m.y;s.usedL|=(B)1<<m.l;s.F.erase(find(s.F.begin(),s.F.end(),m.v));for(int u:r.kids[m.v])s.F.push_back(u);s.k++;}
static void unapply(const Tree&t,const Root&r,St&s,const Mv&m,const vector<int>&F){s.x[m.v]=-1;s.usedN&=~((B)1<<m.y);s.usedL&=~((B)1<<m.l);s.F=F;s.k--;}
static St start(const Tree&t,const Root&r){St s;s.x.assign(t.n,-1);s.x[r.s]=0;s.usedN=1;s.F=r.kids[r.s];return s;}
static u64 key(const Tree&t,const Root&r,const vector<int>&x){static thread_local vector<u64>h;h.assign(t.n,0);
  for(int j=t.n-1;j>=0;j--){int v=r.ord[j];u64 a=mix(x[v]+2);for(int u:r.kids[v])a+=mix(h[u]*3+1);h[v]=mix(a+r.shape[v]);}return h[r.s];}
struct Ex{const Tree&t;const Root&r;int rule;unordered_set<u64>dead;long nodes=0,lim;bool capped=false;vector<vector<Mv>>buf;
  bool go(St&s){if(s.k==t.n)return true;if(++nodes>lim){capped=true;return false;}
    u64 k=key(t,r,s.x);if(dead.count(k))return false;
    vector<Mv>&m=buf[s.k];moves(t,r,s,rule,m);
    for(size_t i=0;i<m.size();i++){vector<int>F=s.F;apply(t,r,s,m[i]);bool ok=go(s);unapply(t,r,s,buf[s.k-1][i],F);if(ok)return true;if(capped)return false;}
    dead.insert(k);return false;}};
// 1 = labelled, 0 = no start and no ties work (exhaustive), -1 = gave up
static int exhaust(const Tree&t,int rule,long lim=4000000){set<u64>seen;bool cap=false;
  for(int v=0;v<t.n;v++){Root r=root(t,v);if(!seen.insert(r.code).second)continue;Ex e{t,r,rule,{},0,lim};e.buf.resize(t.n+1);St s=start(t,r);if(e.go(s))return 1;cap|=e.capped;}
  return cap?-1:0;}
static bool play(const Tree&t,const Root&r,int rule,R&g,St&s){s=start(t,r);vector<Mv>m;while(s.k<t.n){moves(t,r,s,rule,m);if(m.empty())return false;apply(t,r,s,m[g()%m.size()]);}
  vector<char>a(t.n),b(t.n);for(int u=0;u<t.n;u++){a[s.x[u]]=1;if(r.par[u]>=0)b[abs(s.x[u]-s.x[r.par[u]])]=1;}for(int u=0;u<t.n;u++)if(!a[u]||(u&&!b[u]))abort();return true;}
static vector<Tree> readall(){vector<Tree>T;string l;while(getline(cin,l)){stringstream s(l);vector<pair<int,int>>E;int a,b,m=0;
  // accepts "a b a b ..." and "n a b ..." / "name:n a b ..."
  vector<string>w;string z;while(s>>z)w.push_back(z);if(w.empty())continue;int i=w.size()%2;for(;i+1<(int)w.size();i+=2){a=stoi(w[i]);b=stoi(w[i+1]);E.push_back({a,b});m=max({m,a,b});}
  Tree t;t.n=m+1;t.g.resize(t.n);for(auto&e:E){t.g[e.first].push_back(e.second);t.g[e.second].push_back(e.first);}T.push_back(t);}return T;}
static string edges(const Tree&t){string s;for(int u=0;u<t.n;u++)for(int z:t.g[u])if(u<z)s+=to_string(u)+" "+to_string(z)+" ";return s;}
static int rid(const string&s){const char*N[]={"bred","words","grow","any","anygrow","bundle"};for(int i=0;i<6;i++)if(s==N[i])return i;exit(2);}
static int blocks(B m,int lo,int hi){int c=0;bool in=false;for(int i=lo;i<=hi;i++){bool b=bit(m,i);c+=b&&!in;in=b;}return c;}
#include "bredx_more.h"
int main(int c,char**v){string mode=v[1];auto T=readall();
  if(mode=="miss"){int rule=rid(v[2]);vector<int>res(T.size());
    #pragma omp parallel for schedule(dynamic,16)
    for(size_t i=0;i<T.size();i++){auto&t=T[i];R g(i+1);bool ok=false;vector<Root>Q;for(int v=0;v<t.n;v++)Q.push_back(root(t,v));St s;
      for(int k=0;k<200&&!ok;k++)ok=play(t,Q[g()%t.n],rule,g,s);
      res[i]=ok?1:exhaust(t,rule);}
    int m=0,cap=0;for(size_t i=0;i<T.size();i++){if(res[i]==0){m++;printf("MISS %s\n",edges(T[i]).c_str());}if(res[i]<0){cap++;printf("GAVEUP %s\n",edges(T[i]).c_str());}}
    printf("rule %s, %d nodes, %zu trees: missed %d, gave up %d\n",v[2],T[0].n,T.size(),m,cap);return 0;}
  if(mode=="file"){int rule=rid(v[2]);int K=c>3?atoi(v[3]):1000;double pr=0;int ok=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:pr,ok)
    for(size_t i=0;i<T.size();i++){auto&t=T[i];R g(i+1);vector<Root>Q;for(int v=0;v<t.n;v++)Q.push_back(root(t,v));St s;int w=0;for(int k=0;k<K;k++)w+=play(t,Q[g()%t.n],rule,g,s);pr+=double(w)/K;ok+=w>0;
      if(!w){
        #pragma omp critical
        fprintf(stderr,"missed %s: %s\n",v[2],edges(t).c_str());}}
    printf("rule %-7s %zu trees of %d nodes: labelled %d, chance of one try %.5f\n",v[2],T.size(),T[0].n,ok,pr/T.size());return 0;}
  return more(mode,T,c,v);}
