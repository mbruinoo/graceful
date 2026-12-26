// Exceptional words: complete search for a labelling with the last spine node on a place the table forbids.
#include "lab.h"
int main(int a,char**v){string w=v[1];int q=atoi(v[2]);Tree t=wtree(w);int b=t.sp.back(),G=t.sz[t.side[b]];if(q<0)q+=G;ll c=0;Search S(t);S.fix(b,q);S.cb=[&](const vector<int>&){c++;return false;};S.go(0);printf("%s n=%d last on %d of 0..%d: %lld labellings\n",w.c_str(),t.n,q,G-1,c);}
