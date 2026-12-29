// Piece oracle: reads "word p q" (bottom places of first and last spine node), writes places (order of T(w) in lib.h).
// lib.h is reader B's piece labeller of an earlier unit; its output is never trusted: every whole tree is tested in check.py.
#include "../check_lobster_every_B/lib.h"
int main(){string w;int p,q;while(cin>>w>>p>>q){vector<int>o;bool ok=false;for(int k=0;k<8&&!ok;k++){labCalls=0;o.clear();ok=label(w,p,q,o);}
  if(!ok){puts("FAIL");}else{for(int x:o)printf("%d ",x);puts("");}fflush(stdout);}}
