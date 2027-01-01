// Every way to place the j longest arcs with no row and no column used 3 times (cycles allowed).
// Arc number k (from 1): row x in 0..k-1, column k-1-x.
#include <cstdio>
#include <cmath>
#include <cstdlib>
int J, R[64], C[64];
long long states[64], badCount[64], badIneq[64], badP[64]; int mx[64], mxB[64];
void rec(int j){
  int s=0,u=0,B=0,free_=0;
  for(int x=0;x<=j;x++){ s+=R[x]==2; u+=C[x]==2; B+=(R[x]==2&&C[j-x]==2); free_+=(R[x]<2&&C[j-x]<2); }
  int p=j-s-u; states[j]++;
  if(free_!=1+p+B) badCount[j]++;
  if(p*p+2*p*B+2*B*B+2*B>j) badIneq[j]++;
  if(p<0) badP[j]++;
  if(free_>mx[j]) mx[j]=free_;
  if(B>mxB[j]) mxB[j]=B;
  if(j==J) return;
  for(int x=0;x<=j;x++) if(R[x]<2&&C[j-x]<2){ R[x]++;C[j-x]++; rec(j+1); R[x]--;C[j-x]--; }
}
int main(int c,char**v){ J=atoi(v[1]); rec(0); int bad=0;
  for(int j=0;j<=J;j++){ int f=(int)floor(sqrt((double)j)+1e-9);
    printf("j=%2d states=%lld maxchoices=%d 1+floor(sqrt j)=%d maxB=%d bad(count,ineq,p)=%lld,%lld,%lld\n",j,states[j],mx[j],1+f,mxB[j],badCount[j],badIneq[j],badP[j]);
    bad+=badCount[j]||badIneq[j]||badP[j]||mx[j]>1+f; }
  puts(bad?"STATES FAIL":"STATES OK"); }
