// finite certificate. sums [0,s0) by double star u (low 0) v (high 0); E=[s0,3s0) u {3s0+1} by stars of <=D leaves; used numbers never one an ancestor (floor(x/3^k)) of another
#include <bits/stdc++.h>
using namespace std; mt19937_64 R; double U(){return (R()>>11)*0x1p-53;}
typedef vector<char> V; struct St{ V F[2],S; int s; double sc; vector<vector<int>> h; };
int main(int c,char**v){int D=atoi(v[1]),s0=atoi(v[2]),B=atoi(v[3]);R.seed(atoi(v[4]));int T=atoi(v[5]); int W=3*s0+2; clock_t t0=clock(); int best=0;
 while((clock()-t0)/CLOCKS_PER_SEC<T){
 // F[side][x]=1 if x may be used by E on that side
 vector<St> A; for(int q=0;q<20;q++){St a;a.F[0].assign(W,1);a.F[1]=a.F[0];a.S.assign(W,0);for(int x=s0;x<3*s0;x++)a.S[x]=1;a.S[3*s0+1]=1;
   auto anc=[&](int sd,int x){for(int y=x;;y/=3){a.F[sd][y]=0;if(!y)break;}}; anc(0,0);anc(1,0); vector<int> hu{0,0},hv{1,0}; int mode=q%4; double p=U(); vector<int> as(s0); int cu=0; for(int k=1;k<s0;k++){as[k]=mode==0?(k<=(s0-1)/2):mode==1?(k>(s0-1)/2):mode==2?(U()<p):((k%3)==(int)(R()%3)); cu+=as[k];}
   for(int k=1;k<s0;k++){ if(as[k]){anc(1,k);hu.push_back(k);} else {anc(0,k);hv.push_back(k);} } a.h.push_back(hu);a.h.push_back(hv); a.s=s0;a.sc=0; if(max(cu,s0-1-cu)<=2*D+4)A.push_back(a);}
 while(A.size()){ vector<St> N; for(auto&a:A) for(int t=0;t<10;t++){ int s=a.s; int sd=R()&1,i; {int q=R()%5,f=0; for(i=1;i<=s;i++) if(a.F[sd][i]&&a.F[!sd][s-i]){if(f++==q)break;} if(i>s)continue;}
    double p=U()<.3?0:U()*.5; St b=a; auto use=[&](int side,int x){ for(int y=x;;y/=3){b.F[side][y]=0;if(!y)break;} for(long long lo=x,hi=x;lo<W;lo=3*lo,hi=3*hi+2)for(long long z=lo;z<=hi&&z<W;z++)b.F[side][z]=0; };
    use(sd,i); vector<int> h{sd,i}; for(int x=s;x<W&&(int)h.size()<D+2&&x<s+6*D;x++) if(b.S[x]&&b.F[!sd][x-i]&&(x==s||U()>=p)){ b.S[x]=0; use(!sd,x-i); h.push_back(x-i);} if(b.S[s])continue; int left=0; for(int x=0;x<W;x++)left+=b.S[x]; if((int)h.size()<D+2&&left&&U()<.9)continue; b.h.push_back(h); while(b.s<W&&!b.S[b.s])b.s++; best=max(best,b.s);
    if(b.s>=W){ printf("FOUND D=%d s0=%d\n",D,s0); for(auto&h:b.h){printf("%s %d:",h[0]?"high":"low",h[1]);for(size_t j=2;j<h.size();j++)printf(" %d",h[j]);puts("");} return 0;}
    double sc=0; for(int x=b.s;x<W;x++) if(b.S[x]){int o=0; for(int j=1;j<=x/2;j++)o+=(b.F[0][j]&&b.F[1][x-j])+(b.F[1][j]&&b.F[0][x-j]); sc-=1.0/(o+.3); if(!o)sc-=5;} b.sc=sc-(double)left*0.02+U()*.05; N.push_back(b);}
  sort(N.begin(),N.end(),[](const St&a,const St&b){return a.sc>b.sc;}); if((int)N.size()>B)N.resize(B); A=N; }
 } printf("D=%d s0=%d best %d of %d\n",D,s0,best,W);}
