// root - [plant] - x - centres with A,B leaves; spare leaf at root. counts / (A! B!)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; int N,A,B; long tot;
// leaves: assign each remaining number to c1 or c2, all lengths distinct
void lv(int v,u num,u len,int a,int b,int c1,int c2){while(v<=N&&num>>v&1)v++;if(v>N){tot+=!a&&!b;return;}
 if(a){int d=abs(v-c1);if(!(len>>d&1))lv(v+1,num,len|1ULL<<d,a-1,b,c1,c2);}if(b){int d=abs(v-c2);if(!(len>>d&1))lv(v+1,num,len|1ULL<<d,a,b-1,c1,c2);}}
long cnt(int chain){ // chain nodes between root and centres (1: x ; 2: r,x)
 N=chain+2+A+B+1;tot=0;u num=1,len=1;for(int s=1;s<=N;s++){u n1=num|1ULL<<s,l1=len|1ULL<<s;function<void(int,int,u,u)>g=[&](int k,int p,u n,u l){
  if(!k){for(int c=1;c<=N;c++)if(!(n>>c&1)&&!(l>>abs(c-p)&1)){u n2=n|1ULL<<c,l2=l|1ULL<<abs(c-p);for(int e=1;e<=N;e++)if(!(n2>>e&1)&&!(l2>>abs(e-p)&1))lv(1,n2|1ULL<<e,l2|1ULL<<abs(e-p),A,B,c,e);}return;}
  for(int c=1;c<=N;c++)if(!(n>>c&1)&&!(l>>abs(c-p)&1))g(k-1,c,n|1ULL<<c,l|1ULL<<abs(c-p));};g(chain,0,n1,l1);}return tot;}
int main(int c,char**v){for(int i=1;i+1<c;i+=2){A=atoi(v[i]);B=atoi(v[i+1]);long a=cnt(1),b=cnt(2);int n=A+B+4;printf("%d %d n=%d L=%ld planted=%ld ratio %.3f\n",A,B,n,a,b,double(b)*n/a);fflush(stdout);}}
