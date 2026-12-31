// beam search for the start.  mode 0: double star (u low 0, v high 0). mode 1: u low 0, x high 0, y low k (single edge x-y)
#include <bits/stdc++.h>
using namespace std; mt19937_64 R; double U(){return (R()>>11)*0x1p-53;}
struct St{ vector<char> F[2],S; int s; double sc; vector<array<int,2>> h; };
int main(int c,char**v){int D=atoi(v[1]),Z=atoi(v[2]),B=atoi(v[3]),mode=atoi(v[4]);R.seed(atoi(v[5])); int W=3*Z+50; vector<St> A;
 auto fresh=[&](){St a;a.F[0].assign(W,1);a.F[1]=a.F[0];a.S.assign(W,1);a.F[0][0]=0;a.S[0]=0;a.F[1][0]=0;a.s=0;a.sc=0;return a;};
 if(mode==0){St a=fresh(); for(int k=1;k<D;k++){a.F[1][k]=0;a.S[k]=0;a.F[0][D-1+k]=0;a.S[D-1+k]=0;} A.push_back(a);}
 else for(int k=1;k<=2*D;k++){St a=fresh(); for(int j=1;j<k;j++){a.F[1][j]=0;a.S[j]=0;} a.F[0][k]=0;a.S[k]=0; A.push_back(a);}
 auto adv=[&](St&a){while(!a.S[a.s])a.s++;}; for(auto&a:A)adv(a);
 double al=2.0*D/3; int best=0; 
 for(int st=0;st<100000;st++){ vector<St> N; for(auto&a:A) for(int t=0;t<12;t++){ int s=a.s; int sd=R()&1; int i; { int q=R()%4; int f=0; for(i=0;i<=s;i++) if(a.F[sd][i]&&a.F[!sd][s-i]){ if(f++==q)break; } if(i>s)continue; }
     double p=U()<.3?0:U()*.5; vector<int> xs{s}; for(int x=s+1;x<s+5*D&&(int)xs.size()<D;x++) if(a.S[x]&&a.F[!sd][x-i]&&U()>=p)xs.push_back(x); if((int)xs.size()<D)continue;
     St b=a; b.F[sd][i]=0; bool bad=false; for(int x:xs){ if(!b.F[!sd][x-i])bad=true; b.S[x]=0;b.F[!sd][x-i]=0;} if(bad)continue; adv(b); b.h.push_back({sd?-i-1:i,(int)xs.back()}); 
     // score: for the next sums, count available pairs with small hub
     double sc=0; int cn=0; for(int x=b.s;x<b.s+3*D;x++) if(b.S[x]){ int o=0; int lim=x*0.45+2; for(int j=0;j<=min(x,lim);j++)o+=(b.F[0][j]&&b.F[1][x-j])+(b.F[1][j]&&b.F[0][x-j]); sc-=1.0/(o+.3)*(x==b.s?3:1); cn++; if(!o)sc-=3; } int us=0,su=0; for(int x=b.s;x<b.s+5*D;x++)us+=!b.S[x]; b.sc=sc-0.02*us-0.0*su; N.push_back(b);}
   if(N.empty())break; sort(N.begin(),N.end(),[](const St&a,const St&b){return a.sc>b.sc;}); // compare same number of hubs
   vector<St> K; set<long long> seen; for(auto&b:N){ long long h=0; for(int x=0;x<W;x++)h=h*1000003+b.F[0][x]*2+b.F[1][x]*3+b.S[x]; if(seen.insert(h).second)K.push_back(b); if((int)K.size()>=B)break;} A=K; for(auto&a:A)if(a.s>best){best=a.s;} if(best>Z){printf("D=%d mode %d reached %d: ",D,mode,best); for(auto&a:A)if(a.s==best){for(int j=0;j<14&&j<(int)a.h.size();j++)printf("%d ",a.h[j][0]);break;} puts("");return 0;} }
 printf("D=%d mode %d best %d\n",D,mode,best);}
