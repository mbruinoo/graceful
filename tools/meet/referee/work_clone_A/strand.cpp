// strand A..: H(1;a,1), 2 spares. lines where A has its own clean single/pair and d's leaf and B's leaf both lie in clean sets (any size) avoiding A's leaves; and is there a line with every star served (rest buildable, line buildable)
#include "enum.h"
Builder B;
int main(int c,char**v){for(int q=1;q<c;q++){int a=atoi(v[q]);Enum E(hook(2,1,a,1));set<string> seen;long n=0,hit=0,ownA=0,un=0;E.cb=[&](const Line&L0,const vector<int>&at){Line L=L0;norm(L);if(!seen.insert(keyof(L)).second)return;n++;auto d=degs(L);vector<int> me,ot;for(int y=1;y<dots(L);y++)if(d[y]==1)(parent(L,y)==at[2]?me:ot).push_back(y);
  bool own=false;for(size_t i=0;i<me.size()&&!own;i++){own=clean(L,{me[i]});for(size_t j=i+1;j<me.size()&&!own;j++)own=clean(L,{me[i],me[j]});}
  if(own){ownA++;set<int> sv;for(int M=1;M<1<<ot.size();M++){vector<int> D;for(size_t i=0;i<ot.size();i++)if(M>>i&1)D.push_back(ot[i]);if(clean(L,D))for(int y:D)sv.insert(parent(L,y));}hit+=sv.count(at[3])&&sv.count(at[4]);}
  set<int> S;vector<int> lv=me;lv.insert(lv.end(),ot.begin(),ot.end());for(int y:lv)if(graceful(take(L,{y})))S.insert(parent(L,y));for(int y:lv)for(int z:lv)if(y<z&&graceful(take(L,{y,z}))){S.insert(parent(L,y));S.insert(parent(L,z));}
  if(S.count(at[2])&&S.count(at[3])&&S.count(at[4])&&B.ok(L)){S.clear();for(int y:lv){Line Q=take(L,{y});if(graceful(Q)&&B.ok(Q))S.insert(parent(L,y));}for(int y:lv)for(int z:lv)if(y<z){Line Q=take(L,{y,z});if(graceful(Q)&&B.ok(Q)){S.insert(parent(L,y));S.insert(parent(L,z));}}un+=S.count(at[2])&&S.count(at[3])&&S.count(at[4]);}};E.run();
 printf("H(1;%d,1): lines %ld, A has own clean set on %ld, and d, B served by clean sets avoiding A: %ld | universal (buildable) lines %ld\n",a,n,ownA,hit,un);fflush(stdout);}}
