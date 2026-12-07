// Top blocks of k legs of length 3 at offset m, by dealing numbers m+3k, ..., m+1 from the top.
// Each number t either starts a new leg (label t) or moves the tip of a leg with 1 or 2 edges by +-t.
// Usage: tb3 m k            -> found/none/unresolved (+ the block: one line per leg, labels x1 x2 x3)
//        tb3 table M K      -> for m=1..M, k=1..K print status
// env ZLIMIT node limit (default 2e9). ZIG=1: only zigzag legs (up, down, up).
#include <bits/stdc++.h>
using namespace std;
int k,m,N; int cnt_[256], cur[256], lab[256][3]; bool used[4096]; long long nodes, LIMIT; bool ZIG=false; int started;
long long COUNTN=0; bool COUNT=false;
int rec(int t){
  if(t==m){ if(COUNT){COUNTN++; return 0;} return 1; } if(++nodes>LIMIT) return -1;
  // legs with 1 edge need 2 more numbers, with 2 edges need 1; remaining numbers t-m
  // start a new leg
  if(started<k && !used[t]){ int i=started++; cur[i]=t; lab[i][0]=t; cnt_[i]=1; used[t]=1;
    int r=rec(t-1); if(r==1) return 1; used[t]=0; started--; cnt_[i]=0; if(r<0) return -1; }
  for(int i=0;i<started;i++){ if(cnt_[i]==3) continue;
    for(int sg=0;sg<2;sg++){
      if(ZIG){ if(cnt_[i]==1 && sg==1) continue; if(cnt_[i]==2 && sg==0) continue; }
      int x = sg==0? cur[i]-t : cur[i]+t;
      if(x<=m||x>m+N||used[x]) continue;
      int old=cur[i]; cur[i]=x; used[x]=1; lab[i][cnt_[i]]=x; cnt_[i]++;
      int r=rec(t-1); if(r==1) return 1;
      cnt_[i]--; used[x]=0; cur[i]=old; if(r<0) return -1; } }
  return 0; }
int solve(){ N=3*k; started=0; memset(used,0,sizeof used); memset(cnt_,0,sizeof cnt_); nodes=0; return rec(m+N); }
int main(int argc,char**argv){ LIMIT=getenv("ZLIMIT")?atoll(getenv("ZLIMIT")):2000000000LL; if(getenv("ZIG")) ZIG=true; if(getenv("COUNT")) COUNT=true;
  if(string(argv[1])=="count"){ m=atoi(argv[2]); k=atoi(argv[3]); COUNT=true; int r=solve(); printf("m=%d k=%d blocks=%lld %s\n",m,k,COUNTN,r<0?"(incomplete)":""); return 0; }
  if(string(argv[1])=="table"){ int M=atoi(argv[2]),K=atoi(argv[3]);
    for(m=1;m<=M;m++){ printf("m=%d:",m); for(k=1;k<=K;k++){ int r=solve(); printf(" %d%s",k,r==1?"+":r==0?"-":"?"); fflush(stdout);} printf("\n"); } return 0; }
  m=atoi(argv[1]); k=atoi(argv[2]); int r=solve(); printf(r==1?"found\n":r==0?"none\n":"unresolved\n");
  if(r==1) for(int i=0;i<k;i++) printf("%d %d %d\n",lab[i][0],lab[i][1],lab[i][2]);
  fprintf(stderr,"nodes=%lld\n",nodes); }
