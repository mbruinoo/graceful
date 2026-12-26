#include "read.h"
int main(int c,char**v){sides();for(int i=3;i<c;i++){string a=v[i];if(a[0]=='C')CT.load(a.c_str()+2);else PC.load(a.c_str()+2,28);}
 // follow random letters; print what is open as reading goes on
 mt19937 r(atoi(v[1]));int sg=atoi(v[2]);for(int it=0;it<6;it++){Reader R(0,sg);typename Reader::St S;for(auto&m:S.m)m.fill(0);int steps=0;
  while(R.nL[R.l]+R.nR[R.r]<75){bool lf=R.leftnext();int x;do x=r()%4;while(!R.okx(lf,x));R.push(lf,x);// redo rec without recursion
   typename Reader::St P=S;R.setlive();for(int k=0;k<Reader::NC;k++)S.m[k]=P.m[0];
   if(R.l>=3&&R.r>=3){if(lf){int i=R.l-3;if(i>=1){for(int j=1;j+3<=R.r;j++)R.useblock(S,i,j);R.usecut(S,i);}}else{int j=R.r-3;if(j>=1)for(int i=1;i+3<=R.l;i++)R.useblock(S,i,j);if(R.r==3)for(int i=1;i+3<=R.l;i++)R.usecut(S,i);}}
   u64 o=0;for(int p=0;p<5;p++)o|=R.need[p]&~S.m[0][p];if(!o)break;steps++;}
  printf("%s ... ",R.sL.c_str());for(int i=R.r-1;i>=0;i--)putchar('0'+R.R[i]);printf("  read %d\n",R.nL[R.l]+R.nR[R.r]);for(int p=0;p<5;p++){u64 o=R.need[p]&~S.m[0][p];if(o){printf("  p%d open q:",p);for(;o;o&=o-1)printf(" %d",__builtin_ctzll(o));puts("");}}}}
