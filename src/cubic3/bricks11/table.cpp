// Which small blocks exist: u on place d, the last spine node x at depth dl (smallest dl printed; - = none with dl<=9).
#include "pieces.h"
int main(){RNG.seed(1);
  for(char a:string("0123dgij")){printf("u + %c (other %d):",a,otherCount(a));for(int d=0;d<=otherCount(a);d++){int x=minDl(W(1,a),d);x<0?printf("  d=%d:-",d):printf("  d=%d:%d",d,x);}puts("");}
  for(const string&al:{string("dgij"),string("0123")})for(char a:al)for(char b:al){int h=otherCount(a)+ownCount(b);printf("u + %c%c:",a,b);for(int d=0;d<=h;d++){int x=minDl(W{a,b},d);x<0?printf("  d=%d:-",d):printf("  d=%d:%d",d,x);}puts("");fflush(stdout);}
}
