// nochild.cpp: over every graceful line on m dots (m <= MMAX), count N moves by the relation of the two new leaves.
// Checks the observation that l2 never hangs on l1. usage: ./nochild MMAX
#include "core.h"
int main(int argc,char**argv){ int MMAX=atoi(argv[1]);
  for(int m=2;m<=MMAX;m++){ long lines=0, nN=0, onl1=0, sib=0;
    vector<int> p(m,-1); Edges E; vector<int> par(m); 
    function<int(int)> find=[&](int x){ while(par[x]!=x) x=par[x]; return x; };
    function<void(int)> rec=[&](int L){ if(L==0){ lines++;
        genMoves(E,m,false,true,[&](const Move&mv,const Edges&F,int n){ nN++; if(mv.p2==mv.g1) onl1++; if(mv.p2==mv.p1+(mv.p1>=mv.g1)) sib++; }); return; }
      for(int a=0;a+L<m;a++){ int ra=find(a), rb=find(a+L); if(ra==rb) continue; par[ra]=rb; E.push_back({a,a+L}); rec(L-1); E.pop_back(); par[ra]=ra; } };
    for(int i=0;i<m;i++) par[i]=i; rec(m-1);
    printf("m=%d graceful lines %ld N moves %ld  l2-on-l1 %ld  siblings %ld\n",m,lines,nN,onl1,sib); fflush(stdout); }
}
