// U1 to U5 of Lemma 1, literally, for one cut. Word as vector, 0-indexed; x=[0,c), y=[c,L). Text: wide_24dec.md §3.
#pragma once
#include "core.h"
// shape alone (no wishes): is (a,v) tight at its left end? r=0 allowed in shape I only
static bool tightLeft(const Vec&a,int v){ int L=a.size(),s=v>>1; bool leaf=v&1; auto rest=[&](int i){ for(;i<L-1;i++) if(!a[i]) return false; return true; };
  auto run=[&](int i){ int r=0; while(i+r<L-1&&!a[i+r]) r++; return r; };
  if(s==0&&leaf){ int r=run(1); return r<=2&&rest(1+r); }
  if(s==0&&!leaf&&!a[0]){ int r=run(1); return (r==1||r==2)&&rest(1+r); }
  if(s==1&&leaf){ int r=run(2); return (r==1||r==2)&&rest(2+r); }
  if(s==1&&!leaf) return L>4&&!a[1]&&!a[2]&&rest(3);
  return false; }
// left cut: v at step s>=c+1 (0-indexed). why: which condition fails (1..5), 0 = usable
static int cutFail(const Vec&a,int v,int c){ int L=a.size(),s=v>>1; if(c<1||s<c+1) return 9; Word x(Vec(a.begin(),a.begin()+c)),y(Vec(a.begin()+c,a.end()));
  int side=sideOf(v),us=c&1,zs=(c-1)&1; auto X=[&](int d){return x.m[d];}; auto Y=[&](int d){return y.m[(d+c)&1];};
  if(X(side)>Y(side)) return 1;
  bool xf=false; for(int i=1;i<c-1;i++) xf|=!a[i]; bool yf=false; for(int i=c+1;i<L-1;i++) if(!a[i]&&v!=2*i) yf=true;
  bool vi=!(v&1)&&!a[s]&&s<L-1; int vy=v-2*c; Vec r(y.a.rbegin(),y.a.rend()); int vr=2*(y.L-1-(vy>>1))+(vy&1); bool tl=tightLeft(y.a,vy),tr=tightLeft(r,vr);
  int miss=Y(us)-X(zs); if(miss>6||(miss==6&&!(xf&&yf&&!tl&&!tr))) return 2;
  if(!(a[c-1]||xf||!a[0])) return 3;
  if(!(a[c]||yf||(!a[L-1]&&!vi))) return 4;
  if(c>=3&&!a[c-1]&&!a[c-2]&&a[0]){ bool all=true; for(int i=0;i<c-2;i++) all&=a[i]; if(all) return 5; }
  if(tl||tr){ if(!a[c]) return 5; if(!(xf||(tr&&Y(side)>=X(side)+2))) return 5; }
  return 0; }
static bool cutUsable(const Vec&a,const Vec&ra,int v,int c){ int L=a.size(),s=v>>1; if(s>=c+1) return cutFail(a,v,c)==0; if(s<=c-2) return cutFail(ra,2*(L-1-s)+(v&1),L-c)==0; return false; }
