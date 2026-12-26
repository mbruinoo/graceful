// Referee A: can b(L) = 8 or 9 in Lemma A?  All irregular words  L + tail, |L| = m letters given on the command line pattern set: every L of 5..7 letters with b(L) >= 8, every tail of T letters, all p,q>=3,
// with letters 2..m of L bad and light, and the first letter good or heavy.
#include <bits/stdc++.h>
using namespace std;int N,M;int l[40],a[41],b[41],s0;map<int,long> hit;map<int,string> ex;
bool irr(int i){if(i>=2&&!l[i]&&!l[i-1]&&!l[i-2])return false;if(i>=5){bool o=true,t=true;for(int j=0;j<6;j++){o&=l[i-j]==1;t&=l[i-j]!=1&&(j==0||l[i-j]!=l[i-j+1]);}if(o||t)return false;}return true;}
void test(){for(int p=3;p<=a[N]-a[M-1]-1;p++){int we[8];bool ex_=true;for(int i=0;i<M;i++){int j=i+1;while(j<=N&&a[j]-a[i]<=p)j++;if(j>N){ex_=false;break;}we[i]=j;}if(!ex_)break;
    int lo=3;for(int i=1;i<M;i++)lo=max(lo,b[we[i]]-b[i]); // light
    for(int q=lo;q<=lo+3;q++){auto good=[&](int i){for(int j=i+1;j<=we[i];j++)if(a[j]-a[i]==p&&b[j]-b[i]<=q-1)return true;return false;};bool bad=true;for(int i=1;i<M&&bad;i++)bad=!good(i);if(!bad)continue;if(!good(0)&&b[we[0]]-b[0]<=q)continue;
      int B=b[M];if(!hit[B]++){string s;for(int i=0;i<N;i++)s+=char('0'+l[i]);ex[B]=s+" side "+to_string(s0)+" p"+to_string(p)+" q"+to_string(q)+" letters in L "+to_string(M);}}}}
void rec(int i,int minb){if(i==M&&b[M]<minb)return;if(i==N){test();return;}for(int x=0;x<3;x++){l[i]=x;if(!irr(i))continue;int s=s0^(i&1),o=x==2?2:1,t=x?1:0;a[i+1]=a[i]+(s?t:o);b[i+1]=b[i]+(s?o:t);rec(i+1,minb);}}
int main(int c,char**v){int T=atoi(v[1]),minb=atoi(v[2]);for(M=1;M<=7;M++)for(s0=0;s0<2;s0++){N=M+T;a[0]=b[0]=0;rec(0,minb);}printf("tail %d letters\n",T);for(auto&x:hit)printf("b(L)=%d: %ld  %s\n",x.first,x.second,ex[x.first].c_str());if(hit.empty())puts("none");}
