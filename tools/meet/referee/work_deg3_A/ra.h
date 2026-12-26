// Referee A, Statement D. Written from the text of DEG3.md / ANYLETTERS.md only.
#pragma once
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint16_t u16; typedef uint8_t u8;
typedef vector<u8> W;
static const int NN[4]={1,2,3,4}, CC[4]={1,1,2,3}, OO[4]={0,1,1,1}; // nodes, on the spine node's side, on the other
static W S2W(const string&s){W w;for(char c:s)w.push_back(c-'0');return w;}
static string W2S(const W&w){string s;for(u8 c:w)s+=char('0'+c);return s;}
static int nodes(const W&w){int n=0;for(u8 c:w)n+=NN[c];return n;}
static W rev(W w){reverse(w.begin(),w.end());return w;}
// ---- ranking of the words of class D with n nodes
struct Rank{u64 c[90][3];Rank(){for(int m=0;m<80;m++)for(int z=2;z>=0;z--){if(!m){c[m][z]=1;continue;}u64 r=0;if(z<2)r+=c[m-1][z+1];for(int l=1;l<4;l++)if(m>=NN[l])r+=c[m-NN[l]][0];c[m][z]=r;}}
 u64 cnt(int n)const{return c[n][0];}
 u64 rank(const u8*w,int L,int n)const{u64 r=0;int z=0,m=n;for(int i=0;i<L;i++){int l=w[i];if(l>0&&z<2)r+=c[m-1][z+1];for(int k=1;k<l;k++)if(m>=NN[k])r+=c[m-NN[k]][0];m-=NN[l];z=l?0:z+1;}return r;}
 W unrank(u64 r,int n)const{W w;int z=0,m=n;while(m){int l;for(l=0;l<4;l++){if(l==0&&z>=2)continue;if(m<NN[l])continue;u64 k=c[m-NN[l]][l?0:z+1];if(r<k)break;r-=k;}w.push_back(l);m-=NN[l];z=l?0:z+1;}return w;}
}; static Rank RK;
// ---- the graph of a word; nodes in order spine, (leaf | mid,end | mid,leaf,leaf)
struct G{int n=0;vector<int>side;vector<pair<int,int>>E;vector<vector<int>>adj;vector<int>sp;int cnt[2]={0,0};
 int add(int s){side.push_back(s);adj.push_back({});cnt[s]++;return n++;}
 void edge(int a,int b){E.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);}
 // letters in the given order, first spine node on side s; returns first,last spine node
 pair<int,int> strand(const W&w,int s){int pr=-1,f=-1;for(u8 l:w){int v=add(s);if(pr>=0)edge(pr,v);else f=v;sp.push_back(v);pr=v;if(l){int u=add(1-s);edge(v,u);for(int i=1;i<l;i++)edge(u,add(s));}s^=1;}return {f,pr};}
};
// test from the definition: every place used once, edge sums 0..#edges-1 once each
static bool good(const G&g,const vector<int>&pl){vector<char>u[2]={vector<char>(g.cnt[0]),vector<char>(g.cnt[1])};if((int)pl.size()!=g.n)return 0;
 for(int v=0;v<g.n;v++){int s=g.side[v];if(pl[v]<0||pl[v]>=g.cnt[s]||u[s][pl[v]])return 0;u[s][pl[v]]=1;}
 vector<char>e(g.E.size());for(auto&x:g.E){if(g.side[x.first]==g.side[x.second])return 0;int t=pl[x.first]+pl[x.second];if(t>=(int)e.size()||e[t])return 0;e[t]=1;}return 1;}
