// table for build_B.py: one line for each (word,slot,depth), n<=12: word s e | distances to the throat, node order (spine node, its leaves)
#include "lines.h"
int main(){vector<string>a;words(12,2,a);for(auto&w:a){Lines L(w);for(int s=0;s<L.o;s++)for(int e=0;e<L.c+L.o;e++)if(L.T[s]>>e&1){Lines M(w,s,e,true);printf("%s %d %d |",w.c_str(),s,e);for(int d:M.sol)printf(" %d",d);puts("");}}
 Lines M("0000000102020",4,-1,true);printf("X 0000000102020 4 |");for(int d:M.sol)printf(" %d",d);puts("");}
