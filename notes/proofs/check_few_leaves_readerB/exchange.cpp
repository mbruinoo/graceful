// Lemma 7 of leafy_ends_B (the repair of sums), carried out digit by digit.  Own program of reader B, 1 Jan 2027.
// stdin: t r seed, then r lines "a b" (hats).  A number is t characters (cell values 0..26 as 'a'+v, lowest first), then the top digit.
// stdout: one line per exchange: x1 y1 ... x6 y6 (the six base edges taken out).  In each cell a random allowed choice, not the page's rule.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; int t; mt19937_64 R;
V rd(const string&s){V v(t+1);for(int i=0;i<t;i++)v[i]=s[i]-'a';v[t]=s[t]-'0';return v;}
string wr(const V&v){string s(t+1,' ');for(int i=0;i<t;i++)s[i]='a'+v[i];s[t]='0'+v[t];return s;}
V comb(const V&B,const V&H,const V&A){V g(t+1);int c=0;for(int i=0;i<=t;i++){int q=i<t?27:9,x=B[i]+H[i]-A[i]+c;c=0;while(x<0)x+=q,c--;while(x>=q)x-=q,c++;g[i]=x;}if(c){fprintf(stderr,"range\n");exit(2);}return g;}
V near_(const V&a,int keep){V v(t+1);for(int i=0;i<=t;i++)v[i]=i>=t+1-keep?a[i]:R()%27;return v;}
inline int fl(int x,int m){return x>=0?x/m:-((-x+m-1)/m);}
inline pair<int,int> sp(int p){int lo=max(0,p-4),hi=min(8,p+4),x=lo+R()%(hi-lo+1);return {x,p+4-x};}
int main(){ios::sync_with_stdio(0);int r;unsigned long long seed;cin>>t>>r>>seed;R.seed(seed);vector<V>a(r),b(r);string s,u;
 for(int i=0;i<r;i++){cin>>s>>u;a[i]=rd(s);b[i]=rd(u);}
 int n=2*r;V mid(t+1,13);mid[t]=4;vector<V>z(r),w(n);for(auto&x:w)x=near_(mid,7);for(int i=0;i<r;i++)z[i]=near_(a[i],7);
 V B=near_(mid,7),B0=B;
 for(int j=0;j<n;j++)for(int sps=0;sps<2;sps++){V A,H;if(!sps){A=j<r?a[j]:z[j-r];H=j<r?z[j]:b[j-r];}else{A=w[j];H=w[(j+n-1)%n];}
  V G=comb(B,H,A);V X[6],Y[6];for(auto&v:X)v.assign(t+1,0);for(auto&v:Y)v.assign(t+1,0);
  int ky=0,km=0,kA=0,kr=0,ks=0,kG=0;
  for(int i=0;i<=t;i++){int p=A[i]%9,pb=B[i]%9,ph=H[i]%9,pg=G[i]%9;bool ok=false;
   for(long it=0;it<4000000&&!ok;it++){auto e1=sp(pb),e2=sp(ph);int v=e1.first+e2.second-4+ky,y=((v%9)+9)%9,cy=fl(v,9);v=e2.first+e1.second-4+km;int m=((v%9)+9)%9,cm=fl(v,9);
    if(i==t&&(cy||cm))continue;
    auto e3=sp(y);int d=R()%9;auto e4=sp(d);v=e3.first+e4.second-4+kA;if(((v-p)%9)!=0)continue;int cA=fl(v,9);v=e4.first+e3.second-4+kr;int q=((v%9)+9)%9,cr=fl(v,9);
    auto e5=sp(q),e6=sp(m);v=e5.first+e6.second-4+ks;if((v-d)%9)continue;int cs=fl(v,9);v=e6.first+e5.second-4+kG;if((v-pg)%9){fprintf(stderr,"G\n");exit(3);}int cG=fl(v,9);
    if(i==t){if(cA||cr||cs||cG)continue;}else if((cm+cr-cy-cs)%3)continue;
    pair<int,int>e[6]={e1,e2,e3,e4,e5,e6};for(int k=0;k<6;k++)X[k][i]=e[k].first,Y[k][i]=e[k].second;ky=cy;km=cm;kA=cA;kr=cr;ks=cs;kG=cG;ok=true;}
   if(!ok){fprintf(stderr,"stuck\n");exit(4);}
   if(i==t)break;
   auto M=[](int h){int x=(3-h)%3;return pair<int,int>(x,(x+1)%3);};int mA=A[i]/9,mB=B[i]/9,mH=H[i]/9,mG=G[i]/9;auto e1=M(mB),e2=M(mH);
   int v=e1.first+e2.second-1+ky,y=((v%3)+3)%3,cy=fl(v,3);v=e2.first+e1.second-1+km;int m=((v%3)+3)%3,cm=fl(v,3);auto e3=M(y),e6=M(m);bool done=false;
   for(int d=0;d<3&&!done;d++){auto e4=M(d);v=e3.first+e4.second-1+kA;if((v-mA)%3)continue;int cA=fl(v,3);v=e4.first+e3.second-1+kr;int q=((v%3)+3)%3,cr=fl(v,3);auto e5=M(q);
    v=e5.first+e6.second-1+ks;if((v-d)%3)continue;int cs=fl(v,3);v=e6.first+e5.second-1+kG;if((v-mG)%3)continue;int cG=fl(v,3);
    pair<int,int>e[6]={e1,e2,e3,e4,e5,e6};for(int k=0;k<6;k++)X[k][i]+=9*e[k].first,Y[k][i]+=9*e[k].second;ky=cy;km=cm;kA=cA;kr=cr;ks=cs;kG=cG;done=true;}
   if(!done){fprintf(stderr,"mark\n");exit(5);}}
  for(int k=0;k<6;k++)cout<<wr(X[k])<<' '<<wr(Y[k])<<(k<5?' ':'\n');
  B=G;}
 if(B!=B0){fprintf(stderr,"not closed\n");return 6;}
}
