// lemma N BN [shard 0..3, size N only]: every graceful line on 3..N dots, EVERY clean set (any size, slot 0 allowed): (a),(b),(c) literally.
// (d) with class A buildability for lines on <= BN dots, |D| <= 2, slot 0 pinned.   Also: pair peel vs T4 word vs clean.
#include "gl.h"
long lines_,sets_,pairs_,cE,bad[8],s4,dchk,dchk2,maxk,pe,cl,t4bad,truebad;Builder B;int BN;
vector<int> bits(int M,const vector<int>&lv){vector<int>D;for(size_t i=0;i<lv.size();i++)if(M>>i&1)D.push_back(lv[i]);return D;}
void test(const Line&L0){Line L=L0;norm(L);int m=dots(L);lines_++;auto dg=degs(L);vector<int> lv;for(int i=0;i<m;i++)if(dg[i]==1)lv.push_back(i);
 int k=lv.size();vector<int> C;vector<vector<int>> v(k,vector<int>(L.size()));
 for(int i=0;i<k;i++){int l=abs(lv[i]-parent(L,lv[i]));for(size_t e=0;e<L.size();e++)v[i][e]=over(L[e],lv[i])-(l<len(L[e]));}
 for(int M=1;M<1<<k;M++){bool ok=true;for(size_t e=0;e<L.size()&&ok;e++){int s=0;for(int i=0;i<k;i++)if(M>>i&1)s+=v[i][e];ok=!s;}if(ok)C.push_back(M);}
 bool bl=m<=BN&&B.ok(L);
 vector<char> eb;if(m<=BN)for(int E:C)eb.push_back(!(E&(lv[0]==0))&&__builtin_popcount(E)<(int)L.size()&&B.ok(take(L,bits(E,lv))));
 for(int M:C){auto D=bits(M,lv);sets_++;maxk=max(maxk,(long)D.size());if(D.size()<=4&&!(M&(lv[0]==0)))s4++;
  Line R=take(L,D);if(!graceful(R))bad[0]++;
  // order kept: brackets of L not in D, in order of length, map to R in order
  {vector<char> in(m,0);for(int d:D)in[d]=1;vector<int> up(m);int q=0;for(int i=0;i<m;i++){q+=in[i];up[i]=i-q;}size_t z=0;for(auto&e:L)if(!in[e.first]&&!in[e.second]){if(R[z]!=pii(up[e.first],up[e.second]))bad[1]++;z++;}}
  vector<int> pos,cp;Line P=clone(L,D,pos,cp);if(!graceful(P))bad[2]++;
  if(!clean(P,cp))bad[3]++;{Line Q=take(P,cp);if(Q!=L)bad[4]++;}
  for(size_t ei=0;ei<C.size();ei++){auto E=bits(C[ei],lv);vector<int> F;for(int x:E)F.push_back(pos[x]);cE++;if(!clean(P,F))bad[5]++;
   if(m<=BN&&eb[ei]&&D.size()<=2&&!(M&(lv[0]==0))){dchk2++;if(!B.ok(take(P,F)))bad[7]++;}}
  if(bl&&D.size()<=2&&!(M&(lv[0]==0))){dchk++;if(!B.ok(P))bad[6]++;}}
 set<int> CS(C.begin(),C.end());
 if(m>3)for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){if(lv[i]==0)continue;bool g=graceful(take(L,{lv[i],lv[j]}));bool c=CS.count(1<<i|1<<j);pe+=g;cl+=c;if(c&&!g)t4bad++;
   // clean pair: halfway graceful iff each is clean alone
   if(c){bool a=graceful(take(L,{lv[i]})),b=graceful(take(L,{lv[j]}));if(a!=b||a!=(bool)CS.count(1<<i))truebad++;}}
}
int m,SH=-1;Line cur;long cnt;void rec(int d,vector<int> p){if(SH>=0&&d==m-6&&(cnt++%4)!=SH)return;if(d==0){test(cur);return;}for(int x=0;x+d<m;x++){int a=p[x],b=p[x+d];if(a==b)continue;auto q=p;for(int&z:q)if(z==a)z=b;cur.push_back({x,x+d});rec(d-1,q);cur.pop_back();}}
int main(int c,char**v){int N=atoi(v[1]);BN=atoi(v[2]);if(c>3)SH=atoi(v[3]);for(m=c>3?N:3;m<=N;m++){vector<int>p(m);iota(p.begin(),p.end(),0);rec(m-1,p);
 printf("to %d dots: lines %ld clean sets %ld (<=4, not slot 0: %ld) largest %ld, (D,E) pairs %ld, build checks %ld %ld | bad a %ld order %ld b %ld D' %ld undo %ld c %ld d %ld %ld | peeling pairs %ld clean pairs %ld clean-not-peel %ld halfway mismatch %ld\n",m,lines_,sets_,s4,maxk,cE,dchk,dchk2,bad[0],bad[1],bad[2],bad[3],bad[4],bad[5],bad[6],bad[7],pe,cl,t4bad,truebad);fflush(stdout);}}
