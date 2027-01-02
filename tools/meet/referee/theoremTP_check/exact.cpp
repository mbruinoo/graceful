// exact search: rest with n nodes, leaf piles of a leaves at node p and b at node q, node v must get 0.
// stdin, repeated: n  (n-1 edges)  p q a b v.  Backtracks over the labels of the rest; the leaves are then a matching
// of the free numbers with the free edge lengths. Complete search; prints 1 or 0 per instance.
#include <cstdio>
#include <vector>
#include <cstring>
#include <cstdlib>
using namespace std;
int n,p,q,a,b,v,N; vector<int> adj[32]; int ord[32],par[32],lab[32]; char un[256],ul[256];
int P0,P1;
bool match(int c0,int c1){ // take the free length with the fewest possible (number, pile) choices
  int best=-1,bn=99,cx[4],cw[4];
  for(int L=N;L>=1;L--){ if(ul[L]) continue; int k=0,x[4],w[4];
    int cand[4]={P0+L,P0-L,P1+L,P1-L};
    for(int i=0;i<4;i++){int y=cand[i]; int s=i/2; if(y<0||y>N||un[y]||(s?c1:c0)<=0) continue; x[k]=y;w[k]=s;k++;}
    if(k<bn){bn=k;best=L;memcpy(cx,x,sizeof x);memcpy(cw,w,sizeof w); if(k<=1) break;} }
  if(best<0) return true;
  for(int i=0;i<bn;i++){ int y=cx[i]; un[y]=1; ul[best]=1; bool r=match(c0-(cw[i]==0),c1-(cw[i]==1)); un[y]=0; ul[best]=0; if(r) return true; }
  return false; }
bool rec(int k){
  if(k==n){ P0=lab[p]; P1=lab[q]; return match(a,b); }
  int x=ord[k];
  for(int y=0;y<=N;y++){ if(un[y]) continue; int L=abs(y-lab[par[x]]); if(ul[L]) continue;
    lab[x]=y; un[y]=1; ul[L]=1; bool r=rec(k+1); un[y]=0; ul[L]=0; if(r) return true; }
  return false; }
int main(){
  while(scanf("%d",&n)==1){ for(int i=0;i<n;i++)adj[i].clear();
    for(int i=0;i<n-1;i++){int x,y;if(scanf("%d %d",&x,&y)!=2)return 1;adj[x].push_back(y);adj[y].push_back(x);}
    if(scanf("%d %d %d %d %d",&p,&q,&a,&b,&v)!=5)return 1; N=n-1+a+b;
    int h=0,t=1; ord[0]=v; par[v]=-1; while(h<t){int x=ord[h++]; for(int y:adj[x]) if(y!=par[x]){par[y]=x; ord[t++]=y;}}
    memset(un,0,sizeof un); memset(ul,0,sizeof ul); lab[v]=0; un[0]=1;
    printf("%d\n",rec(1)?1:0); fflush(stdout); }
}
