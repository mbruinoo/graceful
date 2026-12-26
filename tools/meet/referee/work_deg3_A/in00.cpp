// words with inner letters exactly 0 0 (three letters at each end): is any of them bound?
#include "ra.h"
int main(){long n=0,b=0;for(int a=0;a<64;a++)for(int c=0;c<64;c++){W w={u8(a&3),u8(a>>2&3),u8(a>>4),0,0,u8(c&3),u8(c>>2&3),u8(c>>4)};bool z=0;for(int i=0;i<6;i++)if(!w[i]&&!w[i+1]&&!w[i+2])z=1;if(z)continue;G g;auto f=g.strand(w,0);int A=g.cnt[0],B=g.cnt[g.side[f.second]];for(int p=0;p<A;p++)for(int q=0;q<B;q++){bool k;exclG(w,p,q,&k);n++;b+=k;}}printf("%ld pairs, bound %ld\n",n,b);}
