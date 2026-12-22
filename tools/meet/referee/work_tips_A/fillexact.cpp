// fillexact Mmax : for t = 0..3 and every (a,b) with 2a+3b <= Mmax: is there ANY filling of slots t+1..t+M by a legs of 2 and b legs of 3 with lengths 1..M?  Exact.
// Places the largest unused length first.  Every leg starts at slot 0 (q).  Lengths: first arc x from q, inner arcs |x-y|.
#include <cstdio>
#include <cstdlib>
int M,t,A,B; bool S[64],L[64]; int len2;
// state: legs are built one after another, first slots decreasing within a kind, to kill order.
bool go2(int a,int lastx){ // place legs of 2
  if(!a) return true;
  for(int x=lastx-1;x>t;x--) if(x<=M&&!S[x]&&!L[x]){ S[x]=L[x]=1;
    for(int y=t+1;y<=t+M;y++) if(!S[y]){int d=abs(x-y); if(L[d]) continue; S[y]=L[d]=1; if(go2(a-1,x)) return true; S[y]=L[d]=0;}
    S[x]=L[x]=0; }
  return false; }
bool go3(int b,int lastx){
  if(!b) return go2(A,M+1);
  for(int x=lastx-1;x>t;x--) if(!S[x]&&!L[x]){ S[x]=L[x]=1;
    for(int y=t+1;y<=t+M;y++) if(!S[y]){int d=abs(x-y); if(d>M||L[d]) continue; S[y]=L[d]=1;
      for(int z=t+1;z<=t+M;z++) if(!S[z]){int e=abs(y-z); if(L[e]) continue; S[z]=L[e]=1; if(go3(b-1,x)) return true; S[z]=L[e]=0;}
      S[y]=L[d]=0;}
    S[x]=L[x]=0; }
  return false; }
int main(int c,char**v){ int mm=atoi(v[1]); t=atoi(v[2]); printf("t=%d, no filling at all for (a,b):",t);
  int tot=0; for(M=2;M<=mm;M++) for(B=0;3*B<=M;B++) if((M-3*B)%2==0){ A=(M-3*B)/2; for(int i=0;i<64;i++)S[i]=L[i]=0; tot++; if(!go3(B,M+1)) printf(" (%d,%d)",A,B); fflush(stdout);} printf("  | cases %d\n",tot); }
