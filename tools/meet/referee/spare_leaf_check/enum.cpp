// Method 1. Lists every graceful tree with m edges once (as an edge set on the numbers 0..m),
// roots it at 0 and counts the rooted shapes. For a rooted tree T with m nodes,
// L(T) = count(T with a leaf added at the root) * |Aut of that rooted tree|.
// Usage: enum M   -> tests rule 1 (T v S with at most M nodes) and rule 2 (T with at most M-1 nodes).
#include <cmath>
#include <unordered_map>
#include "trees.h"
static int M, m, par_[32], rk[32], nb[32][32], deg_[32];
static u64 *keys; static u64 *cnt; static const size_t CAP=1u<<22;
static u64 total;
static inline int find(int x){ while(par_[x]!=x) x=par_[x]; return x; }
static u64 hsh(int v,int p){ u64 s=0; for(int i=0;i<deg_[v];i++){int w=nb[v][i]; if(w!=p) s+=mix(hsh(w,v));} return mix(s+17); }
static void rec(int d){
  if(!d){
    total++;
    bool leaf=false; for(int i=0;i<deg_[0];i++) if(deg_[nb[0][i]]==1){leaf=true;break;}
    if(!leaf) return;
    u64 k=hsh(0,-1); size_t i=k&(CAP-1);
    while(keys[i]!=k){ if(!keys[i]){fprintf(stderr,"unknown shape\n");exit(1);} i=(i+1)&(CAP-1); }
    cnt[i]++; return;
  }
  for(int a=0;a+d<=m;a++){
    int b=a+d, x=find(a), y=find(b); if(x==y) continue;
    if(rk[x]<rk[y]) std::swap(x,y);
    par_[y]=x; int old=rk[x]; if(rk[x]==rk[y]) rk[x]++;
    nb[a][deg_[a]++]=b; nb[b][deg_[b]++]=a;
    rec(d-1);
    deg_[a]--; deg_[b]--; par_[y]=y; rk[x]=old;
  }
}
int main(int argc,char**argv){
  M=atoi(argv[1]);
  Forest F; F.all(M+1);
  keys=(u64*)calloc(CAP,8); cnt=(u64*)calloc(CAP,8);
  std::vector<double> L(F.ch.size(),-1);
  std::vector<int> plus(F.ch.size(),-1);
  for(int n=1;n<=M;n++){
    m=n; // T has n nodes, T+ has n edges
    for(size_t i=0;i<CAP;i++){keys[i]=0;cnt[i]=0;}
    auto slot=[&](u64 k){ size_t i=k&(CAP-1); while(keys[i]&&keys[i]!=k) i=(i+1)&(CAP-1); return i; };
    for(int t:F.by[n+1]){ size_t i=slot(F.h[t]); if(keys[i]){fprintf(stderr,"hash collision\n");return 1;} keys[i]=F.h[t]; }
    for(int i=0;i<=m;i++){par_[i]=i;rk[i]=0;deg_[i]=0;}
    total=0; rec(m);
    for(int t:F.by[n]){
      std::vector<int> c=F.ch[t]; c.push_back(0); int u=F.make(c);
      plus[t]=u; L[t]=(double)cnt[slot(F.h[u])]*F.aut[u];
    }
    double mn=1e300,mx=0; int zero=0; for(int t:F.by[n]){ mn=std::min(mn,L[t]); if(L[t]==0) zero++; }
    printf("n=%2d rooted trees %6zu  graceful trees with %d edges %llu  min L %.0f  zeros %d\n",n,F.by[n].size(),n,(unsigned long long)total,mn,zero);
    fflush(stdout);
    // rule 2: T with n-1 nodes against T planted (n nodes)
    if(n>=2){
      double best=1e300; int arg=-1; long below=0, eq=0;
      for(int t:F.by[n-1]){ int up=F.make({t}); double r=(n-1)*L[up]/L[t];
        if((n-1)*L[up]<L[t]) below++; if(r<=best*(1+1e-12)){ if(r<best*(1-1e-12)) eq=0; best=r; arg=t; eq++; } }
      printf("   rule 2, T of %d nodes: below %ld  least n*L(up)/L = %.6f at %s (%ld trees)\n",n-1,below,best,F.str(arg).c_str(),eq);
    }
    // rule 1: T v S with n nodes
    if(n>=3){
      double best=1e300; int A=-1,B=-1; long below=0,pairs=0,eq=0; double best2=1e300; int A2=-1,B2=-1;
      for(int a=2;a<=(n+1)/2;a++){ int b=n+1-a;
        for(size_t i=0;i<F.by[a].size();i++) for(size_t j=(a==b?i:0);j<F.by[b].size();j++){
          int x=F.by[a][i], y=F.by[b][j];
          std::vector<int> c=F.ch[x]; c.insert(c.end(),F.ch[y].begin(),F.ch[y].end()); int t=F.make(c);
          pairs++; double p=L[x]*L[y], r=L[t]/p; if(L[t]<p) below++;
          if(r<1+1e-12) eq++;
          if(r<best){best=r;A=x;B=y;}
          // least ratio where neither side is a star on its middle (those pairs have a written proof)
          auto star=[&](int s){ for(int q:F.ch[s]) if(q!=0) return false; return true; };
          if(!star(x)&&!star(y)&&r<best2){best2=r;A2=x;B2=y;}
        } }
      printf("   rule 1, glued %d nodes: pairs %ld below %ld  least %.6f at %s + %s (equal: %ld)\n",n,pairs,below,best,F.str(A).c_str(),F.str(B).c_str(),eq);
      if(A2>=0) printf("      neither side a middle star: least %.6f at %s + %s\n",best2,F.str(A2).c_str(),F.str(B2).c_str());
    }
    fflush(stdout);
  }
}
