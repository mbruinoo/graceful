// Method 2. Counts labellings of ONE tree with the root on 0 by placing the lengths m, m-1, ..., 1.
// Interchangeable subtrees (identical siblings) are entered only in order; the count is then
// multiplied by |Aut| of the rooted tree. Shares nothing with enum.cpp but the tree generator.
#pragma once
#include <cmath>
#include <cstring>
#include "trees.h"
struct Solver {
  int m; int par[128], prv[128], lab[128], touch[128]; bool done[128], used[128]; int res[128];
  std::vector<int> adj[128]; u64 sols, nodes, limit; bool over;
  void build(Forest&F,int t,int p){ // adds subtree t as a child of node p (p<0: root)
    int v=m++; par[v]=p; prv[v]=-1; if(p>=0){adj[p].push_back(v);}
    int last=-1,lastt=-1;
    for(int c:F.ch[t]){ int w=m; build(F,c,v); if(c==lastt) prv[w]=last; last=w; lastt=c; }
  }
  bool allowed(int c){ for(int a=c;a>0;a=par[a]) if(!touch[a] && prv[a]>=0 && !touch[prv[a]]) return false; return true; }
  // label node v with x while placing length d through edge e; reserve the lengths thereby fixed
  int trail[512], nt;
  bool reserve(int c,int d){ if(done[c]) return true; int x=lab[c], y=lab[par[c]]; if(x<0||y<0) return true;
    int q=x>y?x-y:y-x; if(q>=d || res[q]) return false; res[q]=c; trail[nt++]=q; return true; }
  bool set(int v,int x,int d){ lab[v]=x; used[x]=true; if(v>0 && !reserve(v,d)) return false; for(int w:adj[v]) if(!reserve(w,d)) return false; return true; }
  void go(int d){
    if(over) return;
    if(!d){sols++; return;}
    if(++nodes>limit && limit){over=true;return;}
    if(res[d]){ int c=res[d]; if(!allowed(c)) return; place(c,d,lab[c],lab[par[c]]); return; }
    for(int c=1;c<m;c++){
      if(done[c]) continue; int p=par[c]; int x=lab[c], y=lab[p];
      if(x>=0&&y>=0) continue;
      if(!allowed(c)) continue;
      if(y>=0){ if(y+d<=m-1 && !used[y+d]) place(c,d,y+d,y); if(y-d>=0 && !used[y-d]) place(c,d,y-d,y); }
      else if(x>=0){ if(x+d<=m-1 && !used[x+d]) place(c,d,x,x+d); if(x-d>=0 && !used[x-d]) place(c,d,x,x-d); }
      else for(int a=0;a+d<=m-1;a++) if(!used[a]&&!used[a+d]){ place(c,d,a,a+d); place(c,d,a+d,a); }
    }
  }
  void place(int c,int d,int x,int y){ // child c gets x, its parent y, edge of length d done
    int p=par[c]; bool nc=lab[c]<0, np=lab[p]<0; int mark=nt;
    done[c]=true; for(int a=c;a>0;a=par[a]) touch[a]++;
    bool ok=true;
    if(nc) ok=set(c,x,d);
    if(np){ if(ok) ok=set(p,y,d); else {lab[p]=y; used[y]=true;} }
    if(ok) go(d-1);
    if(nc){used[x]=false;lab[c]=-1;} if(np){used[y]=false;lab[p]=-1;}
    while(nt>mark) res[trail[--nt]]=0;
    done[c]=false; for(int a=c;a>0;a=par[a]) touch[a]--;
  }
  // number of labellings of rooted tree t with the root on 0, counting nodes as distinct
  long double run(Forest&F,int t,u64 lim=0){
    m=0; for(auto&a:adj) a.clear(); build(F,t,-1);
    memset(done,0,sizeof done); memset(used,0,sizeof used); memset(res,0,sizeof res); memset(touch,0,sizeof touch);
    for(int i=0;i<m;i++) lab[i]=-1;
    nt=0; sols=0; nodes=0; limit=lim; over=false; lab[0]=0; used[0]=true;
    go(m-1); if(over) return -1;
    return (long double)sols * autL(F,t);
  }
  long double autL(Forest&F,int t){ long double a=1; int run_=0; auto&c=F.ch[t]; for(size_t i=0;i<c.size();i++){ run_=(i&&c[i]==c[i-1])?run_+1:1; a*=autL(F,c[i])*run_; } return a; }
};
