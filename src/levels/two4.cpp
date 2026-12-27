// Exact: diameter-4 trees = centre (spare leaves c) with branches of a1>=a2>=.. leaves. For which (tree, leaf y) is there NO two-level labelling
// (LV=2) / <=3 level labelling from which y comes off alone?  ./two4 N LV K : all trees on N nodes with K branches (each >=1 leaf), c >= 0.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <vector>
using namespace std; int n,LV,K,s,L0[12],R[12],x[12],h[12],at[40],p[40]; bool uL[40],uD[40]; unsigned got; int full; long cnt;
void done(){ cnt++; int lo=99,hi=-99,o[40],H; for(int i=0;i<s;i++) lo=min(lo,h[i]),hi=max(hi,h[i]); for(int q=0;q<n;q++) if(at[q]>=0) H=h[at[q]]+(q>x[at[q]]?1:-1),lo=min(lo,H),hi=max(hi,H); if(hi-lo>=LV) return; 
  for(int y=0;y<n;y++) if(at[y]>=0&&!(got>>at[y]&1)){ int d=abs(y-x[at[y]]); bool ok=true; for(int e=1;e<n&&ok;e++) if(e!=d){ bool c=p[e]<y&&p[e]+e>y; if(c!=(e>d)) ok=false; } if(ok) got|=1u<<at[y]; } }
bool lv(int d){ while(d&&uD[d]) d--; if(!d){ done(); return got==(unsigned)full; } for(int i=0;i<s;i++) if(R[i]) for(int g=-1;g<2;g+=2){ int q=x[i]+g*d; if(q<0||q>=n||uL[q]) continue; int hh=h[i]+g,lo=hh,hi=hh; for(int j=0;j<s;j++) lo=min(lo,h[j]),hi=max(hi,h[j]); if(hi-lo>=LV) continue; uL[q]=1; at[q]=i; R[i]--; p[d]=min(q,x[i]); bool r=lv(d-1); R[i]++; at[q]=-1; uL[q]=0; if(r) return true; } return false; }
bool in(int i){ if(i==s) return lv(n-1); for(int q=0;q<n;q++) if(!uL[q]){ if(i>1&&L0[i]==L0[i-1]&&q<x[i-1]) continue; int d=0; h[0]=0; if(i){ d=abs(q-x[0]); if(uD[d]) continue; h[i]=q>x[0]?1:-1; int lo=0,hi=0; for(int j=1;j<=i;j++) lo=min(lo,h[j]),hi=max(hi,h[j]); if(hi-lo>=LV) continue; uD[d]=1; p[d]=min(q,x[0]); } else if(2*q>n-1) break; x[i]=q; uL[q]=1; bool r=in(i+1); uL[q]=0; if(i) uD[d]=0; if(r) return true; } return false; }
int main(int c,char**v){ n=atoi(v[1]); LV=atoi(v[2]); K=atoi(v[3]); s=K+1; int trees=0,bad=0; memset(at,-1,sizeof at); auto gen=[&](auto&&self,int i,int r,int mx)->void{ if(i>K){ L0[0]=r; for(int j=0;j<s;j++) R[j]=L0[j]; full=0; for(int j=0;j<s;j++) if(L0[j]) full|=1<<j; got=0; cnt=0; trees++; in(0); 
      // equal branches are symmetric
      for(int j=1;j<=K;j++) for(int k=1;k<=K;k++) if(L0[j]==L0[k]&&got>>j&1) got|=1u<<k; if((int)got!=full){ bad++; printf("  n=%d centre %d leaves, branches",n,r); for(int j=1;j<=K;j++) printf(" %d",L0[j]); printf("  no %d-level labelling for a leaf on:",LV); for(int j=0;j<s;j++) if(full&~got&(1<<j)&&(j<2||L0[j]!=L0[j-1])) { if(j) printf(" branch(%d)",L0[j]); else printf(" centre"); } printf("  [%ld labellings]\n",cnt); fflush(stdout);} return; } for(int a=1;a<=min(mx,r-(K-i));a++){ L0[i]=a; self(self,i+1,r-a,a); } };
  gen(gen,1,n-s,n); printf("n=%d levels<=%d branches %d: trees %d, with a leaf not served %d\n",n,LV,K,trees,bad); }
