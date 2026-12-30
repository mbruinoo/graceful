// all graceful labellings of one tree; for each, is there a slicing order with: leaves of each star consecutive,
// rest lengths at most 2 blocks, and (optionally) length 1 in every rest that has edges. usage: ./nobrute n edges...
#include <bits/stdc++.h>
using namespace std; int n; vector<int> g[64]; int f[64],par[64],ord_[64]; bool U[64],L_[64]; long long tot,s_ok,s1_ok;
int far(int s,unsigned long long in,int*d){int q[64],h=0,t=0;for(int i=0;i<n;i++)d[i]=-1;d[s]=0;q[t++]=s;while(h<t){int v=q[h++];for(int w:g[v])if(in>>w&1&&d[w]<0){d[w]=d[v]+1;q[t++]=w;}}return q[t-1];}
int runs(unsigned long long x){return __builtin_popcountll(x&~(x<<1));}
bool rec(unsigned long long in,bool one){int da[64],db[64];int a=far(__builtin_ctzll(in),in,da);int b=far(a,in,da);int D=da[b];if(D<=2)return true;far(b,in,db);
 unsigned long long C=0;for(int v=0;v<n;v++)if(in>>v&1&&(da[v]==D||db[v]==D))for(int w:g[v])if(in>>w&1)C|=1ULL<<w;
 for(int c=0;c<n;c++)if(C>>c&1){unsigned long long S=1ULL<<c,N=0;for(int w:g[c])if(in>>w&1){int deg=0;for(int x:g[w])deg+=in>>x&1;if(deg==1){S|=1ULL<<w;N|=1ULL<<f[w];}}
  if(runs(N)!=1)continue;unsigned long long R=in&~S,E=0;for(int v=0;v<n;v++)if(R>>v&1)for(int w:g[v])if(w>v&&R>>w&1)E|=1ULL<<abs(f[v]-f[w]);
  if(runs(E)>2)continue;if(one&&E&&!(E&2))continue;if(rec(R,one))return true;}
 return false;}
void go(int i){if(i==n){tot++;unsigned long long all=(1ULL<<n)-1;if(!s_ok||tot<0)s_ok+=rec(all,false);if(!s1_ok)s1_ok+=rec(all,true);return;}
 int v=ord_[i];for(int x=0;x<n;x++){if(U[x])continue;int l=0;if(i){l=abs(x-f[par[v]]);if(L_[l])continue;L_[l]=1;}U[x]=1;f[v]=x;go(i+1);U[x]=0;if(i)L_[l]=0;}}
int main(int c,char**v){n=atoi(v[1]);for(int i=2;i+1<c;i+=2){int a=atoi(v[i]),b=atoi(v[i+1]);g[a].push_back(b);g[b].push_back(a);}
 int k=1;ord_[0]=0;par[0]=-1;for(int h=0;h<k;h++)for(int w:g[ord_[h]])if(w!=par[ord_[h]]){par[w]=ord_[h];ord_[k++]=w;}
 go(0);printf("graceful labellings %lld, rule S possible %d, with length 1 staying %d\n",tot,s_ok>0,s1_ok>0);}
