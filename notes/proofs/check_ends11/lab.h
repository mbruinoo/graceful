// Reader B's forest builder, labelling search and definition check (used by walk2.cpp and cut2.cpp).
#pragma once
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <shared_mutex>
#include <atomic>
using namespace std; typedef uint64_t u64;
static const char *LET="dgij";
static const vector<int> ARMS[4]={{3},{1,2},{2,2},{-1}};   // j handled separately
static const int WT[4]={4,5,6,7};

// ---------------- forest of spine pieces ----------------
struct G{int n=0;vector<vector<int>>adj;vector<int>col;vector<pair<int,int>>ed;
  int node(int c){adj.emplace_back();col.push_back(c);return n++;}
  int child(int u){int v=node(col[u]^1);adj[u].push_back(v);adj[v].push_back(u);ed.push_back(col[u]==0?make_pair(u,v):make_pair(v,u));return v;}
  void path(int u,int len){while(len--)u=child(u);}
  // hang letter l on spine node s
  void letter(int s,int l){ if(l==0){path(s,3);return;} int r=child(s);
    if(l==1){path(r,1);path(r,2);} else if(l==2){path(r,2);path(r,2);} else {path(r,2);int b=child(r);child(b);child(b);} }
  // append a spine path of word w, first spine node of colour c0; returns (first,last)
  pair<int,int> word(const vector<int>&w,int c0){int f=-1,p=-1;for(int l:w){int s=p<0?node(c0):child(p);if(f<0)f=s;p=s;letter(s,l);}return {f,p};}
  int count(int c)const{int k=0;for(int x:col)k+=x==c;return k;}
};

// ---------------- labelling search ----------------
struct Lab{
  const G&g;int M[2];int E;vector<int>pos;u64 used[2],left;long nodes,limit;mt19937 rng;bool shuf=false;
  Lab(const G&g):g(g){M[0]=g.count(0);M[1]=g.count(1);E=g.ed.size();}
  // new sums made by putting v on x (0 if impossible)
  bool sumsAt(int v,int x,u64&m)const{for(int w:g.adj[v])if(pos[w]>=0){u64 b=1ull<<(x+pos[w]);if(x+pos[w]>=E||!(left&b)||(m&b))return false;m|=b;}return true;}
  bool place(int v,int x){if(x<0||x>=M[g.col[v]]||(used[g.col[v]]>>x&1))return false;u64 m=0;if(!sumsAt(v,x,m))return false;pos[v]=x;used[g.col[v]]|=1ull<<x;left&=~m;return true;}
  struct Mv{short a,x,b,y;};
  bool twin(int v)const{ // v is an unplaced leaf whose parent has an earlier unplaced leaf
    if(g.adj[v].size()!=1)return false;int p=g.adj[v][0];if(g.adj[p].size()<2)return false;for(int w:g.adj[p]){if(w==v)return false;if(g.adj[w].size()==1&&pos[w]<0&&!isfix[w])return !isfix[v];}return false;}
  vector<char>isfix;
  void movesFor(int s,vector<Mv>&o,size_t cap){o.clear();for(auto&e:g.ed){int u=e.first,v=e.second;int pu=pos[u],pv=pos[v];if(pu>=0&&pv>=0)continue;
      auto one=[&](int w,int y){if(y<0||y>=M[g.col[w]]||(used[g.col[w]]>>y&1))return;if(twin(w))return;u64 m=0;if(!sumsAt(w,y,m))return;o.push_back({(short)w,(short)y,-1,0});};
      if(pu>=0)one(v,s-pu);else if(pv>=0)one(u,s-pv);
      else{if(twin(u)||twin(v))continue;int lo=max(0,s-M[1]+1),hi=min(M[0]-1,s);for(int x=lo;x<=hi;x++){int y=s-x;if((used[0]>>x&1)||(used[1]>>y&1))continue;
          u64 m=1ull<<s;if(!(left&m))return;if(!sumsAt(u,x,m)||!sumsAt(v,y,m))continue;o.push_back({(short)u,(short)x,(short)v,(short)y});}}
      if(o.size()>cap)return;}}
  bool dfs(){if(!left)return true;if(++nodes>limit)return false;int hi=63-__builtin_clzll(left),lo=__builtin_ctzll(left);
    vector<Mv>A,B;movesFor(hi,A,100000);if(A.empty())return false;if(lo!=hi){movesFor(lo,B,A.size());if(B.empty())return false;if(B.size()<A.size())A.swap(B);}
    if(shuf)shuffle(A.begin(),A.end(),rng);
    for(auto&m:A){u64 L=left,U0=used[0],U1=used[1];bool ok=place(m.a,m.x);if(ok&&m.b>=0)ok=place(m.b,m.y);
      if(ok&&dfs())return true;left=L;used[0]=U0;used[1]=U1;pos[m.a]=-1;if(m.b>=0)pos[m.b]=-1;if(nodes>limit)return false;}
    return false;}
  // fixed: (node,place).  1 found (pos), 0 none, -1 undecided
  int run(const vector<pair<int,int>>&fixed,long lim,int tries){
    if(M[0]>63||M[1]>63||E>63)return -1;
    for(int t=0;t<tries;t++){pos.assign(g.n,-1);isfix.assign(g.n,0);used[0]=used[1]=0;left=E?((E==64)?~0ull:((1ull<<E)-1)):0;nodes=0;limit=lim;shuf=t>0;rng.seed(t*7919+1);
      for(auto&f:fixed){isfix[f.first]=1;}
      for(auto&f:fixed){if(pos[f.first]>=0){if(pos[f.first]!=f.second)return 0;continue;}if(!place(f.first,f.second))return 0;}
      if(dfs()){for(int v=0;v<g.n;v++)if(pos[v]<0){int c=g.col[v];for(int x=0;x<M[c];x++)if(!(used[c]>>x&1)){pos[v]=x;used[c]|=1ull<<x;break;}}return 1;}
      if(nodes<=limit)return 0;}
    return -1;}
};
// from the definition: places 0..M-1 on each colour, edge sums 0..E-1 once each
static bool verify(const G&g,const vector<int>&f){for(int c=0;c<2;c++){vector<int>x;for(int v=0;v<g.n;v++)if(g.col[v]==c)x.push_back(f[v]);sort(x.begin(),x.end());for(int i=0;i<(int)x.size();i++)if(x[i]!=i)return false;}
  vector<int>s;for(auto&e:g.ed)s.push_back(f[e.first]+f[e.second]);sort(s.begin(),s.end());for(int i=0;i<(int)s.size();i++)if(s[i]!=i)return false;return true;}
static atomic<long>bad_verify{0};

