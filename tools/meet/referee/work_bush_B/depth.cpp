// Depth law on every throat line of every tree: every way to lay lengths n-1..1 over one gap without a cycle.  usage: depth N
// Second count: the same without asking for a tree (the argument never uses it).
#include <cstdio>
#include <cstdlib>
#include <numeric>
int n,g;long cnt[2],bad;int uf[40][40],deg[40];
void go(int l,bool tree){if(!l){long s=0;for(int i=0;i<n;i++)s+=(2-deg[i])*(i<g?g-i:i-g+1);int D=2*g-n;cnt[!tree]++;if(2*s!=n+2+D*D)bad++;return;}
 for(int i=(g-l>0?g-l:0);i<g&&i+l<n;i++){int a=uf[l][i],b=uf[l][i+l];if(a==b&&0)continue;deg[i]++;deg[i+l]++;for(int k=0;k<n;k++)uf[l-1][k]=uf[l][k]==b?a:uf[l][k];go(l-1,tree&&a!=b);deg[i]--;deg[i+l]--;}}
int main(int c,char**v){int N=atoi(v[1]);for(n=1;n<=N;n++){cnt[0]=cnt[1]=bad=0;for(g=1;g<=(n>1?n-1:1);g++){std::iota(uf[n-1],uf[n-1]+n,0);go(n-1,true);}printf("n=%d tree lines %ld, lines with a cycle %ld, wrong %ld\n",n,cnt[0],cnt[1],bad);fflush(stdout);}}
