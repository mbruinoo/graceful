// referee A: tabu search for alpha-labellings in places (forest allowed). stdin: requests; stdout: places or FAIL
#include <bits/stdc++.h>
using namespace std;
int main(){
  int n,m,nf; mt19937 rng(12345);
  while(cin>>n>>m>>nf){
    vector<int>col(n),fix(n,-1); for(int&c:col)cin>>c;
    vector<pair<int,int>>E(m); vector<vector<int>>adj(n); for(auto&e:E){cin>>e.first>>e.second;adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
    for(int k=0;k<nf;k++){int v,p;cin>>v>>p;fix[v]=p;}
    vector<int>cls[2];for(int v=0;v<n;v++)cls[col[v]].push_back(v);
    bool ok=true; for(int v=0;v<n;v++) if(fix[v]>=0 && fix[v]>=(int)cls[col[v]].size()) ok=false;
    vector<int>pl(n),cnt(2*n+2),tabu(n*n,0); bool found=false; auto t0=chrono::steady_clock::now();
    while(ok&&!found){
      if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>(n<=16?0.15:n<=30?0.6:n<=48?3:8))break;
      for(int c=0;c<2;c++){int k=cls[c].size();vector<char>used(k,0);for(int v:cls[c])if(fix[v]>=0){if(used[fix[v]])ok=false;used[fix[v]]=1;}
        vector<int>fr;for(int i=0;i<k;i++)if(!used[i])fr.push_back(i);shuffle(fr.begin(),fr.end(),rng);int j=0;for(int v:cls[c])pl[v]=fix[v]>=0?fix[v]:fr[j++];}
      if(!ok)break;
      fill(cnt.begin(),cnt.end(),0);fill(tabu.begin(),tabu.end(),0);
      vector<int>wt(2*n+2,1); // weights (breakout)
      auto bad=[&](int s,int c){ return (s>=m)? c : max(0,c-1);};
      int cost=0;for(auto&e:E){int s=pl[e.first]+pl[e.second];cost-=bad(s,cnt[s]);cnt[s]++;cost+=bad(s,cnt[s]);}
      int best=cost,since=0;
      for(int it=0;it<400000&&cost>0;it++){
        // pick conflicting nodes
        vector<int>confl;for(auto&e:E){int s=pl[e.first]+pl[e.second];if(bad(s,cnt[s])){if(fix[e.first]<0)confl.push_back(e.first);if(fix[e.second]<0)confl.push_back(e.second);}}
        if(confl.empty()){break;}
        int bd=INT_MAX,bu=-1,bv=-1,nb=0;
        int tries=min((int)confl.size(),6);
        for(int t=0;t<tries;t++){int u=confl[rng()%confl.size()];
          for(int v:cls[col[u]]){if(v==u||fix[v]>=0)continue;
            int a=pl[u],b=pl[v];int d=0;int ch[64][2];int nc=0;
            auto mv=[&](int s,int delta){int before=bad(s,cnt[s])*wt[s];cnt[s]+=delta;d+=bad(s,cnt[s])*wt[s]-before;ch[nc][0]=s;ch[nc][1]=delta;nc++;};
            for(int w:adj[u]){mv(a+pl[w],-1);mv(b+pl[w],1);}
            for(int w:adj[v]){mv(b+pl[w],-1);mv(a+pl[w],1);}
            for(int k=nc-1;k>=0;k--)cnt[ch[k][0]]-=ch[k][1];
            if(tabu[u*n+v]>it && d>=0)continue;
            if(d<bd){bd=d;bu=u;bv=v;nb=1;}else if(d==bd&&rng()%(++nb)==0){bu=u;bv=v;}
          }
        }
        if(bu<0)continue;
        if(bd>=0){for(int s=0;s<=2*n;s++)if(bad(s,cnt[s]))wt[s]++;}
        int a=pl[bu],b=pl[bv];
        auto ap=[&](int s,int delta){cost-=bad(s,cnt[s]);cnt[s]+=delta;cost+=bad(s,cnt[s]);};
        for(int w:adj[bu])ap(a+pl[w],-1);for(int w:adj[bv])ap(b+pl[w],-1);
        pl[bu]=b;pl[bv]=a;
        for(int w:adj[bu])ap(pl[bu]+pl[w],1);for(int w:adj[bv])ap(pl[bv]+pl[w],1);
        tabu[bu*n+bv]=tabu[bv*n+bu]=it+5+rng()%10;
        if(cost<best){best=cost;since=0;}else if(++since>(n<=30?3000:60000))break;
      }
      if(cost==0)found=true;
    }
    if(!found)puts("FAIL");else{for(int v=0;v<n;v++)printf("%d ",pl[v]);puts("");}
    fflush(stdout);
  }
}
