// three3 A L pairs..: j=A spares, star L: cones from base lines (line and rests buildable) found by brute force; and three-star clones.
#include "enum.h"
Builder B;
vector<int> best(const Line&L,int w,bool bl,int&type){auto d=degs(L);vector<int> me,ot;for(int y=1;y<dots(L);y++)if(d[y]==1)(parent(L,y)==w?me:ot).push_back(y);auto g=[&](vector<int> D){return clean(L,D)&&(!bl||B.ok(take(L,D)));};
 type=1;for(int y:me)if(g({y}))return {y};type=2;for(size_t i=0;i<me.size();i++)for(size_t j=i+1;j<me.size();j++)if(g({me[i],me[j]}))return {me[i],me[j]};type=0;for(int y:me)for(int z:ot)if(g({y,z}))return {y,z};type=-1;return {};}
int main(int c,char**v){int J=atoi(v[1]),L=atoi(v[2]);
 if(L==0){ // three stars, one spare: clone the four bases to all triples 3..9, literal test
  long ok=0,bad=0;set<array<int,3>> got;for(int x=3;x<=4;x++)for(int y=x;y<=4;y++)for(int z=y;z<=4;z++){bool done=false;Enum E(star(1,1,{x,y,z}));int bl=0;E.cb=[&](const Line&L0,const vector<int>&at){if(done)return;Line P=L0;norm(P);int t[3];int s=0,p=0;for(int h=0;h<3;h++){best(P,at[2+h],true,t[h]);s+=t[h]==1;p+=t[h]==2;}if(s+p<3||!B.ok(P))return;done=true;bl=1;
     vector<int> H={at[2],at[3],at[4]},n={x,y,z};function<void(Line,vector<int>,vector<int>,int)> go=[&](Line Q,vector<int> H,vector<int> n,int h){ if(h==3){bool k=graceful(Q);for(int i=0;i<3;i++){int u;auto D=best(Q,H[i],false,u);k&=u==t[i]&&graceful(take(Q,D));}(k?ok:bad)++;auto q=n;sort(q.begin(),q.end());got.insert({q[0],q[1],q[2]});return;}
       while(n[h]<=9){go(Q,H,n,h+1);int u;auto D=best(Q,H[h],false,u);vector<int> pos,cp;Q=clone(Q,D,pos,cp);for(int&w:H)w=pos[w];n[h]+=t[h];}};go(P,H,n,0);};E.run();printf("(%d,%d,%d): base with buildable line and rests %s\n",x,y,z,bl?"found":"NOT found");}
  int miss=0;for(int x=3;x<=9;x++)for(int y=x;y<=9;y++)for(int z=y;z<=9;z++)miss+=!got.count({x,y,z});printf("three stars: %ld descendants ok, %ld bad, triples 3..9 missed: %d\n",ok,bad,miss);return 0;}
 for(int i=3;i+1<c;i+=2){int a=atoi(v[i]),b=atoi(v[i+1]);set<pair<int,int>> T;Enum E(star(J,L,{a,b}));E.cb=[&](const Line&L0,const vector<int>&at){Line P=L0;norm(P);int s,t;best(P,at[L+1],false,s);if(s<0)return;best(P,at[L+2],false,t);if(t<0)return;if(!B.ok(P))return;best(P,at[L+1],true,s);best(P,at[L+2],true,t);if(s>=0&&t>=0)T.insert({s,t});};E.run();
  printf("D(%d;%d,%d) j=%d buildable, types:",L,a,b,J);for(auto&z:T)printf(" %c%c","csp"[z.first],"csp"[z.second]);puts("");fflush(stdout);}}
