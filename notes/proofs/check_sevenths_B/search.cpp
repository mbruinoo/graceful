// Search only. Input lines: n target pin p1 ... p_{n-1}  (node 0 is the root, p_i < i is the parent of i).
// Bipartite numbering: the root's colour gets 0..a-1; pin=1 keeps the root at 0. Prints "OK f0..f_{n-1}" or "FAIL best".
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <cstdlib>
int main(int argc,char**argv){
  std::mt19937 g(12345); long tries = argc>1 ? atol(argv[1]) : 3000;
  int n,target,pin;
  while(scanf("%d %d %d",&n,&target,&pin)==3){
    std::vector<int> par(n,-1),col(n,0),f(n),cnt(n+1),C[2];
    std::vector<std::vector<int>> nb(n);
    for(int i=1;i<n;i++){if(scanf("%d",&par[i])!=1)return 1;col[i]=1-col[par[i]];nb[i].push_back(par[i]);nb[par[i]].push_back(i);}
    for(int i=0;i<n;i++) C[col[i]].push_back(i);
    int a=C[0].size(),best=0; bool ok=false;
    for(long r=0;r<tries && !ok;r++){
      std::vector<int> v0(a),v1(n-a); for(int i=0;i<a;i++)v0[i]=i; for(int i=0;i<n-a;i++)v1[i]=a+i;
      std::shuffle(v0.begin()+(pin?1:0),v0.end(),g); std::shuffle(v1.begin(),v1.end(),g);
      for(int i=0;i<a;i++)f[C[0][i]]=v0[i]; for(int i=0;i<n-a;i++)f[C[1][i]]=v1[i];
      std::fill(cnt.begin(),cnt.end(),0); int size=0;
      auto add=[&](int d){if(cnt[d]++==0)size++;}; auto del=[&](int d){if(--cnt[d]==0)size--;};
      for(int i=1;i<n;i++)add(abs(f[i]-f[par[i]]));
      long steps=200L*n+2000;
      for(long s=0;s<steps && size<target;s++){
        int c=g()&1; int m=C[c].size(); int lo=(c==0&&pin)?1:0; if(m-lo<2) continue;
        int u=C[c][lo+g()%(m-lo)],v=C[c][lo+g()%(m-lo)]; if(u==v) continue;
        int old=size;
        auto app=[&](int x,int y){ // swap f[x], f[y]
          for(int w:nb[x])del(abs(f[x]-f[w])); for(int w:nb[y])del(abs(f[y]-f[w]));
          std::swap(f[x],f[y]);
          for(int w:nb[x])add(abs(f[x]-f[w])); for(int w:nb[y])add(abs(f[y]-f[w]));};
        app(u,v);   // same colour, so never adjacent
        if(size<old && g()%1000) app(u,v);
      }
      best=std::max(best,size);
      if(size>=target){ok=true; printf("OK"); for(int i=0;i<n;i++)printf(" %d",f[i]); printf("\n");}
    }
    if(!ok)printf("FAIL %d\n",best);
    fflush(stdout);
  }
}
