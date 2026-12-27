// Repair game on one fixed inner tree: the opponent only adds leaves to the inner nodes.  ./famgame H LV "parents of inner 1.."
// V(f) = max over inner v of min over f' of max( edges moved f->f', V(f' + leaf at v) ), V = 0 at H nodes.  Prints the value of the smallest trees and,
// per n, the largest min_f V(f) over leaf vectors.  A lower bound for the full game on all trees.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <sstream>
#include <map>
#include <unordered_map>
#include <cstdint>
using namespace std; typedef unsigned char B; int LV,s,n,H; vector<int> par; struct F{ B p[32]; B x[8]; B po[8]; }; // p[d]=low end; po[i]=best continuation if leaf at i
vector<F>*L; int x[8],h[8],rem_[8]; bool uL[40],uD[40]; int leafAt[40]; B cur[32]; unordered_map<string,int> *nx; bool top; vector<int> lf;
string key(const F&f,int n){ string a((char*)f.p+1,n-1),b((char*)f.x,s),c(n-1,0),d(s,0); for(int e=1;e<n;e++) c[e-1]=n-1-e-f.p[e]; for(int i=0;i<s;i++) d[i]=n-1-f.x[i]; a+=b; c+=d; return min(a,c); }
map<vector<int>,unordered_map<string,int>> now,nxt;
void done(){ int lo=99,hi=-99; int Hh[40]; for(int i=0;i<s;i++) Hh[x[i]]=h[i]; for(int q=0;q<n;q++) if(leafAt[q]>=0) Hh[q]=h[leafAt[q]]+(q>x[leafAt[q]]?1:-1); for(int q=0;q<n;q++) lo=min(lo,Hh[q]),hi=max(hi,Hh[q]); if(hi-lo>=LV) return; F f; memset(&f,0,sizeof f); memcpy(f.p,cur,32); for(int i=0;i<s;i++) f.x[i]=x[i],f.po[i]=99;
  for(int g=0;g<=n;g++){ int k=0; bool ok=true; for(int e=n-1;e;e--) if(cur[e]<g&&cur[e]+e>=g){ if(k!=n-1-e){ ok=false; break; } k++; } if(!ok) continue; int l=n-k; for(int t=0;t<2;t++){ int w=t?g+l-1:g-l; if(w<0||w>=n) continue; int hn=Hh[w]+(t?-1:1); if(max(hi,hn)-min(lo,hn)>=LV) continue; for(int i=0;i<s;i++) if(x[i]==w){ int val=0; if(!top){ F z; memset(&z,0,sizeof z); for(int e=1;e<n;e++){ int a=cur[e],b=a+e; int na=a+(a>=g),nb=b+(b>=g); z.p[nb-na]=na; } z.p[l]=t?g:g-l; for(int j=0;j<s;j++) z.x[j]=x[j]+(x[j]>=g); auto l2=lf; l2[i]++; auto&M=nxt[l2]; auto it=M.find(key(z,n+1)); if(it==M.end()){ puts("BUG"); exit(1);} val=it->second; } f.po[i]=min<int>(f.po[i],val); } } }
  L->push_back(f); }
void leaves(int d){ while(d&&uD[d]) d--; if(!d){ done(); return; } for(int i=0;i<s;i++) if(rem_[i]) for(int g=-1;g<2;g+=2){ int q=x[i]+g*d; if(q<0||q>=n||uL[q]) continue; uL[q]=1; leafAt[q]=i; rem_[i]--; cur[d]=min(q,x[i]); leaves(d-1); rem_[i]++; leafAt[q]=-1; uL[q]=0; } }
void inner(int i){ if(i==s){ leaves(n-1); return; } for(int q=0;q<n;q++) if(!uL[q]){ if(!i&&2*q>n-1) break; int d=0; h[i]=0; if(i){ d=abs(q-x[par[i]]); if(uD[d]) continue; uD[d]=1; cur[d]=min(q,x[par[i]]); h[i]=h[par[i]]+(q>x[par[i]]?1:-1);} x[i]=q; uL[q]=1; if(*max_element(h,h+i+1)-*min_element(h,h+i+1)<LV) inner(i+1); uL[q]=0; if(i) uD[d]=0; } }
int main(int c,char**v){ H=atoi(v[1]); LV=atoi(v[2]); par={-1}; { stringstream a(v[3]); int q; while(a>>q) par.push_back(q); } s=par.size(); top=true; memset(leafAt,-1,sizeof leafAt);
  for(n=H-1;n>=s;n--){ now.clear(); int R=n-s; int worst=-1; vector<int> wl; long nl=0; vector<vector<int>> vs; vector<int> t(s,0); auto gen=[&](auto&&self,int i,int r)->void{ if(i==s-1){ t[i]=r; vs.push_back(t); return; } for(int a=0;a<=r;a++){ t[i]=a; self(self,i+1,r-a); } }; gen(gen,0,R);
    string detail; for(auto&l:vs){ lf=l; for(int i=0;i<s;i++) rem_[i]=l[i]; vector<F> LL; L=&LL; memset(cur,0,sizeof cur); inner(0); int m=LL.size(); nl+=m; vector<int> V(m); 
      #pragma omp parallel for schedule(dynamic,16)
      for(int i=0;i<m;i++){ int b[8]; fill(b,b+8,99); B mi[32]; memset(mi,0,32); for(int e=1;e<n;e++) mi[e]=n-1-e-LL[i].p[e]; for(int j=0;j<m;j++){ int d1=0,d2=0; for(int e=0;e<32;e++) d1+=LL[i].p[e]!=LL[j].p[e]; for(int e=0;e<32;e++) d2+=mi[e]!=LL[j].p[e]; int d=min(d1,d2); for(int q=0;q<s;q++) b[q]=min(b[q],max<int>(d,LL[j].po[q])); } V[i]=*max_element(b,b+s); }
      auto&M=now[l]; int best=99; for(int i=0;i<m;i++){ M[key(LL[i],n)]=V[i]; best=min(best,V[i]); } if(best>worst) worst=best,wl=l; if(R<=1&&n<=s+1){ detail+=" ("; for(int q:l) detail+=to_string(q)+" "; detail+=")="+to_string(best); } }
    if(n==H-1||n<=s+1||getenv("ALL")){ printf("H=%d n=%2d leaf vectors %zu labellings %ld  largest value of the best labelling: %d at leaves",H,n,vs.size(),nl,worst); for(int q:wl) printf(" %d",q); printf(" %s\n",detail.c_str()); fflush(stdout); } swap(now,nxt); top=false; } }
