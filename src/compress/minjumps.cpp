// minjumps.cpp: least number of jumps over the graceful labellings of one tree (exact backtracking, node budget).
//   g++ -O2 -o minjumps minjumps.cpp ; stdin: one tree per line "n lower_bound u0 v0 u1 v1 ..." ; stdout: "n lb j status"
// jump = the left end of the edge of length l differs from that of length l+1 by something other than 0 or +1.
// Lengths are placed longest first; j = 0, 2, 3, ... from the lower bound (exactly one jump is impossible).
#include <bits/stdc++.h>
using namespace std;
int n,N;vector<int>g[64];int lab[64],at[64];uint64_t sub[64][64];long long nodes,LIM=30000000;bool out_;
static uint64_t mix(uint64_t x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
uint64_t H(int v,int p){uint64_t&h=sub[v][p];if(h)return h;uint64_t s=1;for(int w:g[v])if(w!=p)s+=mix(H(w,v));return h=mix(s);}
bool clean(int v,int p){if(lab[v]>=0)return false;for(int w:g[v])if(w!=p&&!clean(w,v))return false;return true;}
vector<char>used[64];
bool go(int l,int prev,int budget);
bool place(int u,int v,int x,int y,int l,int a,int budget){ // edge uv gets labels x,y
  int ou=lab[u],ov=lab[v];lab[u]=x;lab[v]=y;at[x]=u;at[y]=v;used[u][v]=used[v][u]=1;
  bool r=go(l-1,a,budget);
  used[u][v]=used[v][u]=0;lab[u]=ou;lab[v]=ov;if(ou<0)at[x]=-1;if(ov<0)at[y]=-1;return r;}
bool tryat(int l,int a,int budget){
  int x=a,y=a+l,u=at[x],v=at[y];
  if(u>=0&&v>=0){for(int w:g[u])if(w==v)return !used[u][v]&&place(u,v,x,y,l,a,budget);return false;}
  if(u>=0||v>=0){int s=u>=0?u:v,other=u>=0?y:x;vector<uint64_t>seen;
    for(int w:g[s])if(lab[w]<0){ if(clean(w,s)){uint64_t h=H(w,s);if(find(seen.begin(),seen.end(),h)!=seen.end())continue;seen.push_back(h);}
      if(place(s,w,lab[s],other,l,a,budget))return true;}
    return false;}
  for(int p=0;p<n;p++)if(lab[p]<0)for(int q:g[p])if(lab[q]<0){if(place(p,q,x,y,l,a,budget))return true;if(out_)return false;}
  return false;}
bool go(int l,int prev,int budget){
  if(l==0)return true;
  if(++nodes>LIM){out_=true;return false;}
  int m=N-l;
  for(int a=prev;a<=prev+1&&a<=m;a++){if(tryat(l,a,budget))return true;if(out_)return false;}
  if(budget>0)for(int a=0;a<=m;a++)if(a!=prev&&a!=prev+1){if(tryat(l,a,budget-1))return true;if(out_)return false;}
  return false;}
int main(int argc,char**argv){
  if(argc>1)LIM=atoll(argv[1]);
  int lb;
  while(cin>>n>>lb){N=n-1;for(int i=0;i<n;i++){g[i].clear();used[i].assign(n,0);lab[i]=at[i]=-1;}
    for(int i=0;i<N;i++){int u,v;cin>>u>>v;g[u].push_back(v);g[v].push_back(u);} memset(sub,0,sizeof sub);
    // order neighbours: larger branches first
    int res=-1;bool gaveup=false;
    for(int j=lb;j<=N;j++){if(j==1)continue;nodes=0;out_=false;bool ok=false;
      for(int u=0;u<n&&!ok&&!out_;u++)for(int v:g[u]){if(place(u,v,0,N,N,0,j)){ok=true;break;}if(out_)break;}
      if(ok){res=j;break;} if(out_)gaveup=true;}
    printf("%d %d %d %s\n",n,lb,res,gaveup?"upper":"exact");fflush(stdout);}
}
