// local search for places: bijective on each colour, edge sums distinct in 0..ne-1 (ne = number of edges)
#include <cstdint>
#include <vector>
#include <random>
#include <algorithm>
extern "C" int label(int n,const int*col,int ne,const int*ea,const int*eb,const uint64_t*allow,int*out,long maxit,unsigned seed){
  std::mt19937 R(seed);
  std::vector<std::vector<int>> nb(n); for(int e=0;e<ne;e++){nb[ea[e]].push_back(eb[e]);nb[eb[e]].push_back(ea[e]);}
  int sz[2]={0,0}; for(int u=0;u<n;u++)sz[col[u]]++;
  if(sz[0]>64||sz[1]>64) return 0;
  std::vector<int> P(n,-1), at[2]; at[0].assign(sz[0],-1); at[1].assign(sz[1],-1);
  std::vector<int> order(n); for(int i=0;i<n;i++)order[i]=i;
  std::sort(order.begin(),order.end(),[&](int a,int b){return __builtin_popcountll(allow[a])<__builtin_popcountll(allow[b]);});
  for(int u:order){ int c=col[u]; std::vector<int>f; for(int p=0;p<sz[c];p++) if(at[c][p]<0 && (allow[u]>>p&1)) f.push_back(p);
    if(f.empty()) return 0; int p=f[R()%f.size()]; P[u]=p; at[c][p]=u; }
  int M=sz[0]+sz[1]; std::vector<int> cnt(M,0), W(M,1);
  int miss=0;
  for(int e=0;e<ne;e++) cnt[P[ea[e]]+P[eb[e]]]++;
  for(int s=0;s<ne;s++) if(!cnt[s]) miss++;
  std::vector<int> tabu(n,0);
  auto val=[&](int s){ return s<ne?W[s]:0; };
  auto move=[&](int u,int p)->long{ // put u on place p, swapping with occupant; returns change of weighted cost
    int c=col[u], v=at[c][p], q=P[u]; long d=0;
    auto rem=[&](int s){ if(--cnt[s]==0){ d+=val(s); if(s<ne) miss++; } };
    auto ad=[&](int s){ if(cnt[s]++==0){ d-=val(s); if(s<ne) miss--; } };
    for(int x:nb[u]) rem(q+P[x]);
    if(v>=0) for(int x:nb[v]) rem(p+P[x]);
    P[u]=p; P[v]=q; at[c][p]=u; at[c][q]=v;
    for(int x:nb[u]) ad(p+P[x]);
    for(int x:nb[v]) ad(q+P[x]);
    return d;
  };
  for(long it=1;it<=maxit;it++){
    if(!miss){ for(int i=0;i<n;i++)out[i]=P[i]; return 1; }
    long best=1L<<60; int bu=-1,bp=-1,nbest=0;
    // moves that could make a missing sum: a random few missing sums
    std::vector<int> ms; for(int s=0;s<ne;s++) if(!cnt[s]) ms.push_back(s);
    for(int t=0;t<3;t++){
      int s=ms[R()%ms.size()];
      for(int e=0;e<ne;e++){
        for(int side=0;side<2;side++){
          int u=side?ea[e]:eb[e], x=side?eb[e]:ea[e]; int p=s-P[x]; int c=col[u];
          if(p<0||p>=sz[c]||p==P[u]) continue; int v=at[c][p];
          if(!(allow[u]>>p&1) || !(allow[v]>>P[u]&1)) continue;
          if(tabu[u]>it || tabu[v]>it) { if(R()%8) continue; }
          int q=P[u]; long d=move(u,p); move(u,q);
          if(d<best){best=d;bu=u;bp=p;nbest=1;} else if(d==best && R()%(++nbest)==0){bu=u;bp=p;}
        }
      }
    }
    if(bu<0 || R()%200==0){ int u=R()%n, c=col[u]; int p=R()%sz[c]; int v=at[c][p]; if(v!=u && (allow[u]>>p&1) && (allow[v]>>P[u]&1)) move(u,p); continue; }
    if(best>=0) for(int s:ms) W[s]++;
    int v=at[col[bu]][bp]; tabu[bu]=it+3+R()%5; tabu[v]=it+3+R()%5;
    move(bu,bp);
    if(it%20000==0) for(int s=0;s<M;s++) W[s]=1+W[s]/4;
  }
  return 0;
}
