// One-step repair number of a tree with few inner nodes and many leaves, exact.
// ./radius LV "p1 p2 .." "l0 l1 .." : inner tree by parents of inner nodes 1.., leaf counts per inner node.
// rho(T) = min over labellings f (<= LV levels) of max over node classes v of the least number of edges to move from f to a labelling
// (<= LV levels, mirror free) that takes a leaf at v (still <= LV levels).  Any repair game needs k >= rho(T).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <sstream>
#include <array>
#include <map>
using namespace std; int LV,s,n; vector<int> par,lf; typedef array<signed char,40> A; vector<A> L; vector<unsigned> P; 
int x[12],h[12],left_[12]; bool uL[40],uD[40]; A cur; int leafAt[40];
vector<string> cls; int cid[12],lid[12];
void done(){ // levels fully known: h for inner; leaves computed
  int lo=99,hi=-99,H[40],C[40]; for(int i=0;i<s;i++) H[x[i]]=h[i],C[x[i]]=cid[i]; for(int q=0;q<n;q++) if(leafAt[q]>=0){ int i=leafAt[q]; H[q]=h[i]+(q>x[i]?1:-1); C[q]=lid[i]; } for(int q=0;q<n;q++) lo=min(lo,H[q]),hi=max(hi,H[q]); if(hi-lo>=LV) return; unsigned m=0;
  for(int g=0;g<=n;g++){ int k=0; bool ok=true; for(int e=n-1;e;e--) if(cur[e]<g&&cur[e]+e>=g){ if(k!=n-1-e){ ok=false; break; } k++; } if(!ok) continue; int l=n-k; if(g-l>=0){ int w=g-l; if(max(hi,H[w]+1)-lo<LV) m|=1u<<C[w]; } if(g+l-1<n){ int w=g+l-1; if(hi-min(lo,H[w]-1)<LV) m|=1u<<C[w]; } }
  L.push_back(cur); P.push_back(m); }
void leaves(int d){ while(d&&uD[d]) d--; if(!d){ done(); return; } for(int i=0;i<s;i++) if(left_[i]) for(int g=-1;g<2;g+=2){ int q=x[i]+g*d; if(q<0||q>=n||uL[q]) continue; uL[q]=1; leafAt[q]=i; left_[i]--; cur[d]=min(q,x[i]); leaves(d-1); left_[i]++; leafAt[q]=-1; uL[q]=0; } }
void inner(int i){ if(i==s){ leaves(n-1); return; } for(int q=0;q<n;q++) if(!uL[q]){ int d=0; h[i]=0; if(i){ d=abs(q-x[par[i]]); if(uD[d]) continue; uD[d]=1; cur[d]=min(q,x[par[i]]); h[i]=h[par[i]]+(q>x[par[i]]?1:-1);} x[i]=q; uL[q]=1; int lo=*min_element(h,h+i+1),hi=*max_element(h,h+i+1); if(hi-lo<LV) inner(i+1); uL[q]=0; if(i) uD[d]=0; } }
vector<int> adj[12]; string code(int v,int p){ vector<string> c; for(int w:adj[v]) if(w!=p) c.push_back(code(w,v)); sort(c.begin(),c.end()); string r="("+to_string(lf[v]); for(auto&q:c) r+=q; return r+")"; }
int main(int c,char**v){ LV=atoi(v[1]); par={-1}; { stringstream a(v[2]); int q; while(a>>q) par.push_back(q); stringstream b(v[3]); while(b>>q) lf.push_back(q); } s=par.size(); n=s; for(int i=0;i<s;i++) n+=lf[i],left_[i]=lf[i]; for(int i=1;i<s;i++) adj[i].push_back(par[i]),adj[par[i]].push_back(i);
  map<string,int> id; for(int i=0;i<s;i++){ cid[i]=id.emplace(code(i,-1),id.size()).first->second; } int m0=id.size(); for(int i=0;i<s;i++) lid[i]=m0+cid[i]; unsigned full=0; for(int i=0;i<s;i++){ full|=1u<<cid[i]; if(lf[i]) full|=1u<<lid[i]; }
  memset(leafAt,-1,sizeof leafAt); cur.fill(0); inner(0); int m=L.size(); int rho=99,arg=-1,far=-1; vector<int> pr(24,99);
  for(int i=0;i<m;i++){ int b[24]; fill(b,b+24,99); for(int j=0;j<m;j++){ int d1=0,d2=0; for(int e=1;e<n;e++) d1+=L[i][e]!=L[j][e],d2+=L[i][e]!=n-1-e-L[j][e]; int d=min(d1,d2); for(int q=0;q<24;q++) if(P[j]>>q&1) b[q]=min(b[q],d); } int w=0,a=0; for(int q=0;q<24;q++) if(full>>q&1&&b[q]>w) w=b[q],a=q; if(w<rho) rho=w,arg=i,far=a; }
  int all=0; for(unsigned q:P) all|=q; printf("n=%d labellings %d  rho=%d  worst class %d  unserved %x\n",n,m,rho,far,full&~all); if(getenv("SHOW")&&arg>=0){ for(int e=1;e<n;e++) printf(" %d-%d",L[arg][e],L[arg][e]+e); puts(""); } }
