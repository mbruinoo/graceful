// allowed demands counted as in WIDE.md sect.4 (sizes to 38 there allow 000 at the ends): words whose interior is 000-free
#include "core.h"
int main(){for(int n:{25,28,31}){vector<Word>o;function<void(Word,int)>g=[&](Word w,int l){auto ok=[&](const Word&w){Word z=w;z.b|=1ull;z.b|=1ull<<(w.L-1);return inU(z);};if(!l){Word r=rev(w);if(ok(w)&&!(r.b<w.b))o.push_back(w);return;}if(l<0||(w.L>2&&!ok(w)))return;g({w.L+1,w.b},l-1);g({w.L+1,w.b|(1ull<<w.L)},l-2);};g({0,0},n);long dem=0,pairs=0;
 #pragma omp parallel for schedule(dynamic,8) reduction(+:dem,pairs)
 for(size_t i=0;i<o.size();i++){Tree T(o[i]);Rule R(T);for(int x=0;x<T.n;x++){pairs++;for(int t=0;t<T.sz[T.side[x]];t++)for(int a=0;a<(T.step[x]==0?1:4);a++)for(int b=0;b<(T.step[x]==T.L-1?1:4);b++)if(!R.excluded(x,t,T.step[x]==0?-1:a,T.step[x]==T.L-1?-1:b))dem++;}}
 printf("n=%d words %zu pairs %ld allowed %ld\n",n,o.size(),pairs,dem);}}
