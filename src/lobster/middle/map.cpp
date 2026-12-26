// map TABDIR word : picture of the pairs: . cut, + four, x longer x, # missed, e excluded (rows p, columns q)
#include "fast.h"
int main(int c,char**v){loadtabs(v[1]);IND=getenv("IND")!=0;string w=v[2];int st=c>3?atoi(v[3]):1;Fast F(w);Tree T(w);printf("A=%d B=%d t=%d\n",F.A,F.B,F.t);for(int p=0;p<F.A;p+=st){string s;for(int q=0;q<F.B;q+=st){if(!F.t&&p==q){s+='=';continue;}if(F.F.boundish(0,F.F.L)&&excluded(T,p,q)){s+='e';continue;}int r=F.run(p,q);s+=r==2?'.':r==4?'+':r==5?'x':'#';}puts(s.c_str());}}
