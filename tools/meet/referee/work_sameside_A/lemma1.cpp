#include "usable.h"
// Lemma 1, literally: for each usable cut and each allowed demand of w find a parity at the cut (and inside-out or not) with both piece demands allowed.
int flipq(int q,int size){ return q<0?-1: (((q>>1)^1)<<1) | (((q&1)^(size-1))&1);} // inside out
int main(int c_,char**a){int n0=atoi(a[1]),n1=atoi(a[2]);long cuts=0,dem=0,bad=0,arb=0;
 for(int n=n0;n<=n1;n++)for(auto&w:words(n)){Tree T(w);int L=T.L;
  for(int c=2;c<L-1;c++){Tree X(w.substr(0,c)),Y(w.substr(c)); // sides of Y: step c has side c&1 in w
   for(int v=0;v<n;v++){int s=T.step[v];bool lf=T.isleaf[v];if(!usable_slow(w,s,lf,c))continue; if(Y.sz[0]<7||Y.sz[1]<7||X.sz[0]<7||X.sz[1]<7)continue; /* below 7 a demand can be empty, Jp then fails */ cuts++;
    int vy=lf?Y.leafof[s-c]:s-c; int R=T.side[v],Rx=X.sz[R],Rw=T.sz[R],Ry=Rw-Rx; int P=(c-1)&1,Q=c&1,Px=X.sz[P],Qy=T.sz[Q]-X.sz[Q];
    int A=0,B=(L-1)&1; int sA=T.sz[A],sB=T.sz[B]; bool hb=s!=L-1; int By=sB-X.sz[B];
    for(int t0=0;t0<Rw;t0++)for(int qa0=0;qa0<4;qa0++)for(int qb0=0;qb0<(hb?4:1);qb0++){int qb1=hb?qb0:-1; if(!allowed(T,v,t0,qa0,qb1))continue;dem++;
      bool ok=false; for(int fl=0;fl<2&&!ok;fl++){int t=fl?Rw-1-t0:t0,qa=fl?flipq(qa0,sA):qa0,qb=fl?flipq(qb1,sB):qb1;
        if(t<Rx)continue; int ty=t-Rx; int qby=qb<0?-1:(qb&2)|((qb^X.sz[B])&1);
        for(int pi=0;pi<2&&!ok;pi++){ // u not on last 5, parity pi ; z on depth d, d of parity pi, d<=Qy-6
          int d=-1; for(int e=0;e<=Qy-6&&e<Px;e++)if((e&1)==pi){d=e;if(e>0)break;} if(d<0)continue;
          if(!allowed(Y,vy,ty,2|pi,qby))continue; 
          bool all=true; for(int e=pi;e<=Qy-6;e+=2){ if(e>=Px||!allowed(X,c-1,Px-1-e,qa,-1)){all=false;break;} }
          if(all)ok=true; }}
      if(!ok){bad++; if(bad<20)printf("BAD %s step %d leaf %d cut %d t %d qa %d qb %d\n",w.c_str(),s+1,lf,c,t0,qa0,qb1);} }}}}
 printf("n %d..%d: usable (pair,cut) %ld allowed demands %ld without a parity %ld\n",n0,n1,cuts,dem,bad);}
