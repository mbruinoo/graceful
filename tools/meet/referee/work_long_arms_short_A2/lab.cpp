// Referee A2: own labeller for alpha-labellings in places. Edge sums are handed out in increasing order.
// stdin: n m(=n-1) k budget restarts seed; n colours; m edges; k lines "node place". stdout: places, or FAIL.
#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m,k,restarts; long budget; unsigned seed;
 while(cin>>n>>m>>k>>budget>>restarts>>seed){
  vector<int> col(n),eu(m),ev(m); int sz[2]={0,0}; for(int&c:col){cin>>c;sz[c]++;}
  vector<vector<int>> adj(n); for(int i=0;i<m;i++){cin>>eu[i]>>ev[i]; if(col[eu[i]])swap(eu[i],ev[i]); adj[eu[i]].push_back(ev[i]);adj[ev[i]].push_back(eu[i]);}
  vector<pair<int,int>> fix(k); for(auto&f:fix)cin>>f.first>>f.second;
  mt19937 R(seed); int noise=4,dir=1;
  auto KEY=[&](int a,int b){return int(100*dir*min(a,b)+R()%(100*noise));}; bool done=false; vector<int> res;
  for(int r=0;r<restarts&&!done;r++){
   vector<int> pl(n,-1),at[2]; at[0].assign(sz[0],-1);at[1].assign(sz[1],-1); vector<char> used(n,0); long left=budget<<min(6,r/40);
   noise=1+(r%4)*2; dir=(r%2)?-1:1; if(dir<0){} vector<int> tr; // trail: v>=0 node placed, ~s sum used
   auto put=[&](int v,int x)->bool{int c=col[v]; if(x<0||x>=sz[c]||at[c][x]>=0||pl[v]>=0)return false; pl[v]=x;at[c][x]=v;tr.push_back(v);
      for(int u:adj[v])if(pl[u]>=0){int s=x+pl[u]; if(s>n-2||used[s])return false; used[s]=1;tr.push_back(~s);} return true;};
   auto undo=[&](size_t to){while(tr.size()>to){int e=tr.back();tr.pop_back(); if(e>=0){at[col[e]][pl[e]]=-1;pl[e]=-1;} else used[~e]=0;}};
   bool ok=true; for(auto&f:fix){ if(pl[f.first]>=0){ok&=pl[f.first]==f.second;continue;} ok=ok&&put(f.first,f.second);} if(!ok)break;
   function<int(int)> rec=[&](int s)->int{ while(s<=n-2&&used[s])s++; if(s>n-2)return 1; if(--left<0)return -1;
     // every number that must still be coverable
     vector<array<int,5>> o; // key, u, x, v, y
     for(int i=0;i<m;i++){int u=eu[i],v=ev[i],a=pl[u],b=pl[v]; if(a>=0&&b>=0)continue;
       if(a>=0){int y=s-a; if(y>=0&&y<sz[1]&&at[1][y]<0)o.push_back({KEY(u,v),v,y,-1,0});}
       else if(b>=0){int x=s-b; if(x>=0&&x<sz[0]&&at[0][x]<0)o.push_back({KEY(u,v),u,x,-1,0});}
       else for(int x=max(0,s-sz[1]+1);x<sz[0]&&x<=s;x++) if(at[0][x]<0&&at[1][s-x]<0){ int frontier=0; for(int w:adj[u])frontier|=pl[w]>=0; for(int w:adj[v])frontier|=pl[w]>=0; o.push_back({KEY(u,v)+(frontier?0:3000),u,x,v,s-x});}
     }
     sort(o.begin(),o.end());
     for(auto&c:o){size_t t=tr.size(); if(put(c[1],c[2])&&(c[3]<0||put(c[3],c[4]))&&used[s]){int z=rec(s+1); if(z)return z;} undo(t);} return 0;};
   int z=rec(0); if(z==1){done=true;res=pl;} else if(z==0)break;
  }
  if(done){for(int x:res)printf("%d ",x);puts("");} else puts("FAIL"); fflush(stdout);
 }
}
