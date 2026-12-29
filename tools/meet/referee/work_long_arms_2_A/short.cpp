// Complete search: every tree made of three stretches at one node u, up to N nodes: has it an alpha-labelling?
// Own search (no shared code): give the edge sums n-2, n-3, ... one at a time; exhaustive unless the node budget ends.
#include <bits/stdc++.h>
using namespace std;
struct Tr{int n;vector<int>col;vector<pair<int,int>>E;int sz[2];};
static Tr make(const vector<string>&a){Tr t;t.col={0};for(auto&w:a){int s=1,last=0;for(char c:w){int v=t.col.size();t.col.push_back(s);t.E.push_back({last,v});last=v;int l=c-'0';if(l){int m=t.col.size();t.col.push_back(1-s);t.E.push_back({v,m});for(int k=1;k<l;k++){t.E.push_back({m,(int)t.col.size()});t.col.push_back(s);}}s^=1;}}
  t.n=t.col.size();t.sz[0]=count(t.col.begin(),t.col.end(),0);t.sz[1]=t.n-t.sz[0];return t;}
static const Tr*T;static int pl[64],at[2][64];static long budget;
static mt19937 rng(7);
static char usd[128];
static bool rec(int s){ // sums above s are all given; give s and below
  while(s>=0&&usd[s])s--;
  if(s<0)return true;if(--budget<0)return false;
  vector<array<int,4>>o;
  for(auto&e:T->E){int u=e.first,v=e.second;if(T->col[u])swap(u,v);int a=pl[u],b=pl[v];if(a>=0&&b>=0)continue;
    if(a>=0){int y=s-a;if(y>=0&&y<T->sz[1]&&at[1][y]<0)o.push_back({v,y,-1,0});}
    else if(b>=0){int x=s-b;if(x>=0&&x<T->sz[0]&&at[0][x]<0)o.push_back({u,x,-1,0});}
    else for(int x=max(0,s-T->sz[1]+1);x<T->sz[0]&&x<=s;x++)if(at[0][x]<0&&at[1][s-x]<0)o.push_back({u,x,v,s-x});}
  shuffle(o.begin(),o.end(),rng);
  for(auto&c:o){
    int vs[2]={c[0],c[2]},ps[2]={c[1],c[3]},k=c[2]<0?1:2;
    for(int i=0;i<k;i++){pl[vs[i]]=ps[i];at[T->col[vs[i]]][ps[i]]=vs[i];}
    int got[128],m=0;bool bad=false;
    for(auto&e:T->E){int u=e.first,v=e.second;bool nu=u==c[0]||(k==2&&u==c[2]),nv=v==c[0]||(k==2&&v==c[2]);if((nu||nv)&&pl[u]>=0&&pl[v]>=0){int q=pl[u]+pl[v];if(q>s||usd[q]){bad=true;break;}usd[q]=1;got[m++]=q;}}
    if(!bad&&usd[s]&&rec(s-1))return true;
    for(int i=0;i<m;i++)usd[got[i]]=0;
    for(int i=0;i<k;i++){at[T->col[vs[i]]][ps[i]]=-1;pl[vs[i]]=-1;}
    if(budget<0)return false;}
  return false;}
// 1 found, 0 none (complete), -1 budget
static int alpha(const Tr&t,long b){T=&t;memset(pl,-1,sizeof pl);memset(at,-1,sizeof at);memset(usd,0,sizeof usd);budget=b;bool r=rec(t.n-2);return r?1:(budget<0?-1:0);}
int main(int c,char**v){int N=atoi(v[1]),only=atoi(v[2]);
  vector<pair<int,string>>W;function<void(string,int)>gen=[&](string w,int n){if(w.size())W.push_back({n,w});for(int l=0;l<4;l++){if(n+l+1>N-1)continue;if(l==0&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')continue;gen(w+char('0'+l),n+l+1);}};gen("",0);
  sort(W.begin(),W.end());
  map<int,int>fails,open_,tot;map<int,string>ex;
  for(size_t i=0;i<W.size();i++)for(size_t j=i;j<W.size();j++){if(1+W[i].first+2*W[j].first>N)break;for(size_t k=j;k<W.size();k++){int n=1+W[i].first+W[j].first+W[k].first;if(n>N)break;if(n!=only)continue;
        Tr t=make({W[i].second,W[j].second,W[k].second});tot[n]++;int r=-1;for(int a=0;a<6&&r<0;a++)r=alpha(t,20000<<a);if(r<0)r=alpha(t,200000000L);
        if(r==1){vector<int>z;for(auto&e:t.E)z.push_back(pl[e.first]+pl[e.second]);sort(z.begin(),z.end());for(int q=0;q<n-1;q++)assert(z[q]==q);}if(r==0){fails[n]++;printf("  none: n=%d arms %s | %s | %s\n",n,W[i].second.c_str(),W[j].second.c_str(),W[k].second.c_str());ex[n]=W[i].second+" "+W[j].second+" "+W[k].second;}if(r<0){open_[n]++;}fflush(stdout);}}
  for(auto&p:tot)printf("n=%d trees=%d no_alpha=%d undecided=%d %s\n",p.first,p.second,fails[p.first],open_[p.first],ex[p.first].c_str());}
