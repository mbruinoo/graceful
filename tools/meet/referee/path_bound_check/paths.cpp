// Own count of graceful paths: arcs placed longest first, degree <= 2, no cycle.
// Also the largest number of paths formed by the j longest arcs, over complete graceful paths.
#include <cstdio>
#include <cmath>
#include <cstdlib>
int n, deg[64], par[64], nx[64], comps[64], mxc[64], bad; long long cnt;
int find(int a){ while(par[a]!=a) a=par[a]; return a; }
void rec(int j,int c){
  if(j==n-1){ cnt++; for(int i=0;i<=j;i++) if(comps[i]>mxc[i]) mxc[i]=comps[i]; return; }
  int L=n-1-j;
  for(int x=0;x+L<n;x++){ int y=x+L; if(deg[x]>1||deg[y]>1) continue;
    int a=find(x),b=find(y); if(a==b) continue;
    int nc=c+1-(deg[x]>0)-(deg[y]>0);
    deg[x]++;deg[y]++;par[a]=b; comps[j+1]=nc; rec(j+1,nc); par[a]=a;deg[x]--;deg[y]--; }
}
int main(int c,char**v){ int N=atoi(v[1]);
  for(n=1;n<=N;n++){ cnt=0; for(int i=0;i<n;i++){par[i]=i;deg[i]=0;mxc[i]=0;} rec(0,0);
    for(int j=0;j<n;j++) if(mxc[j]>(int)floor(sqrt((double)j)+1e-9)) bad++;
    printf("%d %lld\n",n,(n==1)?1:2*cnt); fflush(stdout); }
  fprintf(stderr,"paths-of-long-arcs violations: %d\n",bad); }
