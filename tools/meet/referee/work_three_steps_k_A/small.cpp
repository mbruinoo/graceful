// every tree with <=3 edges per node to N nodes (by adding leaves), filtered to the class, then a complete search
#include "common.h"
typedef vector<vector<int>>G;
static string rooted(const G&g,int x,int p){vector<string>v;for(int y:g[x])if(y!=p)v.push_back(rooted(g,y,x));sort(v.begin(),v.end());string s="(";for(auto&a:v)s+=a;return s+")";}
static string canon(const G&g){int n=g.size();vector<int>d(n),q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}int rem=n;
  while(rem>2){rem-=q.size();vector<int>r;for(int x:q)for(int y:g[x])if(--d[y]==1)r.push_back(y);q=r;}string best;for(int c:q){string s=rooted(g,c,-1);if(best.empty()||s<best)best=s;}return best;}
static void bfs(const G&g,int s,vector<int>&d,vector<int>&par){d.assign(g.size(),-1);par=d;d[s]=0;vector<int>q={s};for(size_t i=0;i<q.size();i++)for(int y:g[q[i]])if(d[y]<0){d[y]=d[q[i]]+1;par[y]=q[i];q.push_back(y);}}
static bool inclass(const G&g){int n=g.size();if(n<=2)return true;vector<int>lv;for(int i=0;i<n;i++)if(g[i].size()==1)lv.push_back(i);
  for(int a:lv){vector<int>d,par;bfs(g,a,d,par);for(int b:lv){if(b<=a)continue;vector<int>dist(n,-1),q;for(int x=b;x>=0;x=par[x]){dist[x]=0;q.push_back(x);}
      for(size_t i=0;i<q.size();i++)for(int y:g[q[i]])if(dist[y]<0){dist[y]=dist[q[i]]+1;q.push_back(y);}
      if(*max_element(dist.begin(),dist.end())<=3)return true;}}return false;}
static bool parity(const G&g){int n=g.size(),m=n-1;vector<int>d,par;bfs(g,0,d,par);for(int odd=0;odd<2;odd++){bool ok=1;int l=0;for(int i=0;i<n;i++){bool isodd=d[i]%2==odd;if(g[i].size()%2!=(isodd?1u:0u)){ok=0;break;}l+=isodd;}
  if(ok&&((long)m*(m-1)/2-(long)l*(l-1)/2)%2)return true;}return false;}
// complete backtracking for a sum labelling
struct S{int n;vector<int>ord,par,col,f,cnt;int sz[2]={0,0};uint64_t used[2]={0,0},sums=0;long steps=0,limit;mt19937*rng;
  bool go(int i){if(i==n)return true;if(++steps>limit)return false;int x=ord[i],c=col[x];int k=sz[c];int off=rng?(*rng)()%k:0;
    for(int t=0;t<k;t++){int v=(t+off)%k;if(used[c]>>v&1)continue;uint64_t s=0;if(i){int e=v+f[par[x]];if(e>n-2||(sums>>e&1))continue;s=1ull<<e;}
      used[c]|=1ull<<v;sums|=s;f[x]=v;if(go(i+1))return true;used[c]&=~(1ull<<v);sums&=~s;if(steps>limit)return false;}return false;}};
// local search (swap two numbers of one colour), used first: it only ever claims a labelling it has tested
static bool local(const G&g){int n=g.size();thread_local mt19937 rng(11);vector<int>d,par;bfs(g,0,d,par);vector<int>side[2];for(int i=0;i<n;i++)side[d[i]&1].push_back(i);
  for(int rs=0;rs<300;rs++){vector<int>f(n),cnt(n,0);for(auto&v:side){vector<int>p(v.size());iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);for(size_t i=0;i<v.size();i++)f[v[i]]=p[i];}
    int cost=0;auto add=[&](int x,int delta){for(int y:g[x]){int s=f[x]+f[y];if(delta>0){if(cnt[s]++)cost++;}else{if(--cnt[s])cost--;}}};
    for(int x:side[0])add(x,1);
    for(int it=0;it<4000&&cost;it++){auto&v=side[rng()%2];if(v.size()<2)continue;int a=v[rng()%v.size()],b=v[rng()%v.size()];if(a==b)continue;int old=cost;
      add(a,-1);add(b,-1);swap(f[a],f[b]);add(a,1);add(b,1);if(cost>old&&rng()%200){add(a,-1);add(b,-1);swap(f[a],f[b]);add(a,1);add(b,1);}}
    if(!cost){Tree t;t.n=n;for(int i=0;i<n;i++)for(int y:g[i])if(y>i)t.E.push_back({i,y});assert(issum(t,f));return true;}}
  return false;}
