// core.cpp: smallest stuck size of D(a,b)+path L under move set (flags: 1=L2, 2=P2), L1 always.
// usage: ./core a b L flags [seconds]  ; value 2 = reduces to one edge. Exhaustive over graceful lines unless it prints TIMEOUT.
#include <bits/stdc++.h>
using namespace std;
typedef string Key; // key[d-1]=left endpoint of the bracket of length d
int FL; double LIM; chrono::steady_clock::time_point T0; bool timeout_=false;
unordered_map<Key,int> memo;
Key canon(const Key&k){int m=k.size()+1; Key r(k.size(),0); for(int d=1;d<m;d++) r[d-1]=(char)(m-1-(k[d-1]+d)); return min(k,r);}
// try removal of set S (sorted slots); return child key or empty (m' = m-|S|)
bool closeit(const Key&k,int m,const int*S,int ns,Key&out){
  int mm=m-ns; out.assign(mm-1,0); vector<char> seen(mm,0);
  for(int d=1;d<m;d++){int u=k[d-1],v=u+d; bool rem=false; for(int i=0;i<ns;i++) if(S[i]==u||S[i]==v) rem=true; if(rem) continue;
    int cu=0,cv=0; for(int i=0;i<ns;i++){ if(S[i]<u)cu++; if(S[i]<v)cv++; }
    int nd=(v-cv)-(u-cu); if(nd<1||nd>=mm||seen[nd]) return false; seen[nd]=1; out[nd-1]=(char)(u-cu);}
  return true;}
int minstuck(const Key&k){
  int m=k.size()+1; if(m<=2) return 2;
  Key c=canon(k); auto it=memo.find(c); if(it!=memo.end()) return it->second;
  if(chrono::duration<double>(chrono::steady_clock::now()-T0).count()>LIM){timeout_=true;return 99;}
  vector<int> deg(m,0),nb(m,-1); for(int d=1;d<m;d++){int u=k[d-1],v=u+d;deg[u]++;deg[v]++;nb[u]=v;nb[v]=u;}
  // neighbour lists for deg2 check
  vector<array<int,2>> adj(m,{-1,-1}); for(int d=1;d<m;d++){int u=k[d-1],v=u+d; if(adj[u][0]<0)adj[u][0]=v; else adj[u][1]=v; if(adj[v][0]<0)adj[v][0]=u; else adj[v][1]=u;}
  vector<int> lv; for(int x=0;x<m;x++) if(deg[x]==1) lv.push_back(x);
  int best=m; Key ch; int S[2]; bool any=false;
  for(int x:lv){ S[0]=x; if(closeit(k,m,S,1,ch)){any=true; best=min(best,minstuck(ch)); if(best==2) goto done;} }
  if(FL&1) for(size_t i=0;i<lv.size();i++)for(size_t j=i+1;j<lv.size();j++){ if(m<=3) continue; int a=lv[i],b=lv[j]; S[0]=a;S[1]=b; if(closeit(k,m,S,2,ch)){any=true;best=min(best,minstuck(ch)); if(best==2) goto done;} }
  if(FL&2) for(int x:lv){ int p=adj[x][0]; if(deg[p]!=2||m<=3) continue; S[0]=min(x,p);S[1]=max(x,p); if(closeit(k,m,S,2,ch)){any=true;best=min(best,minstuck(ch)); if(best==2) goto done;} }
  done:
  if(!timeout_) memo[c]=best; return best;}
int n; vector<vector<int>> adjT; vector<int> order_,par_,pos_; vector<char> us,ul; long long nlines=0; int bestcore;
bool rec(int i){ // returns true if found 2
  if(timeout_) return true;
  if(i==n){ nlines++; Key k(n-1,0); for(int x=0;x<n;x++){if(x==2)continue;int a=pos_[x],b=pos_[par_[x]]; int u=min(a,b),d=abs(a-b); k[d-1]=(char)u;}
    int r=minstuck(k); bestcore=min(bestcore,r); return bestcore==2; }
  int x=order_[i],p=pos_[par_[x]];
  for(int s=0;s<n;s++){ if(us[s])continue; int d=abs(s-p); if(!d||ul[d])continue; us[s]=1;ul[d]=1;pos_[x]=s; if(rec(i+1)) return true; us[s]=0;ul[d]=0;}
  return false;}
int main(int argc,char**argv){
  int a=atoi(argv[1]),b=atoi(argv[2]),L=atoi(argv[3]); FL=atoi(argv[4]); LIM=argc>5?atof(argv[5]):600; T0=chrono::steady_clock::now();
  n=3+a+b+L; adjT.assign(n,{}); auto E=[&](int u,int v){adjT[u].push_back(v);adjT[v].push_back(u);};
  E(0,2);E(1,2);int v=3; for(int i=0;i<a;i++)E(0,v++); for(int i=0;i<b;i++)E(1,v++); int prev=2; for(int i=0;i<L;i++){E(prev,v);prev=v++;}
  // BFS order from w (vertex 2), with the path first so long constraints are placed early
  order_={2}; par_.assign(n,-1); vector<char> vis(n,0); vis[2]=1; for(size_t i=0;i<order_.size();i++){int x=order_[i]; for(int y:adjT[x]) if(!vis[y]){vis[y]=1;par_[y]=x;order_.push_back(y);}}
  if(getenv("LINEKEY")){ // positions of vertices 0..n-1 comma separated
    vector<int> P; stringstream ss(getenv("LINEKEY")); string t; while(getline(ss,t,',')) P.push_back(atoi(t.c_str()));
    Key k(n-1,0); for(int x=0;x<n;x++) for(int y:adjT[x]) if(x<y){int u=min(P[x],P[y]),d=abs(P[x]-P[y]); k[d-1]=(char)u;}
    printf("minstuck of given line = %d\n",minstuck(k)); return 0;}
  pos_.assign(n,0); us.assign(n,0); ul.assign(n,0); bestcore=n;
  bool done=false;
  for(int s=0;s<n&&!done;s++){us[s]=1;pos_[2]=s; if(rec(1)) done=true; us[s]=0;}
  printf("D(%d,%d)+%d n=%d flags=%d core=%d lines=%lld memo=%zu %s\n",a,b,L,n,FL,bestcore,nlines,memo.size(),timeout_?"TIMEOUT(core is an upper bound)":(bestcore==2?"":"exhaustive"));
}
