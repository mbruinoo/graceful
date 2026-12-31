// own final check: only the edges and the wanted tree (stretches with labels of their ends and lengths)
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int main(int c,char**v){string b=v[1]; ifstream t(b+".txt"); ll N,m; t>>N>>m; vector<array<ll,3>> S(m); for(auto&s:S) t>>s[0]>>s[1]>>s[2];
 vector<ll> e(2*N); FILE*f=fopen((b+".bin").c_str(),"rb"); if((ll)fread(e.data(),8,2*N,f)!=2*N||fgetc(f)!=EOF){puts("WRONG count");return 1;}
 vector<char> len(N+1,0); vector<int> d(N+1,0); ll mx=-1,mn=N+1;
 for(ll i=0;i<N;i++){ll x=e[2*i],y=e[2*i+1]; if(x<0||y>N||y<=x||len[y-x]++){puts("WRONG length");return 1;} d[x]++;d[y]++; mx=max(mx,x);mn=min(mn,y);}
 if(mx>=mn){puts("WRONG not alpha");return 1;}
 vector<ll> p(N+2,0); for(ll i=0;i<=N;i++)p[i+1]=p[i]+d[i]; vector<ll> q(p.begin(),p.end()-1),a(2*N);
 for(ll i=0;i<N;i++){a[q[e[2*i]]++]=e[2*i+1];a[q[e[2*i+1]]++]=e[2*i];}
 multiset<array<ll,3>> G,W; for(auto s:S){if(s[0]>s[1])swap(s[0],s[1]);W.insert(s);}
 ll tot=0,vis=0; for(ll i=0;i<=N;i++){ if(!d[i]){puts("WRONG unused");return 1;} if(d[i]==2)continue; vis++; for(ll j=p[i];j<p[i+1];j++){ll pr=i,x=a[j],n=1; while(d[x]==2){ll y=a[p[x]]==pr?a[p[x]+1]:a[p[x]];pr=x;x=y;n++;} if(i<x)G.insert({i,x,n}),tot+=n;}}
 puts(G==W&&tot==N?"right: every number and length once, alpha, the given tree":"WRONG tree"); }
