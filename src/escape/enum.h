// All lines of the path with legs a,b (v on slot 0) with at most B breaks. Pruning: at every break the longest T unused lengths must
// still have a place between usable slots (free, or the tip in hand, or 0 while the second leg is not begun).
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef array<unsigned char,128> R;
struct En{int a,b,N,B;bool us[132]={},ul[132]={};int p[132],A[132];R x;function<void(const En&,int)>f;
 bool ok(int tip,int leg,bool ended){int seen=0;auto av=[&](int s){return !us[s]||(s==tip&&!ended)||(s==0&&!leg);};for(int l=N;l>=1&&seen<6;l--)if(!ul[l]){seen++;bool g=false;for(int s=0;s+l<=N&&!g;s++)g=av(s)&&av(s+l);if(!g)return false;}return true;}
 void run(){x.fill(0);p[0]=0;us[0]=true;rec(0,0,0);}
 void rec(int i,int leg,int br){int len=leg?b:a;if(i==len){if(!leg){if(!ok(p[i],0,true))return;memcpy(A,p,sizeof p);p[0]=0;rec(0,1,br);memcpy(p,A,sizeof p);return;}f(*this,br);return;}
  int q=p[i],c1=-1,c2=-1;if(i>=1){if(i>=2&&abs(p[i]-p[i-2])==1)c1=p[i-1]-(p[i]-p[i-2]);else c1=p[i-1]+1,c2=p[i-1]-1;}
  auto go=[&](int y,int k,bool ch){if(y<1||y>N||us[y])return;int l=abs(y-q);if(ul[l])return;us[y]=ul[l]=1;if(!ch||ok(y,leg,false)){p[i+1]=y;x[l]=min(y,q);rec(i+1,leg,k);}us[y]=ul[l]=0;};
  if(i==0){for(int y=1;y<=N;y++)go(y,br,true);return;}
  go(c1,br,false);if(c2>=0)go(c2,br,false);if(br<B)for(int y=1;y<=N;y++)if(y!=c1&&y!=c2)go(y,br+1,true);}};
