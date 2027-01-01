// Gluing at 0. Z(T,v) = graceful labellings of T with 0 on v (copies counted). All pairs of rooted trees glued at their roots, to n nodes: is Z(glued) >= max(1,Z)*max(1,Z)?
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G; int n; 
map<string,double> Z[20];G g;int par[20];int fnd(int x){while(par[x]!=x)x=par[x];return x;}
string ahu(int v,int p,double&a){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(ahu(w,v,a));sort(c.begin(),c.end());int r=1;for(size_t i=1;i<c.size();i++){r=c[i]==c[i-1]?r+1:1;a*=r;}string s="(";for(auto&t:c)s+=t;return s+")";}
void rec(int d){if(!d){double a=1;string s=ahu(0,-1,a);Z[n][s]+=a;return;}
 for(int i=0;i+d<n;i++){int a=fnd(i),b=fnd(i+d);if(a==b)continue;par[a]=b;g[i].push_back(i+d);g[i+d].push_back(i);rec(d-1);g[i].pop_back();g[i+d].pop_back();par[a]=a;}}
vector<string> kids(const string&s){vector<string>c;int d=0;size_t st=1;for(size_t i=1;i+1<s.size();i++){d+=s[i]=='('?1:-1;if(!d){c.push_back(s.substr(st,i-st+1));st=i+1;}}return c;}
int main(int c,char**v){int N=atoi(v[1]);for(n=1;n<=N;n++){iota(par,par+20,0);g.assign(n,{});rec(n-1);}

 auto glue=[&](const string&s,const string&t){auto c=kids(s),d=kids(t);c.insert(c.end(),d.begin(),d.end());sort(c.begin(),c.end());string q="(";for(auto&x:c)q+=x;return q+")";};

 vector<string> A[20];A[1]={"()"};
 for(int n=2;n<=N;n++){set<string>X;for(auto&s:A[n-1])X.insert("("+s+")");for(int a=2;a<=n+1-a;a++)for(auto&s:A[a])for(auto&u:A[n+1-a])X.insert(glue(s,u));A[n].assign(X.begin(),X.end());}
 auto get=[&](int n,const string&s){auto it=Z[n].find(s);return it==Z[n].end()?0.0:it->second;};
 for(int n=2;n<=N;n++){long t=0,bad=0,z0=0,exc=0,zeros=0,tight=0;vector<string>ex;double w=9e9;string ws;
  for(auto&s:A[n])if(!get(n,s))zeros++;
  for(int a=2;a<=n+1-a;a++){int b=n+1-a;for(auto&s:A[a])for(auto&u:A[b]){if(a==b&&u<s)continue;t++;double p=max(1.,get(a,s))*max(1.,get(b,u));bool z=!get(a,s)||!get(b,u);z0+=z;double r=get(n,glue(s,u));if(r<p){bad++;if(!r)exc++;else ex.push_back(s+" v "+u);}if(r==p)tight++;if(a>2&&r&&r/p<w)w=r/p,ws=s+" v "+u+" "+to_string((long)r);}}
  printf("n=%d rooted %zu with no 0 at root %ld; pairs %ld (one factor zero %ld): below %ld, of these result zero %ld; tight %ld; least ratio, both parts 3+ nodes: %.2f %s\n",n,A[n].size(),zeros,t,z0,bad,exc,tight,w,ws.c_str());for(size_t i=0;i<ex.size()&&i<6;i++)printf("   nonzero but below: %s\n",ex[i].c_str());}}
