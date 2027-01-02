// One spare leaf at the root. L(T) = graceful labellings of T + one leaf at the root with 0 on the root (copies counted). All rooted trees, to N nodes with the leaf: n L(planted T) >= L(T)?  L(T v S) >= L(T) L(S)?  Run: ./spare 14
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

 auto L=[&](int n,const string&s){return get(n+1,glue(s,"(())"));};
 for(int n=1;n<=N-2;n++){double w=9e9,w1=9e9;string ws,w1s;long zero=0,eq=0,below=0;for(auto&s:A[n]){double a=L(n,s),b=L(n+1,"("+s+")");if(!b)zero++;double r=b*n/a;if(r<1)below++;if(r==1)eq++;if(r<w)w=r,ws=s;if(!get(n,s)&&r<w1)w1=r,w1s=s;}
  printf("plant n=%d trees %zu: L=0 %ld; L(plant)*n/L(T): below1 %ld equal %ld least %.3f %s ; where Z(T)=0 least %.3f %s\n",n,A[n].size(),zero,below,eq,w,ws.c_str(),w1,w1s.c_str());}
 for(int n=3;n<=N-1;n++){long t=0,b0=0,eq=0;double w=9e9;string ws;for(int a=2;a<=n+1-a;a++){int b=n+1-a;for(auto&s:A[a])for(auto&u:A[b]){if(a==b&&u<s)continue;t++;double r=L(n,glue(s,u))/(L(a,s)*L(b,u));if(r<1){b0++;if(b0<4)printf("  below %s v %s %.3f\n",s.c_str(),u.c_str(),r);}if(r<w)w=r,ws=s+" v "+u;}}
  printf("glue n=%d pairs %ld below %ld least %.3f %s\n",n,t,b0,w,ws.c_str());}}
