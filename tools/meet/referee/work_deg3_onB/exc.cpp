// the exceptions of D with my own search: every pair of D for 3131313 and 313101313, and for 22-node palindromes' neighbours
#include "rb.h"
int main(){for(string s:{"3131313","313101313","313131313"}){W w=sw(s);T t(w);int A=t.cnt[0],ok=0,ex=0,no=0,un=0;for(int p=0;p<=4;p++)for(int q=p+1;q<A;q++){if(!pairD(p,q,true))continue;if(excl(t,p,q)){ex++;continue;}
   int g=-1;for(int i=0;i<30&&g<0;i++){Solver S(t,i*99+p*31+q);g=S.solve(p,q,100000,1);if(g==1&&!isalpha(t,S.pl))abort();}if(g<0){Solver S(t,1);g=S.solve(p,q,4000000000ull,1);printf("  %s (%d,%d): %s, %llu positions\n",s.c_str(),p,q,g==1?"possible":g==0?"IMPOSSIBLE (complete search)":"cap",S.cnt);}(g==1?ok:g==0?no:un)++;}
   printf("%s: sides %d %d possible %d excluded %d impossible %d unsettled %d\n",s.c_str(),A,t.cnt[1],ok,ex,no,un);fflush(stdout);}}
