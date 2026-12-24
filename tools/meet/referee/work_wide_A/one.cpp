// every (node, place) of the words given on stdin; plain search
#include "core.h"
int main(){string s;while(cin>>s){Word w=parse(s);Tree T(w);int n=T.n;Rng r(9);Search S(T,r);int miss=0,all=0;string o;for(int x=0;x<n;x++)for(int t=0;t<T.sz[T.side[x]];t++){all++;int z=-1;for(int j=0;j<400&&z<0;j++)z=S.run({{x,t}},1000,true,[&](const int*p){return T.check(p);});if(z!=1){miss++;o+=" (node "+to_string(x)+" place "+to_string(t)+(z==0?" impossible)":" not found)");}}printf("%s n=%d in U %d places %d missing %d%s\n",s.c_str(),n,inU(w),all,miss,o.c_str());}}
