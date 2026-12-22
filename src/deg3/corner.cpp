// corner.cpp LIMIT TRIES < "name t" lines : randomised search for a line with the root on slot t.
// CORNER=1: the edge of sum 0 (the longest edge) must have a leaf, not the root, at one end ("a corner leaf");
// by inside-out this covers the edge of sum n-2 as well when slot f-1-t is asked too.
// Output: name t found tries nodes  (found: 1 = line found and checked from the definition, 0 = not found,
// 2 = search finished without a line, so none exists)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int n,f,g,T; vector<int> par,side,dep; vector<vector<int>> ad;
int pos[256]; int rowN[2][256]; bool used[512]; int order[512]; long long nodes,LIM; bool cut,CORNER; mt19937_64 rng;
void place(int u,int p){pos[u]=p;rowN[side[u]][p]=u;for(int w:ad[u])if(pos[w]>=0)used[pos[u]+pos[w]]=1;}
void unplace(int u){for(int w:ad[u])if(pos[w]>=0)used[pos[u]+pos[w]]=0;rowN[side[u]][pos[u]]=-1;pos[u]=-1;}
bool canplace(int u,int p){ if(rowN[side[u]][p]>=0) return false; if(u==0&&p!=T) return false; static bool loc[512]; vector<int> tch;
  bool ok=true; for(int w:ad[u])if(pos[w]>=0){int s=p+pos[w];if(used[s]||loc[s]){ok=false;break;}loc[s]=1;tch.push_back(s);} for(int s:tch)loc[s]=0; return ok;}
bool check(){ vector<int> c(2*n,0); for(int v=1;v<n;v++){int s=pos[v]+pos[par[v]]; if(s<0||s>n-2||c[s]++) return false;} for(int sd=0;sd<2;sd++){vector<int>p; for(int v=0;v<n;v++) if(side[v]==sd)p.push_back(pos[v]); sort(p.begin(),p.end()); for(int i=0;i<(int)p.size();i++) if(p[i]!=i) return false;}
  if(CORNER){ // edge of sum 0 has a non-root leaf end
    for(int v=1;v<n;v++) if(pos[v]+pos[par[v]]==0){ int a=v,b=par[v]; bool ok=(ad[a].size()==1&&a!=0)||(ad[b].size()==1&&b!=0); return ok; } }
  return pos[0]==T; }
bool rec(int k){
  if(k==n-1) return check();
  if(++nodes>LIM){cut=true;return false;}
  int s=order[k]; if(used[s]) return rec(k+1);
  struct C{int a,p,b,q;}; vector<C> c;
  for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i;int x=rowN[0][i],y=rowN[1][j];
    if(x>=0&&y>=0)continue;
    if(x>=0||y>=0){int a=x>=0?x:y,p=x>=0?j:i; int leafdone=0;
      for(int w:ad[a])if(pos[w]<0){ if(ad[w].size()==1&&w!=0){ if(leafdone) continue; leafdone=1; }
        if(CORNER&&s==0&&!((ad[w].size()==1&&w!=0)||(ad[a].size()==1&&a!=0))) continue;
        c.push_back({w,p,-1,0}); } }
    else { for(int v=1;v<n;v++){int a=v,b=par[v]; if(pos[a]>=0||pos[b]>=0)continue; int u0=side[a]==0?a:b,u1=side[a]==0?b:a;
        if(CORNER&&s==0&&!((ad[a].size()==1&&a!=0)||(ad[b].size()==1&&b!=0))) continue;
        if(ad[a].size()==1){bool tw=false;for(int w:ad[b]) if(w<a && w!=par[b] && ad[w].size()==1 && pos[w]<0 && par[w]==b) {tw=true;break;} if(tw)continue;}
        c.push_back({u0,i,u1,j}); } } }
  shuffle(c.begin(),c.end(),rng);
  for(auto&e:c){ if(e.b<0){ if(!canplace(e.a,e.p)) continue; place(e.a,e.p); if(used[s]&&rec(k+1)) return true; unplace(e.a);} 
    else { if(!canplace(e.a,e.p)) continue; place(e.a,e.p); if(canplace(e.b,e.q)){ place(e.b,e.q); if(rec(k+1)) return true; unplace(e.b);} unplace(e.a);} 
    if(nodes>LIM) return false; }
  return false;
}
int main(int argc,char**argv){ LIM=argc>1?atoll(argv[1]):1000000; int tries=argc>2?atoi(argv[2]):10; CORNER=getenv("CORNER")&&atoi(getenv("CORNER")); char buf[8192];
  while(scanf("%s %d",buf,&T)==2){ string nm=buf; par.clear();dep.clear(); vector<int> st; n=0;
    for(char ch:nm){ if(ch=='('){ int v=n++; par.push_back(st.empty()?-1:st.back()); dep.push_back(st.size()); st.push_back(v);} else st.pop_back(); }
    ad.assign(n,{}); for(int v=1;v<n;v++){ad[v].push_back(par[v]);ad[par[v]].push_back(v);} side.resize(n); f=g=0; for(int v=0;v<n;v++){side[v]=dep[v]&1; if(side[v]) g++; else f++;}
    for(int k=0;k<n-1;k++) order[k]=(k&1)? n-2-k/2 : k/2;
    int res=0,tr; long long tot=0;
    for(tr=0;tr<tries;tr++){ rng.seed(tr*7919+13); for(int v=0;v<n;v++)pos[v]=-1; memset(rowN,-1,sizeof rowN); memset(used,0,sizeof used); nodes=0; cut=false;
      bool ok=rec(0); tot+=nodes; if(ok){res=1;break;} if(!cut){res=2;break;} }
    printf("%s %d %d %d %lld\n",nm.c_str(),T,res,tr,tot); fflush(stdout); }
}
