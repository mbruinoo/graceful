// gmet.cpp: which numbers (a,b) the first and last spine node take in some graceful labelling (complete search, largest difference first).
// stdin: words as for met.cpp.  stdout: word n one, then n*n (or n) characters 1 met, 0 impossible, ? budget used up.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std;
struct G{int n=0;vector<vector<int>> ad;vector<int> tw,lab,at;vector<char> dn;long left;
 int nw(int p){int x=n++;ad.push_back({});tw.push_back(-1);if(p>=0){ad[p].push_back(x);ad[x].push_back(p);}return x;}
 bool put(int x,int v,int d,vector<int>&un){if(at[v]>=0||(tw[x]>=0&&lab[tw[x]]<0))return false;lab[x]=v;at[v]=x;un.push_back(~x);for(int y:ad[x])if(lab[y]>=0){int e=abs(v-lab[y]);if(e>d||dn[e])return false;dn[e]=1;un.push_back(e);}return true;}
 void undo(vector<int>&un){for(;!un.empty();un.pop_back()){int e=un.back();if(e<0){int x=~e;at[lab[x]]=-1;lab[x]=-1;}else dn[e]=0;}}
 int rec(int d){while(d&&dn[d])d--;if(!d)return 1;if(--left<0)return -1;vector<int> un;int res=0;
  auto tryit=[&](int x,int v,int y,int w){bool ok=put(x,v,d,un)&&(y<0||put(y,w,d,un))&&dn[d];int z=ok?rec(d-1):0;undo(un);return z;};
  for(int v=0;v+d<n;v++){int a=at[v],b=at[v+d];if(a>=0&&b>=0)continue;
   if(a>=0){for(int y:ad[a])if(lab[y]<0){int z=tryit(y,v+d,-1,0);if(z)return z;}}
   else if(b>=0){for(int y:ad[b])if(lab[y]<0){int z=tryit(y,v,-1,0);if(z)return z;}}
   else for(int x=0;x<n;x++)if(lab[x]<0)for(int y:ad[x])if(lab[y]<0){int z=tryit(x,v,y,v+d);if(z)return z;}}
  return res;}
 int solve(int f,int a,int e,int b,long budget){lab.assign(n,-1);at.assign(n,-1);dn.assign(n,0);vector<int> un;
  int sv1=tw[f],sv2=tw[e];(void)sv1;(void)sv2;if(!put(f,a,n-1,un))return 0;if(e!=f&&!put(e,b,n-1,un))return 0;left=budget;return rec(n-1);}};
int main(int c,char**v){long budget=c>1?atol(v[1]):3000000;vector<string> W;string s;while(cin>>s)W.push_back(s);vector<string> out(W.size());atomic<int> nx(0);
 auto work=[&](){for(;;){int id=nx++;if(id>=(int)W.size())return;const string&w=W[id];G g;int prev=-1,f=-1,e=-1;stringstream ss(w);string L;
  while(getline(ss,L,'|')){int sp=g.nw(prev);if(f<0)f=sp;e=sp;prev=sp;if(L=="-")continue;sort(L.begin(),L.end());int last=-1;char lc=0;
   for(char ch:L){int m=g.nw(sp);if(ch==lc)g.tw[m]=last;last=m;lc=ch;int pl=-1;for(int k=0;k<ch-'0';k++){int x=g.nw(m);if(pl>=0)g.tw[x]=pl;pl=x;}}}
  int n=g.n;bool one=f==e;vector<char> r(one?n:n*n,0);
  for(int a=0;a<n;a++)for(int b=0;b<(one?1:n);b++){int k=a*(one?1:n)+b;if(r[k])continue;int z=(!one&&a==b)?0:g.solve(f,a,e,one?a:b,budget);char ch=z==1?'1':z==0?'0':'?';r[k]=ch;r[(n-1-a)*(one?1:n)+(one?0:n-1-b)]=ch;}
  out[id]=w+" "+to_string(n)+" "+to_string((int)one)+" "+string(r.begin(),r.end());}};
 vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work);for(auto&x:h)x.join();for(auto&x:out)puts(x.c_str());}
