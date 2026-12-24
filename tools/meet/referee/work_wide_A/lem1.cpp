// Lemma 1 literally: every word of U with n nodes, every v, every usable cut, every allowed demand: is there an orientation and a parity for u such that both piece demands are allowed, at every depth u may be returned on?
#include "cut.h"
int main(int c,char**a){int n=atoi(a[1]),stride=atoi(a[2]);auto W=allU(n);long cuts=0,dem=0,fail=0,novac=0;
 #pragma omp parallel for schedule(dynamic,4) reduction(+:cuts,dem,fail,novac)
 for(size_t i=n%stride;i<W.size();i+=stride){Word w=W[i];Tree T(w);Rule RW(T);Pref P;pref(w,P);int L=w.L;
  for(int cc=1;cc<L;cc++){ Word xw=sub(w,0,cc),yw=sub(w,cc,L-cc);unique_ptr<Tree>X,Y;unique_ptr<Rule>RX,RY;int lx=nodes(xw)-cc;
   for(int yv=0;yv<nodes(yw);yv++){ if(!X){X.reset(new Tree(xw));Y.reset(new Tree(yw));RX.reset(new Rule(*X));RY.reset(new Rule(*Y));}
    int v=yv<yw.L?cc+yv:L+lx+(yv-yw.L);WV q{w,T.step[v],v>=L};if(!usable(q,cc,P))continue;cuts++;
    int R=T.side[v],Rx=P.s[cc][R],Rw=T.sz[R],p=(cc-1)&1,u=cc&1,Px=P.s[cc][p],Qx=P.s[cc][u],Qy=T.sz[u]-Qx;bool fl=T.step[v]==L-1;int ls=(L-1)&1;
    for(int t=0;t<Rw;t++)for(int k1=0;k1<4;k1++)for(int k2=fl?-1:0;k2<(fl?0:4);k2++){ if(RW.excluded(v,t,k1,k2))continue;dem++;bool good=false;
      for(int io=0;io<2&&!good;io++){int t1=t,j1=k1,j2=k2;if(io){t1=Rw-1-t;auto fl_=[&](int k,int s){if(k<0)return k;int par=((s-1)-(k&1))&1;return par|((k&2)^2);};j1=fl_(k1,T.sz[0]);j2=fl_(k2,T.sz[ls]);}
        if(t1<Rx)continue;int ky=j2<0?-1:(((j2&1)^(P.s[cc][ls]&1))|(j2&2));
        for(int pi=0;pi<2&&!good;pi++){int ku=2|pi;if(RY->excluded(yv,t1-Rx,ku,ky))continue;u32 pl=wishmask(Qy,ku);if(!pl){novac++;continue;}bool all=true;
          for(int d=0;d<Qy&&all;d++)if(pl>>d&1){if(d>=Px||RX->excluded(cc-1,Px-1-d,j1,-1))all=false;}good=all;}}
      if(!good){fail++;
        #pragma omp critical
        printf("FAIL %s cut %d v %d t %d k %d %d\n",str(w).c_str(),cc,v,t,k1,k2);}}}}}
 printf("n=%d words %zu/%d cuts %ld demands %ld fail %ld\n",n,W.size(),stride,cuts,dem,fail);}