static bool solve(const G&g){int n=g.size();if(n==1)return true;if(n>=13&&local(g))return true;if(n>=19){for(int i=0;i<20;i++)if(local(g))return true;fprintf(stderr,"HARD %s\n",canon(g).c_str());return false;}static mt19937 rng(7);
  long limit=3000;
  for(int tryno=0;;tryno++){S s;s.n=n;bool full=tryno>=4000;s.limit=full?LONG_MAX:limit;if(tryno%20==19&&limit<(1L<<40))limit+=limit/3;s.rng=(tryno==0||full)?nullptr:&rng;
    int root=(tryno==0||full)?0:rng()%n;if(tryno==0||full)for(int i=0;i<n;i++)if(g[i].size()>g[root].size())root=i;
    vector<int>d,par;bfs(g,root,d,par);s.par=par;s.ord={root};for(size_t i=0;i<s.ord.size();i++){vector<int>ch;for(int y:g[s.ord[i]])if(y!=par[s.ord[i]])ch.push_back(y);
      if(s.rng)shuffle(ch.begin(),ch.end(),rng);for(int y:ch)s.ord.push_back(y);}
    s.col.resize(n);for(int i=0;i<n;i++){s.col[i]=d[i]&1;s.sz[d[i]&1]++;}s.f.assign(n,0);
    bool ok=s.go(0);if(ok){Tree t;t.n=n;for(int i=0;i<n;i++)for(int y:g[i])if(y>i)t.E.push_back({i,y});assert(issum(t,s.f));return true;}
    if(full||s.steps<=s.limit)return false; /* search finished: none */
  }}
int main(int argc,char**argv){int N=atoi(argv[1]);int from=argc>2?atoi(argv[2]):1;unsigned T=thread::hardware_concurrency();
  vector<G>cur={G(1)};long tot=0,totc=0;
  for(int n=1;n<=N;n++){
    if(n>1){unordered_set<string>seen;vector<G>nx;for(auto&g:cur)for(int x=0;x<(int)g.size();x++)if(g[x].size()<3){G h=g;h.push_back({x});h[x].push_back(n-1);if(seen.insert(canon(h)).second)nx.push_back(move(h));}cur.swap(nx);}
    if(n<from){continue;}vector<char>res(cur.size(),0);atomic<size_t>next{0};mutex mu;
    auto work=[&]{size_t i;while((i=next++)<cur.size()){G&g=cur[i];if(!inclass(g))continue;res[i]=1;
        // search is run on every tree of the class, parity or not
        if(!solve(g))res[i]=parity(g)?2:3;else if(parity(g))res[i]=4;}};
    vector<thread>th;{static mutex m2;} for(unsigned t=0;t<T;t++)th.emplace_back(work);for(auto&t:th)t.join();
    long c=0,par=0,other=0,contra=0;for(size_t i=0;i<cur.size();i++){if(res[i])c++;if(res[i]==2)par++;if(res[i]==4)contra++;if(res[i]==3){other++;printf("  no labelling, not parity, n=%d: %s\n",n,canon(cur[i]).c_str());}}
    tot+=cur.size();totc+=c;printf("n=%d all=%zu class=%ld parity-without=%ld other-without=%ld parity-with=%ld\n",n,cur.size(),c,par,other,contra);fflush(stdout);}
  printf("trees %ld, in class %ld\n",tot,totc);
  // the five words of the page and the older spellings
  for(const char*w:{"ie","je","ke","adae","aiae","abee","acee","acae","aceee","acbee"}){Tree t=build(w,true);G g(t.n);for(auto&e:t.E){g[e.first].push_back(e.second);g[e.second].push_back(e.first);}
    printf("%s n=%d solvable=%d parity=%d %s\n",w,t.n,(int)solve(g),(int)parity(g),canon(g).c_str());}}
