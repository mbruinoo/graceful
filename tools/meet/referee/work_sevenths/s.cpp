// stdin: n z L  then n-1 edges. Bipartite numbering (one colour all low), z (if >=0) numbered 0, >=L distinct lengths.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;
int main(){
  int n,z,L; mt19937 r(12345);
  while(scanf("%d %d %d",&n,&z,&L)==3){
    vector<pair<int,int>>E(n-1); vector<vector<int>>g(n);
    for(int i=0;i<n-1;i++){auto&e=E[i];scanf("%d %d",&e.first,&e.second);g[e.first].push_back(i);g[e.second].push_back(i);}
    vector<int>c(n,-1),st{z<0?0:z}; c[st[0]]=0;
    while(!st.empty()){int v=st.back();st.pop_back();for(int i:g[v]){int w=E[i].first^E[i].second^v;if(c[w]<0){c[w]=c[v]^1;st.push_back(w);}}}
    vector<int>P[2];for(int v=0;v<n;v++)P[c[v]].push_back(v);
    int a=P[0].size(); vector<int>f(n),cnt(n),best; int bs=-1; bool ok=false;
    for(int rs=0;rs<4000&&!ok;rs++){
      for(int k=0;k<2;k++){shuffle(P[k].begin(),P[k].end(),r);}
      if(z>=0) swap(P[0][0],*find(P[0].begin(),P[0].end(),z));
      for(int i=0;i<a;i++)f[P[0][i]]=i; for(int i=0;i<n-a;i++)f[P[1][i]]=a+i;
      fill(cnt.begin(),cnt.end(),0);int d=0;
      auto len=[&](int i){return abs(f[E[i].first]-f[E[i].second]);};
      for(int i=0;i<n-1;i++) if(!cnt[len(i)]++)d++;
      vector<int>tabu(n,0);
      int iters=20000+400*n;
      for(int it=0;it<iters&&d<L;it++){
        int u=r()%n; int k=c[u]; if(u==z||P[k].size()<2)continue;
        int v=P[k][r()%P[k].size()]; if(v==u||v==z)continue;
        int od=d;
        auto rem=[&](int i){if(!--cnt[len(i)])d--;}; auto add=[&](int i){if(!cnt[len(i)]++)d++;};
        for(int i:g[u])rem(i); for(int i:g[v])rem(i);   // u,v same colour: no shared edge
        swap(f[u],f[v]);
        for(int i:g[u])add(i); for(int i:g[v])add(i);
        if(d<od && r()%1000){ for(int i:g[u])rem(i); for(int i:g[v])rem(i); swap(f[u],f[v]); for(int i:g[u])add(i); for(int i:g[v])add(i);}
      }
      if(d>bs){bs=d;best=f;}
      if(d>=L)ok=true;
    }
    printf("%d %d",ok,bs);for(int x:best)printf(" %d",x);printf("\n");fflush(stdout);
  }
}
