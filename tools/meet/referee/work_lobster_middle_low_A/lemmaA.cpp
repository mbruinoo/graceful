// Referee A: Lemma A by brute force. All irregular words of N letters, both sides for the first letter, all p,q>=3. Runs L = letters i..e, at most 7 letters, where every letter after i has a light window and is not good.
#include <bits/stdc++.h>
using namespace std;int N;long words=0,runs=0,badmid=0;int mb=0,mn=0,longest=0;int l[32],a[33],b[33];string wb;
void test(){for(int s0=0;s0<2;s0++){a[0]=b[0]=0;for(int i=0;i<N;i++){int s=s0^(i&1),o=l[i]==2?2:1,t=l[i]?1:0;a[i+1]=a[i]+(s?t:o);b[i+1]=b[i]+(s?o:t);}
  for(int p=3;p<a[N];p++){int we[32];for(int i=0;i<N;i++){we[i]=-1;for(int j=i+1;j<=N;j++)if(a[j]-a[i]>p){we[i]=j;break;}}
    for(int q=3;q<=b[N];q++){int run=0; // number of bad light windows ending at e
      for(int e=1;e<N;e++){bool bl=false;if(we[e]>0&&b[we[e]]-b[e]<=q){bl=true;for(int j=e+1;j<=N;j++)if(a[j]-a[e]==p&&b[j]-b[e]<=q-1)bl=false;}
        run=bl?run+1:0;longest=max(longest,run);if(!run)continue;runs++;int i=max(e-run,e-6);if(i<0)i=0;/* i itself arbitrary, letters i+1..e bad and light */
        int B=b[e+1]-b[i],A=a[e+1]-a[i];if(B>mb)mb=B;if(A+B>mn){mn=A+B;wb="";for(int x=i;x<=e;x++)wb+=char('0'+l[x]);}
        for(int x=i+1;x<e;x++){int s=s0^(x&1);if(!((l[x]==2&&s==0)||(l[x]==0&&s==1)))badmid++;}}}}}}
void rec(int i){if(i==N){words++;test();return;}for(int x=0;x<3;x++){l[i]=x;if(i>=2&&!l[i]&&!l[i-1]&&!l[i-2])continue;if(i>=5){bool o=true,t=true;for(int j=0;j<6;j++){o&=l[i-j]==1;t&=l[i-j]!=1&&(j==0||l[i-j]!=l[i-j+1]);}if(o||t)continue;}rec(i+1);}}
int main(int c,char**v){N=atoi(v[1]);rec(0);printf("letters %d words %ld runs %ld; largest b(L) %d (claimed <= 9), largest |L| %d (claimed <= 17) e.g. %s; middle letter not 2 on side 0 or 0 on side 1: %ld; longest run of bad light windows %d\n",N,words,runs,mb,mn,wb.c_str(),badmid,longest);}
