// Referee A: for every tree B on n nodes and every node y, the least distance from y's number to the nearer end over all graceful labellings.
// Theorem 1 needs that distance to be at most s-1.  usage: near n
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <string>
#include <algorithm>
using namespace std; int n; vector<vector<int>> A; int f[32],at[32]; unsigned used;
string code(int v,int p){ vector<string> c; for(int u:A[v]) if(u!=p) c.push_back(code(u,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
string canon(){ int m=A.size(); vector<int> d(m),l; for(int i=0;i<m;i++){d[i]=A[i].size(); if(d[i]<=1)l.push_back(i);} int r=m; while(r>2){ vector<int> q; r-=l.size(); for(int v:l) for(int u:A[v]) if(--d[u]==1) q.push_back(u); l=q; } string s; for(int v:l) s=max(s,code(v,-1)); return s; }
bool put(int v,int x,unsigned&u0){ u0=used; f[v]=x; at[x]=v; for(int u:A[v]) if(f[u]>=0){ unsigned b=1u<<abs(f[u]-x); if(used&b) return false; used|=b; } return true; }
void take(int v,unsigned u0){ at[f[v]]=-1; f[v]=-1; used=u0; }
bool rec(int l){ while(l&&(used>>l&1)) l--; if(!l) return true; unsigned a,b;
  for(int i=0;i+l<n;i++){ int u=at[i],w=at[i+l]; if(u>=0&&w>=0) continue;
    if(u>=0||w>=0){ int z=u>=0?u:w,x=u>=0?i+l:i; for(int v:A[z]) if(f[v]<0){ bool r=put(v,x,a)&&rec(l); take(v,a); if(r) return true; } }
    else for(int v=0;v<n;v++) if(f[v]<0) for(int t:A[v]) if(f[t]<0){ bool r=false; if(put(v,i,a)){ r=put(t,i+l,b)&&rec(l); take(t,b);} take(v,a); if(r) return true; } }
  return false; }
int main(int c,char**v){ int N=atoi(v[1]); vector<vector<vector<int>>> T={{{}}}; for(int m=2;m<=N;m++){ set<string> S; vector<vector<vector<int>>> U; for(auto&t:T) for(int i=0;i<m-1;i++){ A=t; A.push_back({i}); A[i].push_back(m-1); if(S.insert(canon()).second) U.push_back(A); } T=U;
    n=m; long cnt[32]={0}; string ex; int mx=0; if(m<4) continue; for(auto&t:T){ A=t; for(int y=0;y<n;y++){ int d=0; for(;;d++){ if(2*d>n-1){ d=99; break; } for(int i=0;i<n;i++) f[i]=at[i]=-1; used=0; unsigned u; put(y,d,u); if(rec(n-1)) break; } cnt[min(d,31)]++; if(d>mx||(d==mx&&ex.empty())){ mx=d; ex=code(y,-1); } } }
    printf("n=%d trees %zu (tree, node) by least distance 0,1,2,3: %ld %ld %ld %ld none %ld; e.g. %d at %s\n",m,T.size(),cnt[0],cnt[1],cnt[2],cnt[3],cnt[31],mx,ex.c_str()); fflush(stdout); } }
