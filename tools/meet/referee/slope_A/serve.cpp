// Answers labelling requests on stdin by search (used by build.py). "D word p q" or "T word parity t" (first step on
// some d = 1..6 of that parity, last on t). Reply: "d places..." with step place and leaf place in turn, or "none".
#include "ref.h"
int main(){ string k,s; int a,b; unsigned sd=1; while(cin>>k>>s>>a>>b){ W w=word(s); Lab l; int d=-1; for(int r=1;r<=60&&d<0;r+=8){ if(k=="D"){ Search S(sd++); if(S.run(w,a,b,l,100,r)==1) d=a; } else for(int e=2-a%2;e<=6&&d<0;e+=2){ if((w.size()&1)&&e==b) continue; Search S(sd++); if(S.run(w,e,b,l,100,r)==1) d=e; } }
    if(d<0) cout<<"none\n"; else { cout<<d; for(size_t i=0;i<w.size();i++) cout<<' '<<l.pl[i]<<' '<<l.lf[i]; cout<<'\n'; } cout.flush(); } }
