// univ B0 B1: F(2;1,b) from the formula list: number of graceful, buildable (class A), universal (rest buildable) lines.
#define main main_spare
#include "spare.cpp"
#undef main
int main(int a,char**v){Builder B;for(int b=atoi(v[1]);b<=atoi(v[2]);b++){int g=0,bl=0,un=0,xo=0;for(int i=0;i<=2;i++)for(auto&c:(b<=5?brute(i,b+i+4):formula(i,b+i+4))){int N=b+i+4;Line L=build(i,2-i,N,c);g++;if(!B.ok(L))continue;bl++;int x=N-c[2],w=N-c[0];auto d=degs(L);vector<int> lv;for(int y=1;y<dots(L);y++)if(d[y]==1)lv.push_back(y);bool sx=false,sb=false;auto see=[&](int y){if(y==x)sx=true;if(parent(L,y)==w)sb=true;};
  for(int y:lv){Line Q=take(L,{y});if(graceful(Q)&&B.ok(Q))see(y);}for(int y:lv)for(int z:lv)if(y<z){Line Q=take(L,{y,z});if(graceful(Q)&&B.ok(Q)){see(y);see(z);}}un+=sx&&sb;xo+=sx;}
 printf("b=%d:%d/%d/%d ",b,g,bl,un);fflush(stdout);}puts("");}
