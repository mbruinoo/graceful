// small: brute force statements of section 2 on all graceful lines of a given small tree (v on slot 0)
#include "enum.h"
Builder B;
struct R{set<string> marks;map<string,long> cnt;long n=0;};
// for each line: mark string over given hubs, need = rest buildable and line buildable
void go(const char*name,Tree t,vector<int> hubs,bool need){Enum E(t);set<string> seen;map<string,int> M;long n=0,nb=0,univ=0;
 E.cb=[&](const Line&L0,const vector<int>&at){Line L=L0;norm(L);string key=keyof(L);if(!seen.insert(key).second)return;n++;bool bl=B.ok(L);nb+=bl;if(need&&!bl)return;auto d=degs(L);vector<int> lv;for(int y=1;y<dots(L);y++)if(d[y]==1)lv.push_back(y);
  auto good=[&](vector<int> D,bool cl){Line Q=take(L,D);if(!graceful(Q)||(cl&&!clean(L,D)))return false;return !need||B.ok(Q);};
  string s;bool any=true;for(int h:hubs){int w=at[h];vector<int> me;for(int y:lv)if(parent(L,y)==w)me.push_back(y);char c='-';
   for(int y:me)if(c=='-'&&good({y},true))c='s';
   if(c=='-')for(size_t i=0;i<me.size();i++)for(size_t j=i+1;j<me.size();j++)if(c=='-'&&good({me[i],me[j]},true))c='p';
   if(c=='-')for(int y:me)for(int z:lv)if(c=='-'&&parent(L,z)!=w&&good({y,z},true))c='c';
   if(c=='-'){for(int y:me)for(int z:lv)if(c=='-'&&z!=y&&good({y,z},false))c='x';} // served, but only by an unclean pair
   s+=c;any&=c!='-';}
  univ+=any;M[s]++;};E.run();
 printf("%-34s %s lines %ld buildable %ld serving all %ld | marks:",name,need?"rest buildable":"rest graceful ",n,nb,univ);for(auto&z:M)if(z.first.find('-')==string::npos)printf(" %s:%d",z.first.c_str(),z.second);puts("");fflush(stdout);}
int main(int c,char**v){string w=v[1];char b[99];
 if(w=="star"){go("F(2;1,4)",star(2,1,{1,4}),{2,3},true);go("F(2;1,4)",star(2,1,{1,4}),{2,3},false);go("F(1;2,2)",star(1,1,{2,2}),{2,3},true);go("F(1;2,3)",star(1,1,{2,3}),{2,3},true);
  for(int x=2;x<=4;x++)for(int y=x;y<=4;y++)for(int z=y;z<=4;z++){sprintf(b,"three stars (%d,%d,%d) one spare",x,y,z);go(b,star(1,1,{x,y,z}),{2,3,4},false);}}
 if(w=="hook"){for(int i=2;i<c;i++){int a=atoi(v[i]);sprintf(b,"H(1;%d,1) two spares [A,d,B]",a);go(b,hook(2,1,a,1),{2,3,4},true);}}}
