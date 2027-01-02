// Two piles, v on 0, exact scan.  R: a tree with r nodes, two marked nodes p,q without leaves of their own in R, v a third node
// with at least two neighbours.  T = R + a leaves at p + b leaves at q.  For every N in [N0,N1] and every a,b >= m with
// a+b = N-(r-1): is there a graceful labelling with v on 0?  Numbers for R are tried in random order (all of them if needed).
// Given those, each free number x is an edge between its two possible lengths |x-p|,|x-q|; every component must have as many
// numbers as lengths, so it has one cycle and at most two ways; the possible b are sums over components.
// usage: two_piles r N0 N1 m            prints every (R,p,q,v,N) where some b is missing
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<vector<int>> G;
mt19937 rng(7);
int r,N; vector<array<int,2>> E; int P,Q,V;
string code(const G&g,int x,int par,const vector<int>&c){vector<string>s;for(int y:g[x])if(y!=par)s.push_back(code(g,y,x,c));sort(s.begin(),s.end());string o="("+to_string(c[x]);for(auto&t:s)o+=t;return o+")";}
// bitset of possible b (number of leaves at q) for given numbers; 0 if none
u64 ways(const vector<int>&f){
  static int numof[80][2]; int p=f[P],q=f[Q]; vector<char>un(N+1,0),ul(N+1,0);
  for(int x:f)un[x]=1; for(auto&e:E){int l=abs(f[e[0]]-f[e[1]]);if(ul[l])return 0;ul[l]=1;}
  vector<vector<array<int,2>>> A(N+1); vector<int>deg; // length -> (number, which)
  vector<array<int,2>> o(N+1,{0,0}); vector<int>choice(N+1,-1);
  for(int x=0;x<=N;x++)if(!un[x]){int a=abs(x-p),b=abs(x-q);o[x]={a<=N&&!ul[a]?a:0,b<=N&&!ul[b]?b:0};if(!o[x][0]&&!o[x][1])return 0;
    for(int k=0;k<2;k++)if(o[x][k])A[o[x][k]].push_back({x,k});}
  vector<char> L(N+1,0); u64 res=1; vector<int> lk(N+1,0);
  // forced moves first
  deque<int> dqL,dqX; vector<char> dx(N+1,0),dl(N+1,0); int cnt=0;
  auto take=[&](int x,int k){dx[x]=1;dl[o[x][k]]=1;cnt+=k;};
  vector<int> dg(N+1,0); for(int l=1;l<=N;l++)if(!ul[l])dg[l]=A[l].size();
  bool ch=true; while(ch){ch=false;
    for(int l=1;l<=N;l++)if(!ul[l]&&!dl[l]){int c=0,bx=0,bk=0;for(auto&t:A[l])if(!dx[t[0]]){c++;bx=t[0];bk=t[1];}
      if(!c)return 0; if(c==1){take(bx,bk);ch=true;}}
    for(int x=0;x<=N;x++)if(!un[x]&&!dx[x]){int c=0,bk=0;for(int k=0;k<2;k++)if(o[x][k]&&!dl[o[x][k]]){c++;bk=k;}
      if(!c)return 0; if(c==1){take(x,bk);ch=true;}}}
  res<<=cnt; // what is left: every length has >=2 numbers, every number exactly 2 lengths: cycles (or loops)
  for(int l0=1;l0<=N;l0++)if(!ul[l0]&&!dl[l0]){int l=l0,c1=0,c2=0;int steps=0;
    while(!dl[l]){int x=-1,k=0;for(auto&t:A[l])if(!dx[t[0]]){x=t[0];k=t[1];break;} if(x<0)return 0; // leave l by x
      dx[x]=1;dl[l]=1;c1+=k;c2+=1-k;l=o[x][1-k];steps++;}
    if(l!=l0)return 0; res=(res<<c1)|(res<<c2);}
  return res;}
int main(int c,char**v){r=atoi(v[1]);int N0=atoi(v[2]),N1=atoi(v[3]),m=atoi(v[4]);set<string>seen;long cases=0,bad=0;
  // all trees by parent lists, reduced by code of the marked tree
  vector<int>par(r,0);function<void(int)>go=[&](int i){
    if(i==r){G g(r);for(int j=1;j<r;j++){g[j].push_back(par[j]);g[par[j]].push_back(j);}
      for(int a=0;a<r;a++)for(int b=a+1;b<r;b++)for(int w=0;w<r;w++)if(w!=a&&w!=b&&g[w].size()>=2){
        bool ok=true;for(int z:{a,b})for(int y:g[z])if(g[y].size()==1&&y!=a&&y!=b)ok=false; if(!ok)continue;
        vector<int>col(r,0);col[a]=col[b]=1;string s=code(g,w,-1,col);if(!seen.insert(s).second)continue;
        P=a;Q=b;V=w;E.clear();for(int j=1;j<r;j++)E.push_back({j,par[j]});
        for(N=N0;N<=N1;N++){cases++;int tot=N-(r-1);u64 want=0,got=0;for(int b_=m;b_<=tot-m;b_++)want|=1ull<<b_;
          bool sym=false; // a,b play different roles; if p,q are exchangeable the missing set is symmetric anyway
          vector<int>ord;for(int j=0;j<r;j++)if(j!=V)ord.push_back(j);
          vector<int>f(r,-1);f[V]=0;
          for(long t=0;t<4000000&&(got&want)!=want;t++){ // random numbers, a neighbour of v on N
            vector<char>u(N+1,0);u[0]=1;u[N]=1;int nb=g[V][rng()%g[V].size()];f[nb]=N;
            for(int j:ord)if(j!=nb){int x;do{ x=(rng()%3)?1+rng()%(N-1):((rng()&1)?1+rng()%4:N-1-rng()%4);}while(u[x]);u[x]=1;f[j]=x;}
            got|=ways(f);}
          if((got&want)!=want){bad++;printf("N=%d %s missing b:",N,s.c_str());for(int b_=m;b_<=tot-m;b_++)if((want&~got)>>b_&1)printf(" %d",b_);puts("");fflush(stdout);}}}
      return;}
    for(int j=0;j<i;j++){par[i]=j;go(i+1);}};
  go(1);printf("r=%d: %ld cases (R,p,q,v,N), N=%d..%d, both piles >= %d; cases with a missing b: %ld\n",r,cases,N0,N1,m,bad);}
