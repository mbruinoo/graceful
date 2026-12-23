// hub NMAX : every graceful labelling with v on 0 of v(a leaves)-u-h(b leaves). All h, all u, all b-subsets of the rest.
// Leaves of one node are interchangeable. Only the definition is used (edge lengths all different).
#include <cstdio>
#include <cstdlib>
int main(int c,char**v){int M=atoi(v[1]);
 for(int n=4;n<=M;n++){ printf("n=%d:",n);
  for(int a=0;a<=n-4;a++){int b=n-3-a,N=n-1;long cnt=0,pred=0;
   for(int h=1;h<=N;h++)for(int u=1;u<=N;u++)if(u!=h){
    unsigned free=((1u<<(N+1))-2)&~(1u<<h)&~(1u<<u);
    unsigned lim=1u<<(N+1);
    for(unsigned L=(1u<<b)-1;L<lim/2;){ unsigned X=L<<1; // subset of labels 1..N
      if((X&~free)==0){ unsigned len=1u<<u,z=1u<<abs(h-u);bool ok=!(len&z);len|=z;
        for(int s=1;s<=N&&ok;s++)if(free>>s&1){int l=(X>>s&1)?abs(h-s):s; if(len>>l&1)ok=false;len|=1u<<l;}
        if(ok){cnt++; if(h==1&&u==b+2&&X==(((1u<<b)-1)<<2))pred++;} }
      unsigned lo=L&-L,r=L+lo;L=(((r^L)>>2)/lo)|r; } }
   printf(" (%d,%d)%s%ld",a,b,b>a?"*":"",cnt); if(b>a&&(cnt!=1||pred!=1))printf(" BAD");}
  puts("");fflush(stdout);} }
