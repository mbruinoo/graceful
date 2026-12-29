// find.cpp: the table of starts (LONG_ARMS_SHORT.md). usage: ./find 8 4 1,0,2,3 v > starts.txt
// For every start: a shortest prefix P with an alpha-labelling of u+P, u on place c, x (last spine node) at a depth in XD.
#include <bits/stdc++.h>
using namespace std;
struct Tr{int n;vector<int>col,par;vector<pair<int,int>>E;vector<vector<int>>inc;int x,sz[2];};
static Tr make(const string&w){Tr t;t.col={0};int s=1,last=0;for(char ch:w){int v=t.col.size();t.col.push_back(s);t.E.push_back({last,v});last=v;int l=ch-'0';if(l){int m=t.col.size();t.col.push_back(1-s);t.E.push_back({v,m});for(int k=1;k<l;k++){t.E.push_back({m,(int)t.col.size()});t.col.push_back(s);}}s^=1;}
  t.x=last;t.n=t.col.size();t.sz[0]=count(t.col.begin(),t.col.end(),0);t.sz[1]=t.n-t.sz[0];t.inc.resize(t.n);for(int i=0;i<t.E.size();i++){t.inc[t.E[i].first].push_back(i);t.inc[t.E[i].second].push_back(i);}return t;}
static const Tr*T;static int pl[128];static bool at[2][128],usd[256];static long budget;static mt19937 rng(1);
static bool put(int v,int p,int s,int*got,int&m){pl[v]=p;at[T->col[v]][p]=1;for(int e:T->inc[v]){int o=T->E[e].first^T->E[e].second^v;if(pl[o]<0)continue;int q=p+pl[o];if(q>s||usd[q])return false;usd[q]=1;got[m++]=q;}return true;}
static void unput(int v){if(pl[v]>=0){at[T->col[v]][pl[v]]=0;pl[v]=-1;}}
static bool rec(int s){while(s>=0&&usd[s])s--;if(s<0)return true;if(--budget<0)return false;
  vector<array<int,4>>o;for(auto&e:T->E){int u=e.first,v=e.second;if(T->col[u])swap(u,v);int a=pl[u],b=pl[v];if(a>=0&&b>=0)continue;
    if(a>=0){int y=s-a;if(y>=0&&y<T->sz[1]&&!at[1][y])o.push_back({v,y,-1,0});}else if(b>=0){int x=s-b;if(x>=0&&x<T->sz[0]&&!at[0][x])o.push_back({u,x,-1,0});}
    else for(int x=max(0,s-T->sz[1]+1);x<T->sz[0]&&x<=s;x++)if(!at[0][x]&&!at[1][s-x])o.push_back({u,x,v,s-x});}
  shuffle(o.begin(),o.end(),rng);
  for(auto&c:o){int got[64],m=0;bool ok=put(c[0],c[1],s,got,m)&&(c[2]<0||put(c[2],c[3],s,got,m));
    if(ok&&usd[s]&&rec(s-1))return true;for(int i=0;i<m;i++)usd[got[i]]=0;unput(c[0]);if(c[2]>=0)unput(c[2]);if(budget<0)return false;}
  return false;}
// 1 found, 0 none, -1 gave up
static int solve(const Tr&t,const vector<pair<int,int>>&fix,long b){T=&t;memset(pl,-1,sizeof pl);memset(at,0,sizeof at);memset(usd,0,sizeof usd);budget=b;int got[64],m=0;
  for(auto&f:fix)if(!put(f.first,f.second,t.n-2,got,m))return 0;bool r=rec(t.n-2);return r?1:(budget<0?-1:0);}
int main(int c,char**v){int L=atoi(v[1]),C=atoi(v[2]),verbose=c>4;vector<int>XD;{stringstream ss(v[3]);string a;while(getline(ss,a,','))XD.push_back(atoi(a.c_str()));}
  map<int,int>len,dep;long found=0,unc=0,gave=0;vector<string>ex;
  function<void(string)>dfs=[&](string p){if(p.size()){Tr t=make(p);if(C<t.sz[0]){for(int xd:XD){int cx=t.col[t.x],xp=t.sz[cx]-1-xd;if(xp<0||(cx==0&&xp==C))continue;
          int r=solve(t,{{0,C},{t.x,xp}},30000);if(r<0)r=solve(t,{{0,C},{t.x,xp}},30000);if(r<0)gave++;
          if(r==1){found++;len[p.size()]++;dep[xd]++;if(verbose){printf("%s %d %d",p.c_str(),C,xd);for(int i=0;i<t.n;i++)printf(" %d",pl[i]);puts("");}return;}}}
      if((int)p.size()==L){unc++;if(ex.size()<10)ex.push_back(p);return;}}
    for(char ch='0';ch<='3';ch++){string q=p+ch;if(q.find("000")!=string::npos)continue;dfs(q);}};
  dfs("");fprintf(stderr,"L<=%d u on %d x depth in %s: prefixes %ld, uncovered %ld, searches given up %ld; by length:",L,C,v[3],found,unc,gave);for(auto&a:len)fprintf(stderr," %d:%d",a.first,a.second);fprintf(stderr,"; depths:");for(auto&a:dep)fprintf(stderr," %d:%d",a.first,a.second);for(auto&s:ex)fprintf(stderr," [%s]",s.c_str());fprintf(stderr,"\n");}
