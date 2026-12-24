// INNER2.md section 1 literally. For every node v (spine node or leaf) and place t: reached by the free-neighbour cut at y0 or x0?
// for spine nodes also by N on both sides of v. What is left is put into (a), (b), or "only a parity exception is in the way".
#include "words.h"
#include <omp.h>
struct W{string w;int L,n;vector<array<int,2>>c;vector<int>Z;int S[2];
  W(const string&s):w(s),L(s.size()),c(L+1),Z(L+1){c[0]={0,0};for(int i=0;i<L;i++){Z[i+1]=Z[i]+(w[i]=='0');c[i+1]=c[i];c[i+1][i&1]++;if(w[i]=='1')c[i+1][1-(i&1)]++;}S[0]=c[L][0];S[1]=c[L][1];n=S[0]+S[1];}
  int cnt(int i,int j,int s)const{return c[j][s]-c[i][s];} int sz(int i,int j)const{return cnt(i,j,0)+cnt(i,j,1);}
  int zeros(int i,int j)const{return j>i?Z[j]-Z[i]:0;}};
struct T{ll all=0,fn=0,two=0,a=0,b=0,par=0,sav=0,other=0,k18=0;string ex,exo;};
int main(int ac,char**v){bool NU=getenv("NU");int n0=atoi(v[1]),n1=atoi(v[2]);ll N=atoll(v[3]);const char*nm[]={"random","side switches twice","leafed stretches","nearly all leafed","repeated units","side switches once"};
 for(int kind=ac>4?atoi(v[4]):0;kind<(ac>4?atoi(v[4])+1:6);kind++){T tot[2];
  #pragma omp parallel for schedule(dynamic,8)
  for(ll it=0;it<N;it++){mt19937 g(it*23+kind);string us=gen(n0+it%(n1-n0+1),kind,g);if(NU)while(thmU(us))us=gen(n0+it%(n1-n0+1),kind,g);W w(us);T loc[2];int L=w.L,n=w.n;
    for(int s=0;s<L;s++)for(int leaf=0;leaf<(w.w[s]=='1'?2:1);leaf++){T&q=loc[leaf];int side=(s+leaf)&1,R=w.S[side],O=n-R,K=max(R,O);int first=(K==R)?1-side:side; // side of the first step of y0
      int yc=-1,xc=-1;for(int k=1;k<L;k++)if((k&1)==first&&w.sz(k,L)<=K){yc=k;break;} // y0 = steps k..L-1
      for(int k=L-1;k>=1;k--)if(((k-1)&1)==first&&w.sz(0,k)<=K){xc=k;break;}          // x0 = steps 0..k-1
      bool inY=yc>=0&&s>=yc,inX=xc>=0&&s<xc;
      if(w.sz(0,yc)<18||w.sz(xc,L)<18)q.k18++;
      // N for the rest: rest must not be 0 1^k seen from its far end
      bool restY=!(w.w[0]=='0'&&w.zeros(1,yc)==0),restX=!(w.w[L-1]=='0'&&w.zeros(xc,L-1)==0);
      // v the only node with two neighbours in the piece: even places only
      auto only=[&](int i,int j){if(leaf)return false;int two=0;bool me=false;for(int k=i;k<j;k++){bool t=(k==i||k==j-1)?w.w[k]=='1':w.w[k]=='0';two+=t;if(k==s)me=t;}return two==1&&me;};
      int ry=inY?w.cnt(yc,L,side):0,rx=inX?w.cnt(0,xc,side):0;bool oy=inY&&only(yc,L),ox=inX&&only(0,xc),ow=only(0,L);
      int xr=w.cnt(0,s,side),xo=w.cnt(0,s,1-side),zr=w.cnt(s+1,L,side),zo=w.cnt(s+1,L,1-side),XN=xr+xo,YN=zr+zo;
      for(int t=0;t<R;t++){if(ow&&t%2)continue;q.all++;int t2=R-1-t,lo=min(t,t2);
        bool f=false,fp=false; // reached; reached if parity is ignored
        for(int u:{t,t2}){if(inY&&u<ry){fp=true;if(restY&&(!oy||u%2==0))f=true;}if(inX&&u<rx){fp=true;if(restX&&(!ox||u%2==0))f=true;}}
        if(f)continue;q.fn++;bool h=false,hp=false;
        if(!leaf)for(int u:{t,t2}){ // cut just before v or just after v, both pieces by N
          for(int m=0;m<2;m++){int ar=m?zr:xr,ao=m?zo:xo,an=m?YN:XN;int rest=n-an;if(an<18||rest<18)continue;int i=u-ar;if(i<0||i>=R-ar||i>=ao)continue;hp=true;
            // far piece A = steps before (after) v, its end at depth i; other piece has v on place i
            bool aex=m?(w.w[L-1]=='0'&&w.zeros(s+1,L-1)==0):(w.w[0]=='0'&&w.zeros(1,s)==0);bool bex=w.w[s]=='1'&&(m?(w.w[0]=='0'&&w.zeros(1,s+1)==0):(w.w[L-1]=='0'&&w.zeros(s,L-1)==0));
            if((!aex||(ao-1-i)%2==0)&&(!bex||i%2==0))h=true;}}
        if(h)continue;q.two++;
        if(fp||hp){bool sv=false;for(int k=1;k<L&&!sv;k++)for(int m=0;m<2&&!sv;m++){ // piece with v: m=0 right part [k,L), m=1 left part [0,k)
              if(m==0?s<k:s>=k)continue;int i=m?0:k,j=m?k:L,us=m?(k-1)&1:k&1;if(w.cnt(i,j,us)>(m?w.cnt(k,L,1-us):w.cnt(0,k,1-us)))continue;int rs=n-w.sz(i,j);if(rs<18||w.sz(i,j)<18)continue;
              if(m?(w.w[L-1]=='0'&&w.zeros(k,L-1)==0):(w.w[0]=='0'&&w.zeros(1,k)==0))continue;int r=w.cnt(i,j,side);bool o=only(i,j);for(int u:{t,t2})if(u<r&&(!o||u%2==0))sv=true;}
            if(sv){q.sav++;continue;}q.par++;if(q.ex.empty())q.ex=w.w+" step "+to_string(s+1)+" place "+to_string(t);continue;}
        if(!inX&&!inY){q.a++;continue;}
        bool b=true;if(inX)b&=rx<=lo&&(leaf||XN<=max(lo,17));if(inY)b&=ry<=lo&&(leaf||YN<=max(lo,17));
        if(b)q.b++;else{q.other++;if(q.exo.empty())q.exo=w.w+" step "+to_string(s+1)+" place "+to_string(t);}}}
    #pragma omp critical
    for(int l=0;l<2;l++){T&A=tot[l],&B=loc[l];A.all+=B.all;A.fn+=B.fn;A.two+=B.two;A.a+=B.a;A.b+=B.b;A.par+=B.par;A.sav+=B.sav;A.other+=B.other;A.k18+=B.k18;if(A.ex.empty())A.ex=B.ex;if(A.exo.empty())A.exo=B.exo;}}
  for(int l=0;l<2;l++){T&A=tot[l];printf("%-20s %-6s pairs %lld left by the cut %lld (%.2f%%) after N on both sides %lld: (a) %lld (b) %lld parity: another cut helps %lld, none %lld OTHER %lld | rest under 18: %lld\n",nm[kind],l?"leaves":"spine",A.all,A.fn,100.*A.fn/A.all,A.two,A.a,A.b,A.sav,A.par,A.other,A.k18);if(A.par)printf("    parity e.g. %s\n",A.ex.c_str());if(A.other)printf("    OTHER e.g. %s\n",A.exo.c_str());}}}
