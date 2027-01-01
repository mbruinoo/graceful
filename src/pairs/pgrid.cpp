// P(T,v) by exhaustive backtracking. Input lines: "m p1 ... pm" (nodes in preorder, node 0 = v = number 0,
// twin[i] given as second list: earlier identical sibling or 0). Output: "r1 ... rN", row a = bitmask of lengths b (bit b-1).
#include <cstdio>
#include <cstdint>
typedef uint64_t u; int m,N,p[64],tw[64],f[64]; u row[64];
static void go(int i,u num,u len){               // num,len: free numbers / lengths (bit x = value x)
  bool any=false; for(u s=num;s;s&=s-1){int a=__builtin_ctzll(s); if(len&~row[a]){any=true;break;}}
  if(!any) return;
  if(i>m){int a=__builtin_ctzll(num); row[a]|=len; return;}
  int x=f[p[i]]; u c=num; if(tw[i]) c&=~((2ULL<<f[tw[i]])-1);
  for(;c;){int y=63-__builtin_clzll(c); c^=1ULL<<y; int d=y>x?y-x:x-y; if(!(len>>d&1)) continue;
    f[i]=y; go(i+1,num^(1ULL<<y),len^(1ULL<<d));}
}
int main(){ while(scanf("%d",&m)==1){ N=m+1; for(int i=1;i<=m;i++)scanf("%d",&p[i]); for(int i=1;i<=m;i++)scanf("%d",&tw[i]);
  u all=((2ULL<<N)-1)&~1ULL; for(int a=0;a<64;a++)row[a]=0; f[0]=0; go(1,all,all);
  for(int a=1;a<=N;a++)printf("%llu ",(unsigned long long)(row[a]>>1)); printf("\n"); fflush(stdout);} }
