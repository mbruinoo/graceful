// Long-piece labeller used as an ORACLE only (reader B's lib.h); every whole tree is tested again in build.py.
#include "../../../../notes/proofs/check_lobster_every_B/lib.h"
int main(){string w;int p,q;while(cin>>w>>p>>q){vector<int>o;bool ok=false;for(int r=0;r<40&&!ok;r++){labCalls=0;ok=label(w,p,q,o);}
  if(!ok){puts("FAIL");}else{for(int x:o)printf("%d ",x);puts("");}fflush(stdout);}}
