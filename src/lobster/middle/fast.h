// The two tools of the argument, with places written out (see notes/lobster_middle_26dec.md):
//  cut   w = X Y      : X outside (low places), Y inside
//  four  w = x N M y  : x one letter; stacked M, x, y, N from the bottom.
// Each in the four forms: word forwards or backwards, places counted from the bottom or from the top.
#pragma once
#include "lay.h"
struct Fast{const string&w;Word F,R;int A,B,t;long nc=0,nf=0; bool wide=false;
 static string rv(string s){reverse(s.begin(),s.end());return s;}
 Fast(const string&s):w(s),F(s),R(rv(s)){t=(F.L-1)&1;A=F.A[F.L];B=F.c(t,0,F.L);}
 Fast(const string&s,const vector<array<int,2>>&g):w(s),F(s,g),R(rv(s),rg(s,g)){t=(F.L-1)&1;A=F.A[F.L];B=F.c(t,0,F.L);}
 static vector<array<int,2>> rg(const string&s,vector<array<int,2>> g){reverse(g.begin(),g.end());if((s.size()-1)&1)for(auto&x:g)swap(x[0],x[1]);return g;} // backwards: side 0 is the side of the old last node
 int minpiece=1;bool genx=false;
 bool pc(const Word&W,int i,int j,int e,int f)const{return (j==i+1||W.n(i,j)>=minpiece)&&W.ok(i,j,e,f);}
 bool cut(const Word&W,int p,int q,Lay*o=0)const{int T=(W.L-1)&1;for(int j=1;j<W.L;j++){int G=W.c(T,0,j);if(G>q)break;if(W.A[j]<=p)continue;int s=(j-1)&1,P=W.c(s,0,j);for(int d=0;d<P;d++){if(W.gaps&&d>8)break;if(!pc(W,0,j,p,P-1-d)||!pc(W,j,W.L,d,q-G))continue;if(o){o->r=2;o->cut[0]=0;o->cut[1]=j;o->cut[2]=W.L;o->ord[0]=0;o->ord[1]=1;o->bd[0]=0;o->e[0]=p;o->f[0]=P-1-d;o->e[1]=d;o->f[1]=q-G;}return true;}}return false;}
 // small list of values to try for the free ends
 bool four(const Word&W,int p,int q,Lay*o=0)const{if(W.w[0]=='G')return false;/* first letter not read */int T=(W.L-1)&1,x=W.w[0]-'0';int ax=x==2?2:1,bx=x?1:0,nx=x+1;
  for(int x0=0;x0<=(x==2);x0++)for(int i=2;i<W.L-1;i++)for(int j=i+1;j<W.L;j++){int am=W.c(0,i,j);if(am>p-x0)break;if(am<p-x0)continue;int bm=W.c(1,i,j),tm=T?bm:am,tx=T?bx:ax,q1=q-tm-tx;if(q1<0)break;if(q1>=W.c(T,j,W.L))continue;
   int g=W.c(0,j,W.L)+ax-1-x0;if(g>=W.c(1,1,i))continue;int s=(i-1)&1,s1=1-s,v=(j-1)&1;int sx=s?bx:ax,s1x=nx-sx,vx=v?bx:ax,ux=nx-vx,sy=W.c(s,j,W.L);int SN=W.c(s,1,i),S1=W.c(s1,i,j),V=W.c(v,i,j);
   for(int var=0;var<2;var++)for(int gg=0;gg<SN;gg++){if(W.gaps&&gg>8)break;if(!pc(W,1,i,g,gg))continue;int d1=var?sy+gg-s1x:sx+sy+gg;if(d1<0)continue;if(d1>=S1)break;for(int d2=0;d2<V;d2++){if(W.gaps&&d2>8)break;int h=var?d2-ux:d2+vx;if(h<0)continue;if(!pc(W,i,j,S1-1-d1,V-1-d2)||!pc(W,j,W.L,h,q1))continue;
     if(o){o->r=4;int c[]={0,1,i,j,W.L};copy(c,c+5,o->cut);int r[]={1,3,0,2};copy(r,r+4,o->ord);o->bd[0]=2;o->bd[1]=var;o->bd[2]=1-var;int e[]={x0,g,S1-1-d1,h},f[]={x0,gg,V-1-d2,q1};copy(e,e+4,o->e);copy(f,f+4,o->f);}return true;}}}
  return false;}
 // order M, x, y, N with x a prefix of 1..X letters, all border choices
 bool gen(const Word&W,int p,int q,int X,Lay*o=0)const{int T=(W.L-1)&1;Reach R(W,p,q);R.g.r=4;R.g.cut[0]=0;R.g.cut[4]=W.L;int r[]={1,3,0,2};copy(r,r+4,R.g.ord);
  for(int l=1;l<=X;l++){int ax=W.c(0,0,l);R.g.cut[1]=l;for(int i=l+1;i<W.L-1;i++){R.g.cut[2]=i;for(int j=i+1;j<W.L;j++){int am=W.c(0,i,j);if(am>p)break;if(am+ax<=p)continue;int lo=W.c(T,i,j)+W.c(T,0,l);if(lo>q)break;if(lo+W.c(T,j,W.L)<=q)continue;if(minpiece>1&&(W.n(l,i)<minpiece||W.n(i,j)<minpiece||W.n(j,W.L)<minpiece))continue;R.g.cut[3]=j;if(R.tryorder()){if(o)*o=R.g;return true;}}}}return false;}
 // five pieces  w = x N M y z, x and z at most X letters; stacked M, x, z, y, N or M, z, x, y, N
 bool five(const Word&W,int p,int q,int X,Lay*o=0)const{int T=(W.L-1)&1;Reach R(W,p,q);R.g.r=5;R.g.cut[0]=0;R.g.cut[5]=W.L;
  for(int tot=2;tot<=2*X;tot++)for(int l=max(1,tot-X);l<=X&&l<tot;l++){int m=tot-l;if(W.gaps&&(W.gp[l]>0||W.gp[W.L]>W.gp[W.L-m]))continue;R.g.cut[1]=l;R.g.cut[4]=W.L-m;for(int sw=0;sw<2;sw++){int r1[]={1,4,0,3,2},r2[]={2,4,0,3,1};copy(sw?r2:r1,(sw?r2:r1)+5,R.g.ord);int az=sw?W.c(0,W.L-m,W.L):0,bx=sw?0:W.c(T,0,l),ax=W.c(0,0,l),bz=W.c(T,W.L-m,W.L);
   for(int i=l+1;i<W.L-m-1;i++){R.g.cut[2]=i;for(int j=i+1;j<W.L-m;j++){int e=p-W.c(0,i,j)-az;if(e<0)break;if(e>=ax)continue;int f=q-W.c(T,i,j)-bx;if(f<0)break;if(f>=bz)continue;R.g.cut[3]=j;if(R.tryorder()){if(o)*o=R.g;return true;}}}}}return false;}
 // five pieces  w = x N M y z, x at most X letters, y (just right of the window) at most Y letters; stacked M, y, x, z, N
 bool fiveb(const Word&W,int p,int q,int X,int Y,Lay*o=0)const{int T=(W.L-1)&1;Reach R(W,p,q);R.g.r=5;R.g.cut[0]=0;R.g.cut[5]=W.L;int r[]={2,4,0,1,3};copy(r,r+5,R.g.ord);
  for(int l=1;l<=X;l++){if(W.gaps&&W.gp[l]>0)break;R.g.cut[1]=l;int ax=W.c(0,0,l),bx=W.c(T,0,l);for(int i=l+1;i<W.L-2;i++){R.g.cut[2]=i;for(int k=i+2;k<W.L;k++){int e=p-W.c(0,i,k);if(e<0)break;if(e>=ax)continue;int f=q-W.c(T,i,k)-bx;if(f<0)break;if(f>=W.c(T,k,W.L))continue;R.g.cut[4]=k;
   for(int j=k-1;j>i&&k-j<=Y;j--){if(W.gaps&&W.gp[k]>W.gp[j])break;R.g.cut[3]=j;if(R.tryorder()){if(o)*o=R.g;return true;}}}}}return false;}
 bool gform(int k,int X,int p,int q,Lay*o=0)const{if(k&2){p=A-1-p;q=B-1-q;}if(k&1)swap(p,q);return gen(k&1?R:F,p,q,X,o);}
 // form: 0 as is, 1 backwards, 2 from the top, 3 both
 bool form(int k,bool c,int p,int q,Lay*o=0)const{if(k&2){p=A-1-p;q=B-1-q;}if(k&1)swap(p,q);const Word&W=k&1?R:F;return c?cut(W,p,q,o):four(W,p,q,o);}
 int run(int p,int q,Lay*o=0,int*fo=0)const{for(int k=0;k<4;k++)if(form(k,true,p,q,o)){if(fo)*fo=k;return 2;}for(int k=0;k<4;k++)if(form(k,false,p,q,o)){if(fo)*fo=k;return 4;}if(genx)for(int k=0;k<4;k++)if(gform(k,6,p,q,o)){if(fo)*fo=k;return 5;}return 0;}
};
