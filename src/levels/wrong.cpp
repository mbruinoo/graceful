// Exact: centre with branches b1 b2 b3 .. leaves and c bare leaves.  For each place of the leaf y: the least number of wrong nodes (nodes of the smaller
// end level, three levels at most) in a labelling from which y comes off alone; separately with y itself allowed / not allowed to be wrong,
// and with only leaves wrong.   ./wrong c b1 b2 b3 ..
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
using namespace std; int n,s,L0[12],R[12],x[12],h[12],at[48],p[48]; bool uL[48],uD[48]; int best[12][3]; long cnt;
void done(){ int H[48],lo=99,hi=-99; for(int i=0;i<s;i++) H[x[i]]=h[i]; for(int q=0;q<n;q++){ if(at[q]>=0) H[q]=h[at[q]]+(q>x[at[q]]?1:-1); lo=min(lo,H[q]); hi=max(hi,H[q]); } if(hi-lo>2) return; cnt++;
  for(int y=0;y<n;y++) if(at[y]>=0){ int d=abs(y-x[at[y]]); bool ok=true; for(int e=1;e<n&&ok;e++) if(e!=d&&(p[e]<y&&p[e]+e>y)!=(e>d)) ok=false; if(!ok) continue; int*b=best[at[y]]; if(hi-lo<2){ b[0]=b[1]=b[2]=0; continue; } for(int o=lo;o<=hi;o+=2){ int t=0; bool lf=true; for(int q=0;q<n;q++) if(H[q]==o){ t++; if(at[q]<0) lf=false; } b[0]=min(b[0],t); if(H[y]!=o) b[1]=min(b[1],t); if(lf&&H[y]!=o) b[2]=min(b[2],t); } } }
void lv(int d){ while(d&&uD[d]) d--; if(!d){ done(); return; } for(int i=0;i<s;i++) if(R[i]) for(int g=-1;g<2;g+=2){ int q=x[i]+g*d; if(q<0||q>=n||uL[q]) continue; int hh=h[i]+g,lo=hh,hi=hh; for(int j=0;j<s;j++) lo=min(lo,h[j]),hi=max(hi,h[j]); if(hi-lo>2) continue; uL[q]=1; at[q]=i; R[i]--; p[d]=min(q,x[i]); lv(d-1); R[i]++; at[q]=-1; uL[q]=0; } }
void in(int i){ if(i==s){ lv(n-1); return; } for(int q=0;q<n;q++) if(!uL[q]){ int d=0; h[0]=0; if(i){ d=abs(q-x[0]); if(uD[d]) continue; h[i]=q>x[0]?1:-1; uD[d]=1; p[d]=min(q,x[0]); } else if(2*q>n-1) break; x[i]=q; uL[q]=1; in(i+1); uL[q]=0; if(i) uD[d]=0; } }
int main(int c,char**v){ s=c-1; n=s; for(int i=0;i<s;i++) L0[i]=R[i]=atoi(v[i+1]),n+=L0[i]; memset(at,-1,sizeof at); for(auto&b:best) for(int&z:b) z=99; in(0); printf("n=%d centre %d branches",n,L0[0]); for(int i=1;i<s;i++) printf(" %d",L0[i]); printf(" (%ld labellings) least wrong nodes [any / y not wrong / only leaves, y not]:",cnt); for(int i=0;i<s;i++) if(L0[i]&&(i<2||L0[i]!=L0[i-1])) printf("  on %s%d: %d/%d/%d",i?"":"centre ",L0[i],best[i][0],best[i][1],best[i][2]); puts(""); }
