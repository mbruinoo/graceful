// per (T', orbit of p): how often each state of (line, p) occurs.  ./feat n F -> "code state:count ..." ; marked pairs (line, node of the orbit)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;int n,N,F;
string code(vector<vector<int>>&a,int u,int par,int m){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,m));sort(c.begin(),c.end());string s=u==m?"[":"(";for(auto&x:c)s+=x;return s+(u==m?"]":")");}
map<string,map<long,int>>M;int lo[17];int p[17];int f(int x){while(p[x]!=x)x=p[x];return x;}
void leaf(){vector<vector<int>>a(n);for(int l=1;l<=N;l++){a[lo[l]].push_back(lo[l]+l);a[lo[l]+l].push_back(lo[l]);}int c[18]={0},s[18]={0};for(int g=1;g<=N;g++){int k=0;bool e=false,b=true;for(int l=N;l>=1;l--){bool o=lo[l]<g&&lo[l]+l>=g;if(o){k++;if(e)b=false;}else e=true;}c[g]=k;s[g]=b;}
 for(int q=1;q<n;q++){long st=q;int ins=0;unsigned nb=0;for(int g=1;g<=N;g++)if(s[g])ins+=(g-(N-c[g]+1)==q)+(g+N-c[g]==q);int mx=0,mn=99;for(int w:a[q]){mx=max(mx,abs(w-q));mn=min(mn,abs(w-q));nb|=1u<<abs(w-q);}
  if(F==2)st=st*8+ins;if(F==3)st=(st*16+mx)*16+mn;if(F==4)st=(st*16+c[q])*16+(q<N?c[q+1]:0);if(F==5)st=st*16+a[q].size();if(F==6)st=((st*16+a[q].size())*16+mx)*8+ins;if(F==7)st=ins;
  M[code(a,0,-1,q)][st]++;}}
void rec(int l){if(!l){leaf();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}
int main(int c,char**v){n=atoi(v[1]);N=n-1;F=atoi(v[2]);iota(p,p+17,0);rec(N);for(auto&e:M){printf("%s",e.first.c_str());for(auto&x:e.second)printf(" %ld:%d",x.first,x.second);puts("");}}
