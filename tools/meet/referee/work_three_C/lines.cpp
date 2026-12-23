// lines N : every alpha-labelled tree on 2..N nodes, once each as a labelled picture. Pick for each sum s=0..n-2 one
// arc (place s-j of the right side j), no cycles. Tests the end lemma on both sides, every k.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
using namespace std;
int n,f,g; int ai[32],aj[32]; int comp[32]; long total,tested,bad,degen; map<int,long> byk; bool dump;
int dg[2][32];
void leaf(){ total++;
  if(dump){ printf("%d %d",n,f); for(int s=0;s<n-1;s++)printf(" %d",ai[s]); puts(""); }
  for(int i=0;i<n;i++)dg[0][i]=dg[1][i]=0;
  for(int s=0;s<n-1;s++){dg[0][ai[s]]++;dg[1][aj[s]]++;}
  for(int side=0;side<2;side++){ int F=side?g:f; int*A=side?aj:ai;int*B=side?ai:aj;
    int k=0; while(k<F&&dg[side][k]==1)k++;
    if(k==F){degen++; }               // no place k on this side: the statement as printed asks for one
    for(int kk=0;kk<=k&&kk<F;kk++){ tested++; byk[kk]++;
      for(int s=0;s<=kk;s++) if(s>n-2||A[s]!=s||B[s]!=0){bad++;break;} } } }
void rec(int s){ if(s==n-1){leaf();return;}
  for(int i=max(0,s-g+1);i<=min(f-1,s);i++){int j=s-i;int a=comp[i],b=comp[f+j]; if(a==b)continue;
    int sv[32]; for(int x=0;x<n;x++)sv[x]=comp[x];
    for(int x=0;x<n;x++)if(comp[x]==b)comp[x]=a;
    ai[s]=i;aj[s]=j;rec(s+1);
    for(int x=0;x<n;x++)comp[x]=sv[x]; } }
int main(int c,char**v){int N=atoi(v[1]);dump=c>2;
 for(n=2;n<=N;n++){total=tested=bad=degen=0;byk.clear();
  for(f=1;f<n;f++){g=n-f;for(int x=0;x<n;x++)comp[x]=x;rec(0);}
  if(!dump){printf("n %d labellings %ld tested(side,k) %ld bad %ld sides-all-leaves %ld | tests with k>=2:",n,total,tested,bad,degen);
   long t=0;for(auto&p:byk)if(p.first>=2)t+=p.second;printf(" %ld\n",t);fflush(stdout);} } }
