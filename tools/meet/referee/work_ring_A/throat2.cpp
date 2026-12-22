// Referee ring_A. For all b >= c >= 1, b+c <= 17: a graceful line of the path with legs b, c from v, v on 0, every bracket over one gap. Exhaustive walk search.
#include <bits/stdc++.h>
using namespace std; int B,C,N,p,s[20]; 
bool rec(int i,int us,int ul){ if(i==N)return 1; int q=i==B+1?0:s[i-1]; // node i: 0=v, 1..B leg b, B+1.. leg c
  for(int l=N-1;l>0;l--){if(ul>>l&1)continue;int y=q<p?q+l:q-l;if(y<0||y>=N||(y<p)==(q<p)||us>>y&1)continue;s[i]=y;if(rec(i+1,us|1<<y,ul|1<<l))return 1;}return 0;}
int main(){int good=0,all=0;map<int,int>D;for(int S=2;S<=17;S++)for(int c=1;2*c<=S;c++){B=S-c;C=c;N=S+1;all++;bool f=0;s[0]=0;for(p=1;p<N&&!f;p++)if(rec(1,1,0)){f=1;
   int us=0,ul=0;for(int i=0;i<N;i++){us|=1<<s[i];if(i){int q=i==B+1?0:s[i-1];ul|=1<<abs(s[i]-q);assert((s[i]<p)!=(q<p));}}assert(us==(1<<N)-1&&ul==(1<<N)-2);D[p-1]++;}
   if(f)good++;else printf("none: %d,%d\n",B,C);}
 printf("pairs %d, with a line %d; depth of v:",all,good);for(auto[d,k]:D)printf(" %d:%d",d,k);puts("");}
