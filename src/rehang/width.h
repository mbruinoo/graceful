// width.h : take a line apart: peel corner leaves (never r); when none is there, jump one arc away from a
// corner node (nodes may briefly carry 4 edges).  Each jump x-y -> x'-y' leaves a debt: p(x)+p(y) = p(x')+p(y') must hold in the smaller tree.  A debt is paid when
// each of its nodes has been peeled or is r or a pinned node (then its place is known).  Randomised; returns the
// least value found of the largest number of debts open at once, and the jumps used.
#pragma once
#include "mine.h"
#include <random>
struct Gen{ // same as Line but up to 128 nodes, with node names; sides as vectors outer to inner
  vector<int> A,B; vector<vector<int>> ad; int r; };
struct Res{ int open,jumps; bool ok; };
static Res takeapart(Gen g,mt19937&R,int o,int in){ int V=g.ad.size(); vector<char> known(V,0); known[g.r]=1; if(o>=0)known[o]=1; if(in>=0)known[in]=1; vector<vector<int>> debt; int mx=0,J=0; vector<int> side(V),pos(V);
  auto rm=[&](int u,int v){ auto&x=g.ad[u]; x.erase(find(x.begin(),x.end(),v)); auto&y=g.ad[v]; y.erase(find(y.begin(),y.end(),u)); };
  while(g.A.size()+g.B.size()>3){ int a=g.A.size(),b=g.B.size(); int C[4]={g.A[0],g.B[0],g.A[a-1],g.B[b-1]}; vector<int> pk; for(int k=0;k<4;k++) if(C[k]!=g.r&&g.ad[C[k]].size()==1) pk.push_back(k);
    if(!pk.empty()){ int k=pk[R()%pk.size()]; int x=C[k],z=g.ad[x][0]; rm(x,z); known[x]=known[z]=1; auto&S=(k&1)?g.B:g.A; if(k<2)S.erase(S.begin()); else S.pop_back();
      vector<vector<int>> d2; for(auto&d:debt){ vector<int> e; for(int v:d) if(!known[v]) e.push_back(v); if(!e.empty()) d2.push_back(e);} debt.swap(d2); continue; }
    // jump: some corner node with 2 edges loses the one that is not the corner arc
    for(int i=0;i<a;i++){side[g.A[i]]=0;pos[g.A[i]]=i;} for(int i=0;i<b;i++){side[g.B[i]]=1;pos[g.B[i]]=i;} struct Mv{int x,y,x2,y2;double w;}; vector<Mv> mv; double tw=0;
    for(int k=0;k<4;k++){ int x=C[k],z=C[k^1]; if(x==g.r) continue; for(int y:g.ad[x]) if(y!=z){ int s=pos[x]+pos[y]; vector<char> in(V,0); vector<int> st={y}; in[y]=1; while(!st.empty()){int v=st.back();st.pop_back(); for(int w:g.ad[v]) if(!in[w]&&!(v==y&&w==x)){in[w]=1;st.push_back(w);} }
      for(int i=max(0,s-b+1);i<=min(a-1,s);i++){ int p=g.A[i],q=g.B[s-i]; if(in[p]==in[q]) continue; int xa=side[x]==0?x:y; if(p==xa) continue; bool cor=false; for(int m=0;m<4;m++) if(p==C[m]||q==C[m]) cor=true; int nk=0; for(int v:{x,y,p,q}) nk+=!known[v]; int over=max(0,(int)g.ad[p].size()-2)+max(0,(int)g.ad[q].size()-2); if(g.ad[p].size()>=4||g.ad[q].size()>=4) continue; int dep=min(s,a+b-2-s); double w=1.0/((1+dep)*(1+nk*nk)*(1+3*over)*(cor?8:1)*(g.ad[x].size()>2?6:1)); mv.push_back({x,y,p,q,w}); tw+=w; } } }
    if(mv.empty()) return {99,J,false}; if(J>4*V) return {99,J,false}; double u=uniform_real_distribution<double>(0,tw)(R); size_t i=0; while(i+1<mv.size()&&u>mv[i].w){u-=mv[i].w;i++;} auto m=mv[i]; rm(m.x,m.y); g.ad[m.x2].push_back(m.y2); g.ad[m.y2].push_back(m.x2); J++; vector<int> e; for(int v:{m.x,m.y,m.x2,m.y2}) if(!known[v]) e.push_back(v); if(!e.empty()) debt.push_back(e); mx=max(mx,(int)debt.size()); }
  return {mx,J,true}; }
