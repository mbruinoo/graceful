// All mixed stretches S of L letters (no 000), A = S minus m = 0,1,2 first letters: is any request (a at depth >= 5, last spine node at depth e <= 4) excluded by the count mod 2 with forcing?
#include <bits/stdc++.h>
using namespace std;
static bool mixedW(const char*w,int L,int hi){ // letters 6 .. L-hi (1-based)
  bool a=1,b=1,c=1;for(int i=5,k=0;i<=L-hi-1;i++,k++){a&=w[i]==1||w[i]==3;b&=w[i]==((k&1)?2:0);c&=w[i]==((k&1)?0:2);}return !(a||b||c);}
int main(int ac,char**av){int L=atoi(av[1]);int hi=ac>2?atoi(av[2]):4;long words=0,req=0,excl=0;char w[32];
 for(long x=0;x<(1L<<(2*L));x++){for(int i=0;i<L;i++)w[i]=x>>(2*i)&3;
  bool z=0;for(int i=0;i+2<L;i++)if(!w[i]&&!w[i+1]&&!w[i+2]){z=1;break;}if(z||!mixedW(w,L,hi))continue;words++;
  for(int m=0;m<3;m++){
   int n=0;static int col[200],par[200],deg[200];int sp[32];
   auto nw=[&](int c,int p){col[n]=c;par[n]=p;deg[n]=0;if(p>=0){deg[n]++;deg[p]++;}return n++;};
   for(int i=m,j=0;i<L;i++,j++){int s=nw(j&1,j?sp[j-1]:-1);sp[j]=s;int c=w[i];if(c==1)nw(col[s]^1,s);else if(c==2)nw(col[s],nw(col[s]^1,s));else if(c==3){int t=nw(col[s]^1,s);nw(col[s],t);nw(col[s],t);}}
   int J=L-m,a=sp[0],r=sp[J-1],size[2]={0,0};for(int v=0;v<n;v++)size[col[v]]++;
   for(int e=0;e<=4;e++){
    int kn[200],k=0,dp[200];kn[k]=r;dp[r]=e;k++;
    if(e==0&&deg[r]==1){int nb=par[r]; if(J==1)nb=-1; /*last letter 0*/ if(nb>=0){kn[k++]=nb;dp[nb]=0;if(deg[nb]==2){int o=par[nb];kn[k++]=o;dp[o]=1;}}}
    for(int ad=0;ad<2;ad++){ // parity of a's depth
     int K=k;kn[K]=a;dp[a]=6+ad;K++;req++;
     int tot=0;bool det=1;
     for(int c=0;c<2;c++){int two=0,odd=0,k2=0,ko=0,s2=0,so=0;for(int v=0;v<n;v++)if(col[v]==c){if(deg[v]==2)two++;else odd++;}
       for(int i=0;i<K;i++){int v=kn[i];if(col[v]!=c)continue;int pl=size[c]-1-dp[v];if(deg[v]==2){k2++;s2+=pl;}else{ko++;so+=pl;}}
       if(k2==two)tot+=s2;else if(ko==odd)tot+=size[c]*(size[c]-1)/2-so;else{det=0;break;}}
     if(det&&((tot-(size[0]-1)*(size[1]-1))&1)){excl++;if(excl<6){printf("EXCLUDED m=%d e=%d ad=%d word ",m,e,ad);for(int i=0;i<L;i++)printf("%d",w[i]);puts("");}}
    }}}
 }
 printf("L=%d: %ld mixed words, %ld requests, %ld excluded\n",L,words,req,excl);}
