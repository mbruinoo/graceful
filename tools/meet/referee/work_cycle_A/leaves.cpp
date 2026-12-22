// Two checks against EVERY graceful line on n slots (own code, referee cycle_A):  leaves n
// (1) fewest leaves of a tree having a line with longest cycle <= k  (compare with the LP bound: leaves >= 2 + overflow)
// (2) the balance inequality of cycle_A.md section 2: missing + sum of positive e_j <= 3H(deg0-1)+3H(degN-1)+excess
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <vector>
using namespace std; int N,a[40],ml[40]; long long lines=0,bad=0; double worst=-9;
void leaf(){ lines++; vector<int> ad[40]; int dg[40]={0}; for(int d=1;d<=N;d++){ad[a[d]].push_back(a[d]+d);ad[a[d]+d].push_back(a[d]);dg[a[d]]++;dg[a[d]+d]++;}
  int p[40],st[40],s=1; st[0]=0;p[0]=-1; while(s){int x=st[--s];for(int y:ad[x])if(y!=p[x]){p[y]=x;st[s++]=y;}}
  int mx=0; for(int c=1;c<=N;c++){int x=c,q=0;do{x=abs(x-p[x]);q++;}while(x!=c);mx=max(mx,q);} int lv=0; for(int i=0;i<=N;i++)lv+=dg[i]==1; ml[mx]=min(ml[mx],lv);
  int J=(N-1)/2; auto H=[](int m){double h=0;for(int i=1;i<=m;i++)h+=1./i;return h;}; double lhs=0,C=3*H(dg[0]-1)+3*H(dg[N]-1); int lo[40]={0},hi[40]={0};
  for(int j=0;j<=J;j++){int x=a[N-j],y=j-x; lo[x]++;hi[y]++; if(j){double e=(x?1./x:0)+(y?1./y:0)-4./j; if(e>0)lhs+=e;}}
  for(int i=0;i<=N;i++)if(i)C+=max(0,dg[i]-2);
  for(int i=1;i<=J;i++){lhs+=double(max(2,dg[i])-lo[i])/i+double(max(2,dg[N-i])-hi[i])/i;}
  worst=max(worst,lhs-C); if(lhs>C+1e-9)bad++; }
void rec(int d,int*uf){ if(!d){leaf();return;} int sv[40]; memcpy(sv,uf,sizeof sv); for(int i=0;i+d<=N;i++){int x=uf[i],y=uf[i+d];if(x==y)continue;for(int j=0;j<=N;j++)if(uf[j]==y)uf[j]=x;a[d]=i;rec(d-1,uf);memcpy(uf,sv,sizeof sv);} }
int main(int c,char**v){N=atoi(v[1])-1;for(int&x:ml)x=99;int uf[40];for(int i=0;i<40;i++)uf[i]=i;rec(N,uf);
 printf("n=%d lines=%lld balance violated=%lld (largest left minus right %.3f)  fewest leaves with longest cycle <=k:",N+1,lines,bad,worst);int m=99;for(int k=1;k<=N;k++){m=min(m,ml[k]);printf(" %d:%d",k,m);}puts("");}
