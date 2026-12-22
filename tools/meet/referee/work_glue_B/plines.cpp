// plines [-first] [-max NODES] [-t THREADS] : rooted trees (parenthesis codes, optional tag in front) on stdin.
// Lists every graceful line with the root on slot 0, longest bracket first, each line once up to symmetry of the rooted tree.
// -rs R: first R random restarts of MAXN nodes each (choices taken in random order), then the full search unless -nofull.
// -one: once a tag has a hit, its other trees are skipped.
// Output: tag code lines plines complete(1/0) most-classes-served nclasses first-P-line(labels in code order)
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef unsigned long long U;
bool FIRST=0;U MAXN=~0ull;int RS=0;bool NOFULL=0,ONE=0;
struct S{int n;vector<int>par,cls,leaf;vector<vector<int>>ch,adj;vector<string>cd;vector<int>twinprev;// previous sibling with the same code
 int lab[64],at[64],cnt[64];U used=0,nodes=0,lines=0,plines=0;bool stop=0,cut=0;int best=0,nc=0;vector<int>w,ord;U rg=0,lim=MAXN;U rnd(){rg^=rg<<13;rg^=rg>>7;rg^=rg<<17;return rg;}
 void init(const string&s){vector<int>st;for(char c:s){if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();}
  n=par.size();ch.resize(n);adj.resize(n);cd.resize(n);twinprev.assign(n,-1);for(int v=1;v<n;v++){ch[par[v]].push_back(v);adj[v].push_back(par[v]);adj[par[v]].push_back(v);}
  for(int v=n-1;v>=0;v--){vector<string>c;for(int u:ch[v])c.push_back(cd[u]);sort(c.begin(),c.end());cd[v]="(";for(auto&x:c)cd[v]+=x;cd[v]+=")";
   map<string,int>l;for(int u:ch[v]){if(l.count(cd[u]))twinprev[u]=l[cd[u]];l[cd[u]]=u;}}
  map<pair<int,string>,int>id;cls.assign(n,0);vector<int>o(n,0);for(int v=1;v<n;v++){auto k=make_pair(o[par[v]],cd[v]);if(!id.count(k))id[k]=id.size()+1;o[v]=id[k];}
  map<int,int>r;for(int v=1;v<n;v++)if(ch[v].empty()){leaf.push_back(v);if(!r.count(o[v]))r[o[v]]=r.size();cls[v]=r[o[v]];}nc=r.size();
  memset(lab,-1,sizeof lab);memset(at,-1,sizeof at);memset(cnt,0,sizeof cnt);}
 bool ok(int y){for(int a=y;a>0;a=par[a])if(!cnt[a]&&twinprev[a]>=0){int t=twinprev[a];if(!cnt[t])return 0;}return 1;}
 // put y on label q; lengths to labelled neighbours must be new. returns mask of new lengths or 0 on failure
 U put(int y,int q){U m=0;for(int z:adj[y])if(lab[z]>=0){U b=1ull<<abs(lab[z]-q);if((used|m)&b)return 0;m|=b;}lab[y]=q;at[q]=y;used|=m;for(int a=y;a>=0;a=par[a])cnt[a]++;return m;}
 void rem(int y,int q,U m){lab[y]=-1;at[q]=-1;used&=~m;for(int a=y;a>=0;a=par[a])cnt[a]--;}
 bool gr(int x,int y){U m=0;for(int v=1;v<n;v++){if(v==x||v==y)continue;int a=lab[v],b=lab[par[v]];if(a>b)swap(a,b);int d=b-a;if(x>=0&&a<lab[x]&&lab[x]<b)d--;if(y>=0&&a<lab[y]&&lab[y]<b)d--;if(m>>d&1)return 0;m|=1ull<<d;}return 1;}
 void full(){lines++;U sv=0;vector<char>al(leaf.size());for(size_t i=0;i<leaf.size();i++)if((al[i]=gr(leaf[i],-1)))sv|=1ull<<cls[leaf[i]];
  for(size_t i=0;i<leaf.size();i++)if(!al[i])for(size_t j=i+1;j<leaf.size();j++)if(!al[j]){U b=(1ull<<cls[leaf[i]])|(1ull<<cls[leaf[j]]);if((sv&b)!=b&&gr(leaf[i],leaf[j]))sv|=b;}
  int k=__builtin_popcountll(sv);best=max(best,k);if(k==nc){if(!plines++)w.assign(lab,lab+n);if(FIRST)stop=1;}}
 void rec(int d){if(stop)return;if(++nodes>lim){stop=cut=1;return;}while(d&&used>>d&1)d--;if(!d){full();return;}
  int I=n-d,o0=rg?rnd()%I:0,st=rg&&(rnd()&1)?I-1:1;for(int ii=0;ii<I;ii++){int i=(o0+(long)ii*st)%I;int a=at[i],b=at[i+d];if(a>=0&&b>=0)continue;
   if(a>=0||b>=0){int x=a>=0?a:b,q=a>=0?i+d:i;for(int y:adj[x])if(lab[y]<0&&ok(y)){U m=put(y,q);if(m){rec(d-1);rem(y,q,m);if(stop)return;}}}
   else for(int yy=0;yy<n-1;yy++){int y=ord[yy],x=par[y];if(lab[y]>=0||lab[x]>=0)continue;
    for(int o=0;o<2;o++){int p=o?i:i+d,q=o?i+d:i;if(!ok(x))break;// x first, then y
     U m1=0;{bool bad=0;for(int z:adj[x])if(lab[z]>=0){U t=1ull<<abs(lab[z]-p);if(((used|m1)&t)||abs(lab[z]-p)==d){bad=1;break;}m1|=t;}if(bad)continue;}
     lab[x]=p;at[p]=x;used|=m1;for(int c=x;c>=0;c=par[c])cnt[c]++;
     if(ok(y)){U m=put(y,q);if(m){rec(d-1);rem(y,q,m);}}
     rem(x,p,m1);if(stop)return;}}}}
 void run(){if(ord.empty())for(int i=1;i<n;i++)ord.push_back(i);lab[0]=0;at[0]=0;cnt[0]=1;rec(n-1);}
 void all(){for(int v=1;v<n;v++)ord.push_back(v);for(int r=0;r<RS;r++){rg=0x9E3779B97F4A7C15ull*(r+1)+n;for(int k=n-2;k>0;k--)swap(ord[k],ord[rnd()%(k+1)]);for(auto&x:adj)if(x.size()>1)for(int k=x.size()-1;k>0;k--)swap(x[k],x[rnd()%(k+1)]);nodes=0;stop=cut=0;run();if(!w.empty())return;}
  if(RS&&NOFULL)return;rg=0;if(RS){nodes=0;stop=cut=0;lim=~0ull;lines=plines=0;run();}else run();}
};
int main(int c,char**a){int T=4;for(int i=1;i<c;i++){string s=a[i];if(s=="-first")FIRST=1;if(s=="-max")MAXN=atoll(a[++i]);if(s=="-rs")RS=atoi(a[++i]);if(s=="-one")ONE=1;if(s=="-nofull")NOFULL=1;if(s=="-t")T=atoi(a[++i]);}
 vector<pair<string,string>>I;string l;while(getline(cin,l)){size_t k=l.rfind(' ');if(l.empty())continue;I.push_back(k==string::npos?make_pair(string("-"),l):make_pair(l.substr(0,k),l.substr(k+1)));}
 vector<string>O(I.size());atomic<size_t>nx{0};mutex mx;set<string>got;size_t pr=0;vector<char>dn(I.size());vector<thread>th;for(int t=0;t<T;t++)th.emplace_back([&]{size_t i;while((i=nx++)<I.size()){{lock_guard<mutex>g(mx);if(ONE&&got.count(I[i].first)){dn[i]=1;O[i]=I[i].first+" skipped";while(pr<I.size()&&dn[pr])puts(O[pr++].c_str());continue;}}S s;s.init(I[i].second);if(s.n>1)s.all();
  ostringstream o;o<<I[i].first<<' '<<I[i].second<<' '<<s.lines<<' '<<s.plines<<' '<<!s.cut<<' '<<s.best<<' '<<s.nc<<' ';if(s.w.empty())o<<'-';else for(size_t j=0;j<s.w.size();j++)o<<(j?",":"")<<s.w[j];
  lock_guard<mutex>g(mx);if(s.plines)got.insert(I[i].first);O[i]=o.str();dn[i]=1;while(pr<I.size()&&dn[pr])puts(O[pr++].c_str());fflush(stdout);}});for(auto&t:th)t.join();}
