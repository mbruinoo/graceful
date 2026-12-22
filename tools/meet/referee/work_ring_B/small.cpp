// (A) legs b,c, b+c<=S: a graceful line with a throat and v on slot 0?   (B) for each t the sizes m<=M having a core of depth t
// (C) t: fewest J-steps from X (|X|=m) to ring(X) (first form) or the second form, leaves in between   usage: small A S | B M | C t m J
#include "gen.h"
using namespace std;typedef string W;typedef unsigned long long U;
int main(int c,char**v){string o=v[1];
 if(o=="A"){int S=atoi(v[2]);int ok=0;for(int b=1;b<S;b++)for(int q=1;q<=b&&b+q<=S;q++){int n=b+q+1;bool hit=false;int dep=-1;
    // throat path: sides alternate. DFS longest first with every bracket over gap p
    for(int p=1;p<n&&!hit;p++){vector<int>d(n,0),e(n);iota(e.begin(),e.end(),0);vector<array<int,2>>nb(n,{-1,-1});
      function<bool(int)>go=[&](int l)->bool{if(!l){int x=0,len[2];for(int k=0;k<2;k++){int pr=0,y=nb[0][k],L=0;if(y<0)return false;while(y>=0){L++;int z=nb[y][0]==pr?nb[y][1]:nb[y][0];pr=y;y=z;}len[k]=L;}return (len[0]==b&&len[1]==q)||(len[0]==q&&len[1]==b);}
        for(int a=max(0,p-l);a<p&&a+l<n;a++){int B=a+l;if(d[a]>1||d[B]>1||e[a]==B)continue;int x=e[a],y=e[B],ox=e[x],oy=e[y];nb[a][d[a]++]=B;nb[B][d[B]++]=a;e[x]=y;e[y]=x;if(go(l-1))return true;e[x]=ox;e[y]=oy;nb[a][--d[a]]=-1;nb[B][--d[B]]=-1;}return false;};
      if(go(n-1)){hit=true;dep=p-1;}}
    if(hit)ok++;else printf("none for %d,%d; ",b,q);if(dep>8)printf("depth>8! ");}
   printf("yes for %d pairs\n",ok);}
 if(o=="B"){int M=atoi(v[2]);for(int t=0;t<=10;t++){printf("t=%d:",t);for(int m=t+1;m<=M;m++){long k=0;Gen G;G.f=[&](const W&){k++;};if(m==1)k=1;else G.run(m,t);printf(" %d:%ld",m,k);}puts("");}}
}
