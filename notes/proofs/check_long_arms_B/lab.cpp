// Piece labeller (reader B): alpha-labelling of a tree with some places fixed.
// Weighted min-conflicts search. stdin, repeated: n m(pins) / colours / n-1 edges / pins (node place)
// (a forest may be given: the sums wanted are 0..edges-1)
// stdout: n places, or "FAIL". Nothing here is trusted: the caller re-tests from the definition.
#include <bits/stdc++.h>
using namespace std;
int main(){
  std::mt19937 g(12345);
  int n,ne,m,BR;
  while(cin>>n>>ne>>m>>BR){
    vector<int> col(n),pin(n,-1),pl(n); for(auto&c:col)cin>>c;
    vector<vector<int>> a(n); for(int i=0;i<ne;i++){int u,v;cin>>u>>v;a[u].push_back(v);a[v].push_back(u);}
    for(int i=0;i<m;i++){int v,p;cin>>v>>p;pin[v]=p;}
    vector<int> side[2]; for(int v=0;v<n;v++)side[col[v]].push_back(v);
    bool done=false; long budget=20000+1000L*n;
    for(int restart=0;restart<BR&&!done;restart++){
      for(int c=0;c<2;c++){ vector<char> used(side[c].size(),0); bool bad=false;
        for(int v:side[c])if(pin[v]>=0){ if(pin[v]>=(int)side[c].size()||used[pin[v]]){bad=true;break;} used[pin[v]]=1;}
        if(bad){restart=1000;break;}
        vector<int> fr; for(int i=0;i<(int)side[c].size();i++)if(!used[i])fr.push_back(i);
        // start: depth-first order gets increasing places on one colour, decreasing sums
        vector<int> ord,st={0},seen(n,0);seen[0]=1;
        fill(seen.begin(),seen.end(),0);
        for(int k0=0,root=g()%n;k0<n;k0++){ int r0=(root+k0)%n; if(seen[r0])continue; seen[r0]=1; st={r0};
        while(st.size()){int v=st.back();st.pop_back();ord.push_back(v);vector<int>nb=a[v];shuffle(nb.begin(),nb.end(),g);for(int w:nb)if(!seen[w]){seen[w]=1;st.push_back(w);}}}
        if(c==1&&restart%2==0) reverse(fr.begin(),fr.end());
        if(restart%4>=2) shuffle(fr.begin(),fr.end(),g);
        int k=0; for(int v:ord)if(col[v]==c){ if(pin[v]>=0)pl[v]=pin[v]; else pl[v]=fr[k++]; }
      }
      if(restart>=1000)break;
      vector<int> cnt(2*n,0),w(2*n,1); 
      for(int v=0;v<n;v++)for(int x:a[v])if(v<x)cnt[pl[v]+pl[x]]++;
      // cost = sum over sums s in [0,n-2] of w*(cnt-1)^2, outside the range w*cnt*4
      auto f=[&](int s,int c)->long{ if(s>ne-1) return (long)w[s]*c*4; return (long)w[s]*(c-1)*(c-1);};
      auto bad=[&](){ for(int s=0;s<=ne-1;s++)if(cnt[s]!=1)return true; return false;};
      vector<int> tabu(n,0);
      auto swapdelta=[&](int x,int y)->long{
        static vector<pair<int,int>> ch; ch.clear();
        for(int z:a[x]){ if(z==y)continue; ch.push_back({pl[x]+pl[z],-1}); ch.push_back({pl[y]+pl[z],1}); }
        for(int z:a[y]){ if(z==x)continue; ch.push_back({pl[y]+pl[z],-1}); ch.push_back({pl[x]+pl[z],1}); }
        sort(ch.begin(),ch.end()); long d=0;
        for(size_t i=0;i<ch.size();){ int s=ch[i].first,k=0; while(i<ch.size()&&ch[i].first==s){k+=ch[i].second;i++;} if(k) d+=f(s,cnt[s]+k)-f(s,cnt[s]); }
        return d;
      };
      auto doswap=[&](int x,int y){
        for(int z:a[x])if(z!=y){cnt[pl[x]+pl[z]]--;cnt[pl[y]+pl[z]]++;}
        for(int z:a[y])if(z!=x){cnt[pl[y]+pl[z]]--;cnt[pl[x]+pl[z]]++;}
        swap(pl[x],pl[y]);
      };
      for(long it=0;it<budget/(1);it++){
        if(!bad()){done=true;break;}
        // pick a node at a clashing or missing sum
        vector<int> cand;
        int v=-1;
        for(int tries=0;tries<30&&v<0;tries++){
          int x=g()%n; if(pin[x]>=0)continue;
          for(int z:a[x]){int s=pl[x]+pl[z]; if(s>ne-1||cnt[s]>1){v=x;break;}}
        }
        if(v<0){ do{v=g()%n;}while(pin[v]>=0 && g()%50); if(pin[v]>=0) continue; }
        long best=LONG_MAX; int bn=0,by=-1;
        for(int y:side[col[v]]){ if(y==v||pin[y]>=0||tabu[y]>it)continue; long d=swapdelta(v,y); if(d<best){best=d;bn=1;by=y;} else if(d==best&&g()%(++bn)==0)by=y; }
        if(by<0)continue;
        if(best<0||(best==0&&g()%2)){doswap(v,by);tabu[v]=it+g()%8;tabu[by]=it+g()%8;}
        else { for(int s=0;s<=ne-1;s++)if(cnt[s]!=1 && g()%4==0)w[s]++; if(g()%10==0){doswap(v,by);tabu[v]=it+5+g()%10;tabu[by]=it+5+g()%10;} }
      }
    }
    if(done){for(int v=0;v<n;v++)cout<<pl[v]<<' ';cout<<endl;} else cout<<"FAIL"<<endl;
  }
}