// ---- search: place the edge of sum 0, 1, 2, ... in turn (complete when no limit is hit)
struct Sol{const G&g;vector<int>pl;vector<int>at[2];vector<int>open;/*unplaced neighbours*/ long steps=0,limit=-1;bool stop=false;mt19937*rng=nullptr;
 vector<int>fix; // required place or -1
 int lowv=-1,lowp=0; // node lowv must sit on a place <= lowp
 bool sumprune=false;
 vector<int>want[2]; // node required at a place or -1
 function<bool()> leaf; // return true to stop
 Sol(const G&g_):g(g_),pl(g_.n,-1),open(g_.n),fix(g_.n,-1){for(int s=0;s<2;s++){at[s].assign(g.cnt[s],-1);want[s].assign(g.cnt[s],-1);}for(int v=0;v<g.n;v++)open[v]=g.adj[v].size();}
 void require(int v,int p){fix[v]=p;want[g.side[v]][p]=v;}
 bool can(int v,int p){if(v==lowv&&p>lowp)return 0;int s=g.side[v];if(p<0||p>=g.cnt[s]||at[s][p]>=0)return 0;if(fix[v]>=0?fix[v]!=p:want[s][p]>=0)return 0;return 1;}
 // sum of v with its placed neighbours must equal exactly s for one, none others
 bool okplace(int v,int p,int s,int except){for(int u:g.adj[v])if(pl[u]>=0&&u!=except)return 0;(void)p;(void)s;return 1;}
 void put(int v,int p){pl[v]=p;at[g.side[v]][p]=v;for(int u:g.adj[v])open[u]--;}
 void un(int v){at[g.side[v]][pl[v]]=-1;pl[v]=-1;for(int u:g.adj[v])open[u]++;}
 // sums used by edges with both ends placed ahead of time: a new node may close several edges, whose sums must be new and >= s
 vector<char> used; int m;
 bool mark(int v,int s,vector<int>&mk){for(int u:g.adj[v])if(pl[u]>=0){int t=pl[u]+pl[v];if(t<s||t>=m||used[t]){for(int x:mk)used[x]=0;mk.clear();return 0;}used[t]=1;mk.push_back(t);}return 1;}
 bool run(){m=g.E.size();used.assign(m+1,0);return rec(0);}
 bool dead(int s){ // a free lowest place must still be reachable is always true; a full node on place i is fine; quick test: place s must have some way
  return false;}
 // the open edges have the unused sums >= s: their total must be reachable by the free places (rearrangement)
 bool sumok(int s){int tot=0;for(int t=s;t<m;t++)if(!used[t])tot+=t;int c[2][5]={{0}};int nf[2]={0,0};for(int v=0;v<g.n;v++){if(pl[v]>=0)tot-=pl[v]*open[v];else{int d=g.adj[v].size();c[g.side[v]][d>4?4:d]++;nf[g.side[v]]++;}}
  int lo=0,hi=0;for(int x=0;x<2;x++){int fr[64],k=0;for(int p=0;p<g.cnt[x];p++)if(at[x][p]<0)fr[k++]=p;int i=0;for(int d=4;d>=0;d--)for(int z=0;z<c[x][d];z++,i++){lo+=d*fr[i];hi+=d*fr[k-1-i];}}return lo<=tot&&tot<=hi;}
 bool rec(int s){while(s<m&&used[s])s++;if(s==m){ // isolated single nodes (strand of one bare letter) may be unplaced
   return fin(0);}
  steps++;if(limit>=0&&steps>limit){stop=true;return true;}
  if(sumprune&&m-s<=11&&m-s>=2&&!sumok(s))return false;
  struct C{int a,pa,b,pb;};static thread_local vector<C> pool;size_t base=pool.size();
  // one end placed
  for(int i=0;i<=s;i++){if(i>=g.cnt[0]||s-i>=g.cnt[1])continue;int a=at[0][i],b=at[1][s-i];if(a>=0&&b>=0)continue;
   if(a>=0){if(open[a])for(int v:g.adj[a])if(pl[v]<0&&can(v,s-i))pool.push_back({v,s-i,-1,0});}
   else if(b>=0){if(open[b])for(int v:g.adj[b])if(pl[v]<0&&can(v,i))pool.push_back({v,i,-1,0});}
   else for(auto&e:g.E){int u=e.first,v=e.second;if(g.side[u])swap(u,v);if(pl[u]<0&&pl[v]<0&&can(u,i)&&can(v,s-i))pool.push_back({u,i,v,s-i});}}
  size_t end=pool.size();if(rng)for(size_t i=end;i>base+1;i--)swap(pool[i-1],pool[base+(*rng)()%(i-base)]);
  bool r=false;
  for(size_t k=base;k<end&&!r;k++){C c=pool[k];
   // leaves of one node are interchangeable: take the first unplaced one only
   if(c.b<0||1){int v=c.a;if(g.adj[v].size()==1){bool skip=0;for(int u:g.adj[g.adj[v][0]])if(u<v&&g.adj[u].size()==1&&pl[u]<0&&fix[u]<0&&fix[v]<0&&!issp(u)&&!issp(v))skip=1;if(skip)continue;}
     if(c.b>=0){v=c.b;if(g.adj[v].size()==1){bool skip=0;for(int u:g.adj[g.adj[v][0]])if(u<v&&g.adj[u].size()==1&&pl[u]<0&&!issp(u)&&!issp(v))skip=1;if(skip)continue;}}}
   vector<int>mk,mk2;put(c.a,c.pa);
   if(mark(c.a,s,mk)){if(c.b>=0){put(c.b,c.pb);if(mark(c.b,s,mk2)){r=rec(s+1);for(int x:mk2)used[x]=0;}un(c.b);}else r=rec(s+1);if(!(r&&!stop&&0))for(int x:mk)used[x]=0;}
   if(r&&!stop){return true;} un(c.a);}
  pool.resize(base);return r;}
 vector<char> spf;bool issp(int v){if(spf.empty()){spf.assign(g.n,0);for(int x:g.sp)spf[x]=1;}return spf[v];}
 bool fin(int v){while(v<g.n&&pl[v]>=0)v++;if(v==g.n)return leaf();
  // only an edgeless node can be left
  int s=g.side[v];for(int p=0;p<g.cnt[s];p++)if(can(v,p)){put(v,p);bool r=fin(v+1);un(v);if(r)return true;}return false;}
};
// ---- parity, on the whole graph: which places are known, then the sum if each side is homogeneous
// returns 1 excluded, 0 allowed, and sets *bound
static bool exclG(const W&w,int p,int q,bool*bound=nullptr){G g;auto fl=g.strand(w,0);int n=g.n,A=g.cnt[0],B=g.cnt[1];int S[2]={A,B};vector<int>kn(n,-1);
 int L=w.size();
 auto set1=[&](int v,int x){kn[v]=x;};
 set1(fl.first,p);set1(fl.second,q);
 if(L>1)for(int e=0;e<2;e++){auto at=[&](int i){return e?g.sp[L-1-i]:g.sp[i];};auto lt=[&](int i){return e?w[L-1-i]:w[i];};int v=at(0),pp=e?q:p,s=g.side[v];if(lt(0)!=0)continue;
  for(int top=0;top<2;top++){auto P=[&](int side,int j){return top?S[side]-1-j:j;};if(pp!=P(s,0))continue;
   for(int i=1;i<L;i++){set1(at(i),P(s^(i&1),i/2));if(lt(i)!=0)break;}}}
 int sum=((A-1)*(B-1))&1;bool b=true;
 for(int s=0;s<2;s++){int un[2]={0,0},ke=0,ko=0;for(int v=0;v<n;v++)if(g.side[v]==s){int ev=g.adj[v].size()%2==0;if(kn[v]<0)un[ev]++;else (ev?ke:ko)+=kn[v];}
  if(un[0]&&un[1]){b=false;break;}
  if(un[1])sum+=S[s]*(S[s]-1)/2-ko;else sum+=ke;}
 if(bound)*bound=b;return b&&(sum&1);}
static bool inD(int p,int q,bool same){int a=min(p,q),b=max(p,q);return a>=0&&!(same&&p==q)&&a<=4&&!(a==0&&b<=4);}
template<class F>static void par(u64 N,int T,F f,u64 chunk=64){atomic<u64>nx{0};vector<thread>t;for(int i=0;i<T;i++)t.emplace_back([&,i]{for(;;){u64 a=nx.fetch_add(chunk);if(a>=N)break;f(i,a,min(N,a+chunk));}});for(auto&x:t)x.join();}
