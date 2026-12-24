#pragma once
#include "usable.h"
struct Ctx{ const char*w; int L; int pe[256],po[256],zi[256]; // pe[c],po[c]: nodes of first c letters on sides 0,1 ; zi[c]= zeros among 0-based indices 1..c-1
  void set(const string&s){w=s.data();L=s.size();pe[0]=po[0]=0;zi[0]=zi[1]=0;for(int i=0;i<L;i++){pe[i+1]=pe[i]+((i&1)==0||w[i]=='1');po[i+1]=po[i]+((i&1)==1||w[i]=='1');if(i>=1)zi[i+1]=zi[i]+(w[i]=='0');}}
  bool usable(int s,bool leaf,int c)const{ // no size condition
    if(s<=c)return false; const int*R=((s&1)^leaf)?po:pe; if(2*R[c]>R[L])return false;
    const int*P=((c-1)&1)?po:pe,*Q=(c&1)?po:pe; if(Q[L]-Q[c]-P[c]>5)return false;
    bool xi=zi[c-1]>0; if(w[c-1]=='0'&&!xi&&w[0]!='0')return false;
    int yz=zi[L-1]-zi[c+1]; // interior zeros of y: indices c+1..L-2
    bool vint=!leaf&&w[s]=='0'&&s<L-1;
    if(w[c]=='0'&&!(yz-(vint?1:0)>0||(w[L-1]=='0'&&!vint)))return false;
    if(yz<=1){ bool near=leaf&&s==c+1&&w[s]=='1'&&yz==1&&c+2<L-1&&w[c+2]=='0', far=false;
      if(leaf&&s==L-2&&yz==1&&w[L-3]=='0'&&L-3>c)far=true;
      if(!leaf&&s==L-1&&w[s]=='0'&&yz==1&&w[L-2]=='0')far=true;
      if(leaf&&s==L-1&&(yz==0||w[L-2]=='0'))far=true;
      if(near||far){ if(w[c]!='1')return false; if(!xi&&!(far&&!near&&R[L]-2*R[c]>=2))return false; } }
    return true;}
};
