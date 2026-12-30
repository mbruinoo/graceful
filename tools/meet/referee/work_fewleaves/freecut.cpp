// referee: six blocks in the lemma's order, any cut points p (leg c), q (leg b), odd or even
#include <bits/stdc++.h>
using namespace std;
static int h(int n){return n/2;}
static bool ok(int n,int s){return n>=1&&s>=0&&s<=h(n-1)&&!(n%4==1&&n>1&&4*s==n-1);}
bool tri(int a,int b,int c,bool evenonly){
 auto cnt=[](int from,int to,int col){ /* nodes j in (from,to] of colour col */ return col? (to+1)/2-(from+1)/2 : to/2-from/2;};
 int n=a+b+c+1;
 for(int q=1;q<b;q++)for(int p=1;p<c;p++){ if(evenonly&&((p|q)&1))continue;
  int o[6][2]; int len[6][2]={{cnt(0,p,0),cnt(0,p,1)},{cnt(0,q,0),cnt(0,q,1)},{cnt(p,c,0),cnt(p,c,1)},{cnt(q,b,0),cnt(q,b,1)},{cnt(0,a,0),cnt(0,a,1)},{1,0}};
  o[0][0]=o[0][1]=0; for(int i=1;i<6;i++)for(int k=0;k<2;k++)o[i][k]=o[i-1][k]+len[i-1][k];
  int cen=o[5][0];
  int w=(a+b+c-1)-cen-o[4][1];
  int x=(b+c-1)-cen-o[1][1];
  int y=(c+q-1)-cen-o[0][1];
  if(!ok(a,w)||!ok(q,x)||!ok(p,y))continue;
  // far end of A blocks: place of node q (p) within its colour
  int fx=h(q-1)-x, fy=h(p-1)-y;
  int eb=(p+q-1)-(o[1][q&1]+fx)-o[3][(q+1)&1];
  int ec=(p-1)-(o[0][p&1]+fy)-o[2][(p+1)&1];
  if(ok(b-q,eb)&&ok(c-p,ec))return true;
 }
 return false;}
int main(int argc,char**argv){int A=atoi(argv[1]);for(int ev=0;ev<2;ev++){long tot=0,bad=0,low[3]={0,0,0};int ex[3]={0,0,0};
 for(int a=1;a<=A;a++)for(int b=a;b<=2*a;b++)for(int c=b;c<=2*a;c++){int m=min({b-a,c-b,2*a-c});bool r=tri(a,b,c,ev);
  if(m>=3){tot++;if(!r){bad++;ex[0]=a;ex[1]=b;ex[2]=c;}}else if(!r)low[m]++;}
 printf("%s cuts: gaps>=3 triples %ld fail %ld (last %d %d %d); fails at min gap 0,1,2: %ld %ld %ld\n",ev?"even":"any",tot,bad,ex[0],ex[1],ex[2],low[0],low[1],low[2]);fflush(stdout);}}
