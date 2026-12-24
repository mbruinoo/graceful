// Lemma 1 carried out: random word, random cut with Q <= P, random node v of y (spine node or leaf) on a random place t; both joins built and tested.
#include "words.h"
#include <omp.h>
static bool run(Search&S,const vector<pair<int,int>>&p){for(int t=0;t<300;t++){S.clear();S.cut=false;S.left=t<3?2000:20000;S.rnd=t>0;for(auto&q:p)if(!S.put(q.first,q.second))return false;if(S.go())return true;if(!S.cut)return false;}return false;}
int main(int c,char**a){int n0=atoi(a[1]),n1=atoi(a[2]),N=atoi(a[3]);ll bl=0,sp=0,lf=0,bad=0,noY=0,noX=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:bl,sp,lf,bad,noY,noX)
  for(int it=0;it<N;it++){mt19937 g(it*7+1);string w=gen(n0+g()%(n1-n0+1),it%6,g);int L=w.size();vector<int>C;for(int k=1;k<L;k++){string x=w.substr(0,k),y=w.substr(k);if(nodes(x)<18||nodes(y)<2||(x[0]=='0'&&x.find('0',1)==string::npos))continue;int A,B,E,F;sides(x,A,B);sides(y,E,F);int P=((k-1)&1)?B:A;if(E<=P)C.push_back(k);}
    if(C.empty())continue;int k=C[g()%C.size()];string x=w.substr(0,k),y=w.substr(k);Search X,Y,W;X.init(x);Y.init(y);W.init(w);X.rng.seed(it);Y.rng.seed(it);
    int v=g()%Y.n,t=g()%Y.S[Y.sd[v]];if(!run(Y,{{v,t}})){noY++;continue;}
    int Lx=x.size(),Ly=y.size();vector<int>mx(X.n),my(Y.n);{int id=L,ix=Lx,iy=Ly;for(int i=0;i<L;i++){if(i<k)mx[i]=i;else my[i-k]=i;if(w[i]=='1'){if(i<k)mx[ix++]=id++;else my[iy++]=id++;}}}
    int P=X.S[(Lx-1)&1],d=Y.S[0]-1-Y.pl[0],pu=Y.pl[0];
    for(int low=0;low<2;low++){ // low: x on the lower places, depth of z = place of u; else y lower, place of z = depth of u
      int z=low?P-1-pu:d;if(z<0||z>=P||!run(X,{{Lx-1,z}})){noX++;continue;}
      W.clear();bool ok=true;for(int i=0;i<X.n;i++){int s=X.sd[i];W.pl[mx[i]]=X.pl[i]+(low?0:Y.S[s^(k&1)]);}for(int i=0;i<Y.n;i++){int s=Y.sd[i]^(k&1);W.pl[my[i]]=Y.pl[i]+(low?X.S[s]:0);}
      int vs=W.sd[my[v]];ok=W.check()&&W.pl[my[v]]==t+(low?X.S[vs]:0);if(!ok)bad++;else{bl++;(v<Ly?sp:lf)++;}}}
  printf("built %lld (v spine %lld, leaf %lld), wrong %lld; y not labelled with v on t (or not in time) %lld, x not found %lld\n",bl,sp,lf,bad,noY,noX);}
