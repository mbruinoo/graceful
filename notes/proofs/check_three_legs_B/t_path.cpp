#include "path.h"
// exhaustive search, to see that the excepted pair is really excepted (it is not used in the proof)
static int N,H[2],P[64]; static char U[2][64],E[128];
static bool rec(int i){ if(i==N) return true; int c=i%2; for(int v=0;v<H[c];v++){ if(U[c][v]) continue; int t=P[i-1]+v; if(t>N-2||E[t]) continue;
  P[i]=v;U[c][v]=E[t]=1; bool r=rec(i+1); U[c][v]=E[t]=0; if(r) return true; } return false; }
static bool exists(int n,int s){ N=n;H[0]=(n+1)/2;H[1]=n/2; P[0]=s;U[0][s]=1; bool r=n==1||rec(1); U[0][s]=0; return r; }
int main(){
  long done=0,bad=0;
  for(int n=1;n<=600;n++) for(int s=0;2*s+1<=n;s++){ if(excepted(n,s)) continue; V p=path(n,s); done++; if(!pathok(p,s)||p[n-1]!=(n-1)/2-s) bad++; }
  printf("lemma: %ld pairs (n<=600) built and checked, %ld bad\n",done,bad);
  int w=0,m=0;
  for(int n=1;n<=18;n++) for(int s=0;2*s+1<=n;s++){ bool e=exists(n,s); if(e==excepted(n,s)) w++; if(excepted(n,s)) m++; }
  printf("search n<=18: %d disagreements with 'exists iff not excepted' (%d excepted pairs)\n",w,m);
  V q=path(20,3); std::swap(q[4],q[6]); printf("control (two places swapped) rejected: %s\n",pathok(q,3)?"NO":"yes");
  return (bad||w||pathok(q,3))?1:0;
}
