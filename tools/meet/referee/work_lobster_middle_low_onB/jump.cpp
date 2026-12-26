#include "jump.hpp"
int main(){for(int C:{32,23,17,16,15,14}){Jump J;bool r=false;int d;for(d=2;d<=8&&!r;d++)r=J.solve("","",d,C);int mx=0;long k=r?J.count("|",mx):-1;printf("C=%d jump table %s, %ld layouts, at most %d letters read\n",C,r?"closed":"OPEN",k,mx);fflush(stdout);}}
