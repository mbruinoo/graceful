// Part 2. ./grid box a b    : n = a*b, nodes fill the a x b box, all n-1 difference vectors different up to sign.
//         ./grid corner a b : box, can every node be put in the corner (existence, node by node)
//         ./grid group a b  : n = (ab+1)/2, nodes on Z_a x Z_b, every nonzero difference class {d,-d} used once (existence)
//         ./grid xor a b    : n = ab = 2^k, labels in Z_2^k, every nonzero difference once (existence)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include "../treegen.h"
using namespace std; typedef long long ll; int n,N,a,b; int cls[64][64]; vector<int> par; int f[64]; bool uL[64],uD[4096]; bool first; ll cnt; unsigned corner; vector<int> all;
ll nodes; bool rec(int i,bool sym){ if(i==n){ cnt++; if(first) return true; for(int v=0;v<n;v++) if(f[v]==0) corner|=1u<<v; int c=0; for(int v=0;v<n;v++) c=c*n+f[v]; all.push_back(c); return false; }
  nodes++; for(int x=0;x<N;x++) if(!uL[x]){ if(i==0&&sym&&x) break; int d=i?cls[x][f[par[i]]]:0; if(i&&uD[d]) continue; if(i) uD[d]=1; uL[x]=1; f[i]=x; bool r=rec(i+1,sym); uL[x]=0; if(i) uD[d]=0; if(r) return true; } return false; }
int main(int c,char**v){ string mode=v[1]; a=atoi(v[2]); b=atoi(v[3]); N=a*b; n=mode=="group"?(N+1)/2:N; first=mode!="box"; bool crn=mode=="corner"; int sh=c>5?atoi(v[4]):1,ix=c>5?atoi(v[5]):0;
  for(int p=0;p<N;p++) for(int q=0;q<N;q++){ int dx=p%a-q%a,dy=p/a-q/a; int k; if(mode=="box"||crn){ if(dy<0||(dy==0&&dx<0)) dx=-dx,dy=-dy; k=(dx+a)+(2*a)*dy; } else if(mode=="group"){ int X=(dx+a)%a,Y=(dy+b)%b; int k1=X+a*Y,k2=(a-X)%a+a*((b-Y)%b); k=min(k1,k2); } else k=p^q; cls[p][q]=k; }
  TreeGen g(n); int nt=0,bad=0,badc=0,id=0; ll tot=0; int compOne=0,compMax=0; string fb,fc; while(g.next()){ if(id++%sh!=ix) continue; g.parents(par); nt++; if(crn){ vector<int> p0=par; string s0; for(int i=1;i<n;i++) s0+=" "+to_string(p0[i]); for(int r=0;r<n;r++){ // reroot at r, nodes in search order
      vector<int> ord{r},np{-1}; vector<int> pr(n,-1); for(size_t k=0;k<ord.size();k++){ int u=ord[k]; for(int w=0;w<n;w++) if(w!=pr[u]&&((w&&p0[w]==u)||(u&&p0[u]==w))){ pr[w]=u; ord.push_back(w); np.push_back(k); } }
      par=np; cnt=0; memset(uL,0,sizeof uL); memset(uD,0,sizeof uD); rec(0,true); if(!cnt){ if(!badc++) fc=s0+" node "+to_string(r); } } continue; }
    cnt=0; corner=0; all.clear(); rec(0,first); tot+=cnt; string s; for(int i=1;i<n;i++) s+=" "+to_string(par[i]); if(!cnt){ if(!bad++) fb=s; } if(!first&&corner!=(1u<<n)-1){ if(!badc++) fc=s; }
    if(!first){ // components under exchanging the places of two nodes, every state good
      sort(all.begin(),all.end()); int M=all.size(); vector<char> seen(M,0); int comp=0; vector<ll> pw(n,1); for(int i=n-2;i>=0;i--) pw[i]=pw[i+1]*n; for(int s0=0;s0<M;s0++) if(!seen[s0]){ comp++; vector<int> st{s0}; seen[s0]=1; while(st.size()){ int u=st.back(); st.pop_back(); int code=all[u],d[16]; for(int i=n-1,t=code;i>=0;i--) d[i]=t%n,t/=n; for(int i=0;i<n;i++) for(int j=0;j<i;j++){ int cc=code+(d[j]-d[i])*pw[i]+(d[i]-d[j])*pw[j]; int k=lower_bound(all.begin(),all.end(),cc)-all.begin(); if(k<M&&all[k]==cc&&!seen[k]) seen[k]=1,st.push_back(k); } } }
      if(comp==1) compOne++; compMax=max(compMax,comp); } }
  printf("%s %dx%d n=%d: trees %d, without a labelling %d%s%s",v[1],a,b,n,nt,bad,bad?" first:":"",fb.c_str()); if(crn) printf("; (tree, node) pairs never in the corner %d%s%s",badc,badc?" first:":"",fc.c_str()); if(!first) printf("; labellings (all nodes named) %lld; trees with a node never in the corner %d%s%s; joined by exchanges of two nodes: %d trees, most pieces %d",tot,badc,badc?" first:":"",fc.c_str(),compOne,compMax); puts(""); }
