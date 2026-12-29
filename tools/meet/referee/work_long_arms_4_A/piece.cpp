// Server for long pieces: reads "word p q", prints the places of all nodes or FAIL. Labeller = reader B's lib.h
// (not point.cpp). Every whole tree is tested again in build.py, so this is only a source of pieces.
#include "../../../../notes/proofs/check_lobster_every_B/lib.h"
int main(){string w;int p,q;while(cin>>w>>p>>q){vector<int>out;bool ok=false;for(int r=0;r<30&&!ok;r++){labCalls=0;ok=label(w,p,q,out);}
  if(!ok&&nodes(w)<=45){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,400,20000);ok=!out.empty();}
  if(!ok)puts("FAIL");else{for(int x:out)printf("%d ",x);puts("");}fflush(stdout);}}
