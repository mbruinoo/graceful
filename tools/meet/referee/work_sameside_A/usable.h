#pragma once
#include "common.h"
// Is the cut after letter c (x = first c letters) usable for v at 0-based step s (leaf or spine), v in y? U1-U5 read from the text.
// Slow, literal version.
inline bool tightAny(const string&y,int s,bool leaf,bool&far){ string r(y.rbegin(),y.rend()); int L=y.size();
  bool a=tightL(y,s,leaf), b=tightL(r,L-1-s,leaf); far=b&&!a; return a||b;}
inline bool usable_slow(const string&w,int s,bool leaf,int c,bool sizes=true){
  int L=w.size(); if(c<1||c>=L||s<c+1) return false; // v at 1-based step > c+1  <=> s+1>c+1 <=> s>=c+1 (0-based)
  if(s==c) return false;
  int cx[2]={0,0},cy[2]={0,0}; for(int i=0;i<L;i++){int*q=i<c?cx:cy;q[i&1]++;if(w[i]=='1')q[!(i&1)]++;}
  if(sizes&&(cx[0]<5||cx[1]<5||cy[0]<5||cy[1]<5))return false;
  int R=(s&1)^(leaf?1:0),P=(c-1)&1,Q=c&1;
  if(cx[R]>cy[R])return false; if(cy[Q]-cx[P]>5)return false;
  bool xi=false; for(int i=1;i<c-1;i++)xi|=w[i]=='0'; // interior of x as a word
  if(w[c-1]=='0'&&!(xi||w[0]=='0'))return false;
  if(w[c]=='0'){ bool yi=false; for(int i=c+1;i<L-1;i++)if(w[i]=='0'&&!(i==s&&!leaf))yi=true;
    bool vint=!leaf&&w[s]=='0'&&s<L-1; if(!(yi||(w[L-1]=='0'&&!vint)))return false;}
  bool far; string y=w.substr(c); if(tightAny(y,s-c,leaf,far)){ if(w[c]!='1')return false; if(!(xi||(far&&cy[R]>=cx[R]+2)))return false;}
  return true;}
