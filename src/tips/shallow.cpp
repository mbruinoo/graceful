// shallow : how close to the throat can q stand?  Exact search over lines of H with v on slot 0 and a throat, q pinned at depth 0, 1, 2, ..
#include <bits/stdc++.h>
using namespace std; int n,N,lo; vector<int> par,dep,side; vector<vector<int>> adj; int at[256],slot[256]; long long nodes,cap=30000000; unsigned found; int q; bool full; int want=-1; vector<int> sol;
bool rec(int L){ if(++nodes>cap){full=true;return true;} if(!L){int s=slot[q];int d=s<lo?lo-1-s:s-lo; if(d<31&&!(found>>d&1)){found|=1u<<d; if(d==want||(want<0&&0)){sol.assign(slot,slot+n);} } return d==want||false;}
 for(int i=max(0,lo-L);i<lo&&i+L<=N;i++){int a=at[i],b=at[i+L];
  if(a>=0&&b>=0){if((par[a]==b||par[b]==a)){ if(rec(L-1))return true;} continue;} // each length once, so an edge cannot be used twice
  auto put=[&](int u,int s){at[s]=u;slot[u]=s;}; auto un=[&](int u,int s){at[s]=-1;slot[u]=-1;};
  if(a>=0){for(int w:adj[a])if(slot[w]<0){put(w,i+L);bool r=rec(L-1);un(w,i+L);if(r)return true;}}
  else if(b>=0){for(int w:adj[b])if(slot[w]<0){put(w,i);bool r=rec(L-1);un(w,i);if(r)return true;}}
  else for(int u=1;u<n;u++){int p=par[u];if(slot[u]<0&&slot[p]<0){int x=side[u]?p:u,y=side[u]?u:p;put(x,i);put(y,i+L);bool r=rec(L-1);un(x,i);un(y,i+L);if(r)return true;}}
 } return false;}
int main(int c,char**v){bool ln=c>1;if(ln)cap=3000000;string z; // stdin: tree names, q = [ ].  prints name, tmax, least depth of q over all lines with v on 0 and a throat (-1 none, -2 cap)
 while(cin>>z){int tmax;cin>>tmax;par.clear();dep.clear();adj.clear();side.clear();vector<int>st;for(char ch:z){if(ch=='('||ch=='['){int p=st.empty()?-1:st.back();par.push_back(p);dep.push_back(p<0?0:dep[p]+1);if(ch=='[')q=par.size()-1;st.push_back(par.size()-1);}else st.pop_back();}
  n=par.size();N=n-1;adj.resize(n);side.resize(n);lo=0;for(int u=0;u<n;u++){side[u]=dep[u]&1;lo+=!side[u];if(u){adj[u].push_back(par[u]);adj[par[u]].push_back(u);}}
  int best=-1;bool cp=false;for(int t=0;t<=min(tmax,30);t++){ // q fixed at depth t
   int s=side[q]?lo+t:lo-1-t; if(q==0?s!=0:(s<=0||s>N))continue; // q = v has one possible depth
   memset(at,-1,sizeof at);memset(slot,-1,sizeof slot);at[0]=0;slot[0]=0;at[s]=q;slot[q]=s;nodes=0;full=false;found=0;want=t;
   bool r=rec(N);if(full)cp=true;else if(r){best=t;break;}}
  printf("%s %d %d",z.c_str(),tmax,best>=0?best:cp?-2:-1);if(ln&&best>=0)for(int s:sol)printf(" %d",s);puts("");fflush(stdout);}}
