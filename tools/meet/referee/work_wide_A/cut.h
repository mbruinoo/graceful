// U1 to U5 of WIDE.md sect.2, literally, for a LEFT cut after c letters; v given as (step st 0-based, leaf?)
#pragma once
#include "core.h"
static bool SIDE7=true; // off only for the short-word test of hand.cpp
struct WV{Word w;int st;bool lf;};
inline WV mir(const WV&a){return {rev(a.w),a.w.L-1-a.st,a.lf};}
// tight shapes A-D near the left end of w. 
inline bool tightL(const Word&w,int st,bool lf){ int L=w.L;auto run=[&](int from,int r){for(int i=1;i+1<L;i++)if((w.at(i)==0)!=(i>=from&&i<from+r))return false;return from+r<=L-1;};
  if(st==0&&lf)return run(1,0)||run(1,1)||run(1,2); if(st==0)return !w.at(0)&&(run(1,1)||run(1,2)); if(st==1&&lf)return run(2,1)||run(2,2); if(st==1&&!w.at(1)&&L>3)return run(1,2); return false;}
inline bool tightR(const Word&w,int st,bool lf){return tightL(rev(w),w.L-1-st,lf);}
struct Pref{int s[130][2];}; // s[c][side] nodes of the first c letters
inline void pref(const Word&w,Pref&P){P.s[0][0]=P.s[0][1]=0;for(int i=0;i<w.L;i++){P.s[i+1][0]=P.s[i][0];P.s[i+1][1]=P.s[i][1];P.s[i+1][i&1]++;if(w.at(i))P.s[i+1][!(i&1)]++;}}
inline bool usable(const WV&a,int c,const Pref&P){ const Word&w=a.w;int L=w.L;if(a.st<c+1||c<1||c>=L)return false; int R=a.lf?!(a.st&1):(a.st&1);int p=(c-1)&1,q=c&1;
  int x[2]={P.s[c][0],P.s[c][1]},y[2]={P.s[L][0]-x[0],P.s[L][1]-x[1]}; if(SIDE7&&min({x[0],x[1],y[0],y[1]})<7)return false;
  if(x[R]>y[R])return false; int m=y[q]-x[p];if(m>6)return false;
  bool xf=false,yf=false;for(int i=1;i<c-1;i++)if(!w.at(i))xf=true;for(int i=c+1;i<L-1;i++)if(!w.at(i)&&!(i==a.st&&!a.lf))yf=true;
  Word yw=sub(w,c,L-c);bool tl=tightL(yw,a.st-c,a.lf),tr=tightR(yw,a.st-c,a.lf);
  if(m==6&&!(xf&&yf&&!tl&&!tr))return false;
  bool zl=w.at(c-1),ul=w.at(c),vint=!a.lf&&!w.at(a.st)&&a.st>0&&a.st<L-1;
  if(!(xf||zl||!w.at(0)))return false; if(!(yf||ul||(!w.at(L-1)&&!vint)))return false;
  Word xw=sub(w,0,c);if(w.at(0)&&(tightR(xw,c-1,false)||tightL(xw,c-1,false)))return false; if(!w.at(0)&&!(zl)&&false)return false;
  if(tl)return false; if(tr&&!(ul&&(xf||y[R]>=x[R]+2)))return false; return true;}
