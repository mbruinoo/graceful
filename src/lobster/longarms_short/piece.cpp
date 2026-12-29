// Server for long pieces: reads "word p q" (places of the first and last spine node), prints the places of all nodes
// (spine node, then what it carries, letter by letter) or FAIL. Uses the labeller of lib.h (a source only: trees.py
// tests every whole tree from the definition).
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
int main(){string w;int p,q;while(cin>>w>>p>>q){vector<int>out;bool ok=false;for(int r=0;r<30&&!ok;r++){labCalls=0;ok=label(w,p,q,out);}
  if(!ok&&nodes(w)<=45){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,400,20000);ok=!out.empty();}
  if(!ok)puts("FAIL");else{for(int x:out)printf("%d ",x);puts("");}fflush(stdout);}}
