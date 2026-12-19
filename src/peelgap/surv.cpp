// Survivors S1 (a line has an inner sorted gap), S2 (every dot served by an inner sorted gap in some line),
// S3 (one line serves every dot of degree >= 3). Input per line: n then parent of vertices 1..n-1 (par[i] < i).
// Usage: ./surv NODECAP < trees ; NODECAP = DFS node cap per tree (0 = exhaustive).
#include <bits/stdc++.h>
using namespace std;
int n; int par[40], deg[40]; int lab[40]; bool usedl[40]; unsigned long long usedd;
unsigned long long cov_in, branch, full; bool s1, s3; long long nodes, cap; bool stop;
void leaf(){
  static unsigned long long gm[42]; static int cnt[42];
  for(int g=0;g<=n;g++){gm[g]=0;cnt[g]=0;}
  for(int i=1;i<n;i++){int a=lab[i],b=lab[par[i]];int lo=min(a,b),hi=max(a,b);int d=hi-lo;for(int g=lo+1;g<=hi;g++){gm[g]|=1ULL<<d;cnt[g]++;}}
  unsigned long long any=0, inn=0; int ninner=0;
  for(int g=0;g<=n;g++){int k=cnt[g];unsigned long long top=0;for(int d=n-k;d<n;d++)top|=1ULL<<d; if(gm[g]!=top)continue;
    if(g>0&&g<n)ninner++;
    for(int v=0;v<n;v++){int sp=lab[v]+(lab[v]>=g);if(abs(sp-g)==n-k){any|=1ULL<<v;if(g>0&&g<n)inn|=1ULL<<v;}}}
  if(ninner)s1=true; cov_in|=inn; if((any&branch)==branch)s3=true;
  if(s1&&s3&&cov_in==full)stop=true;
}
void rec(int i){
  if(stop)return; if(cap&&nodes>cap){stop=true;return;} nodes++;
  if(i==n){leaf();return;}
  int p=lab[par[i]];
  for(int x=0;x<n;x++){ if(usedl[x])continue; int d=abs(x-p); if(usedd>>d&1)continue;
    usedl[x]=1;usedd|=1ULL<<d;lab[i]=x;rec(i+1);usedl[x]=0;usedd&=~(1ULL<<d); if(stop)return;}
}
int main(int argc,char**argv){cap=argc>1?atoll(argv[1]):0; 
  while(scanf("%d",&n)==1){for(int i=1;i<n;i++)scanf("%d",&par[i]);
    for(int i=0;i<n;i++)deg[i]=0;for(int i=1;i<n;i++){deg[i]++;deg[par[i]]++;}
    branch=0;for(int v=0;v<n;v++)if(deg[v]>=3)branch|=1ULL<<v; full=(1ULL<<n)-1;
    cov_in=0;s1=s3=false;stop=false;nodes=0;
    // root 0 gets every slot
    for(int x=0;x<n;x++){ if(stop)break; memset(usedl,0,sizeof usedl);usedd=0;usedl[x]=1;lab[0]=x;rec(1);}
    bool done=s1&&s3&&cov_in==full;
    printf("%s S1=%d S2=%d S3=%d nodes=%lld",done?"OK":"UNRESOLVED/FAIL",s1,cov_in==full,s3,nodes);
    printf(" par:");for(int i=1;i<n;i++)printf(" %d",par[i]);printf("\n");fflush(stdout);}
}
