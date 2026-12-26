// control for sweep.cpp: the same question by going through every word, every node, every cut, with U1-U5 taken literally.
// usage: brute OPENFILE n PRE  (PRE=1: only pairs that have a left piece of <=30 nodes with R_x-R_y >= -8, in one of the two directions of reading)
#include "lem1.h"
#include <set>
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); REQ(f); int n=atoi(v[2]),PRE=atoi(v[3]); std::set<std::pair<std::string,int>> bad; char ln[256],w[128]; int x;
  while(fgets(ln,256,f)){ if(ln[0]=='P'||sscanf(ln,"%127s %d",w,&x)!=2) continue; Word p{std::string(w)}; if(p.n<18) continue; bad.insert({p.str(),x}); bad.insert({p.rev().str(),2*(p.L-1-(x>>1))+(x&1)}); }
  std::vector<Vec> W; allWords(n,W); std::set<std::string> out; long pairs=0;
  #pragma omp parallel for schedule(dynamic,64) reduction(+:pairs)
  for(size_t i=0;i<W.size();i++){ const Vec&a=W[i]; Vec ra(a.rbegin(),a.rend()); Word w(a); bool bd=false; int L=w.L;
    for(int x=0;x<2*L&&!bd;x++) if(isNode(w,x)){ int R=sideOf(x); if(PRE){ int c0[2]={0,0},l=0; while(c0[0]+c0[1]+1+a[l]<=30){ c0[l&1]++; if(a[l]) c0[!(l&1)]++; l++; } if(2*c0[R]-w.m[R]<-8) continue; }
      bool ok=false; for(int c=1;c<L&&!ok;c++){ Word p=w.sub(0,c),q=w.sub(c,L); if(p.n<18||q.n<18||p.m[0]<7||p.m[1]<7||q.m[0]<7||q.m[1]<7||!cutUsable(a,ra,x,c)) continue; bool in=(x>>1)<c; if(p.n<=30&&bad.count({p.str(),in?x:2*(c-1)})) continue; if(q.n<=30&&bad.count({q.str(),in?0:x-2*c})) continue; ok=true; }
      pairs++; if(!ok) bd=true; }
    if(bd){ std::string s=w.str(),r=w.rev().str();
      #pragma omp critical
      out.insert(std::min(s,r)); } }
  for(auto&s:out) puts(s.c_str()); fprintf(stderr,"brute n=%d words %zu, words with a pair without a good cut %zu\n",n,W.size(),out.size()); }
