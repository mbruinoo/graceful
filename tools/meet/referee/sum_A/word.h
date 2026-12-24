// Referee A of SUM.md: words, sides, the mod 2 rule, a plain search. Written from the text only.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
struct Sz{int n,f,s;};                       // nodes, nodes on side of first step, on the other side
// side of step i (0-based) = i&1; a leaf of step i is on side (i+1)&1
inline void sides(const string&w,int&A,int&B){A=B=0;for(size_t i=0;i<w.size();i++){((i&1)?B:A)++;if(w[i]=='1')((i&1)?A:B)++;}}
inline int nodes(const string&w){int n=w.size();for(char c:w)n+=c=='1';return n;}
inline int lam(int n){return 7*(n/24)-3;}
inline bool no000(const string&w){return w.find("000")==string::npos;}
// -1: some two-node unknown; 0/1: value of D with everything known.
// first step on place p of its side, last on place q of its side
inline int Dval(const string&w,int p,int q){
  int L=w.size(),A,B;sides(w,A,B);int S[2]={A,B};
  map<int,int> known; // step -> place
  if(w[0]=='1')known[0]=p; if(w[L-1]=='1')known[L-1]=q;
  int T=S[(L-1)&1];
  // run 0 0 at an end, the end node on an extreme place: its neighbour is forced on the same extreme
  if(w[0]=='0'&&w[1]=='0'&&L>2){ if(p==0)known[1]=0; else if(p==A-1)known[1]=B-1; }
  if(w[L-1]=='0'&&w[L-2]=='0'&&L>2){int O=S[(L-2)&1]; if(q==0)known[L-2]=0; else if(q==T-1)known[L-2]=O-1;}
  int D=((A-1)*(B-1))&1;
  for(int i=1;i<L-1;i++)if(w[i]=='0'){if(!known.count(i))return -1;}
  for(auto&k:known)D^=k.second&1;
  return D;
}
inline bool allowed(const string&w,int p,int q){return Dval(w,p,q)!=1;}

// search for an alpha-labelling with given places of first and last spine node: works on edge sums,
// always the next lowest or next highest missing sum, whichever has fewer choices
struct Search{
  int n;vector<vector<int>> adj;vector<int> sd,pl;int S[2];vector<int> at[2];vector<char> used;ll left;bool cut;mt19937 rng{1};
  bool rnd=false;
  void init(const string&w){int L=w.size();n=nodes(w);adj.assign(n,{});sd.assign(n,0);
    int id=L;for(int i=0;i<L;i++){sd[i]=i&1;if(i){adj[i].push_back(i-1);adj[i-1].push_back(i);}if(w[i]=='1'){sd[id]=(i+1)&1;adj[i].push_back(id);adj[id].push_back(i);id++;}}
    S[0]=S[1]=0;for(int v=0;v<n;v++)S[sd[v]]++;}
  void clear(){pl.assign(n,-1);for(int k:{0,1})at[k].assign(S[k],-1);used.assign(n-1,0);}
  bool put(int v,int p){if(p<0||p>=S[sd[v]]||pl[v]>=0||at[sd[v]][p]>=0)return false;
    int k=0;for(;k<(int)adj[v].size();k++){int u=adj[v][k];if(pl[u]>=0){int s=p+pl[u];if(used[s])break;used[s]=1;}}
    if(k<(int)adj[v].size()){for(int j=0;j<k;j++){int u=adj[v][j];if(pl[u]>=0)used[p+pl[u]]=0;}return false;}
    pl[v]=p;at[sd[v]][p]=v;return true;}
  void rem(int v){int p=pl[v];for(int u:adj[v])if(pl[u]>=0)used[p+pl[u]]=0;at[sd[v]][p]=-1;pl[v]=-1;}
  struct O{int a,pa,b,pb;};
  void opts(int s,vector<O>&o){o.clear();
    for(int i=max(0,s-S[1]+1);i<S[0]&&i<=s;i++){int j=s-i,a=at[0][i],b=at[1][j];
      if(a>=0&&b>=0)continue;
      if(a>=0){for(int u:adj[a])if(pl[u]<0)o.push_back({u,j,-1,0});}
      else if(b>=0){for(int u:adj[b])if(pl[u]<0)o.push_back({u,i,-1,0});}
      else for(int v=0;v<n;v++)if(sd[v]==0&&pl[v]<0)for(int u:adj[v])if(pl[u]<0)o.push_back({v,i,u,j});}}
  bool go(){int lo=0,hi=n-2;while(lo<=hi&&used[lo])lo++;if(lo>hi)return true;while(used[hi])hi--;
    if(--left<0){cut=true;return false;}
    vector<O> x,y;opts(lo,x);if(x.empty())return false;if(hi!=lo){opts(hi,y);if(y.size()<x.size())swap(x,y);}
    if(rnd)shuffle(x.begin(),x.end(),rng);
    for(auto&o:x){if(!put(o.a,o.pa))continue;if(o.b<0){if(go())return true;}else if(put(o.b,o.pb)){if(go())return true;rem(o.b);}rem(o.a);if(cut)return false;}
    return false;}
  // 1 met, 0 impossible, -1 limit
  int solve(int L,int p,int q,ll lim){clear();cut=false;left=lim;rnd=false;if(!put(0,p)||!put(L-1,q))return 0;if(go())return 1;if(!cut)return 0;
    rnd=true;for(int t=0;t<30;t++){clear();cut=false;left=lim*(1+t/8);put(0,p);put(L-1,q);if(go())return 1;if(!cut)return 0;}return -1;}
  bool check()const{vector<char>u(n-1,0);set<pair<int,int>>P;for(int v=0;v<n;v++){if(pl[v]<0||pl[v]>=S[sd[v]]||!P.insert({sd[v],pl[v]}).second)return false;for(int k:adj[v])if(k>v){int s=pl[v]+pl[k];if(s<0||s>n-2||u[s])return false;u[s]=1;}}return true;}
};
