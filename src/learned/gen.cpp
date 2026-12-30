// disc.cpp: the building game under the three-run discipline of README section 11. The next edge is always the longest unused
// length, one child at a time, and the free numbers never form more than RUNS runs (RULE=single: at most one of them longer
// than 1). A branch is revealed when its first child is placed. HALF=k: at most k revealed nodes may have children left.
// Usage: [STEM=1] [KIND=1] [RUNS=3] [HALF=k] [FIRST=1] [ANYSTART=1: the player picks the start, tree by tree] ./disc depth nmax [seconds]
// gen.cpp (made from ../rulebook/disc.cpp): positions of the longest-first game, each labelled won or lost by the exact solver.
// ANYSTART=1 STEM=1 KIND=1 SAMPLES=n SEED=s ./gen 2 NODES
#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; typedef uint32_t u; typedef uint64_t u64;
struct RT{vector<int>ch;int size;}; // rooted trees, children as ids
vector<RT>R;vector<vector<int>>bySize(1);
void genTo(int s){while((int)bySize.size()<=s){int z=bySize.size();bySize.push_back({});if(z==1){R.push_back({{},1});bySize[1]={(int)R.size()-1};continue;}vector<int>cur;
  function<void(int,int)>rec=[&](int left,int maxid){if(!left){R.push_back({cur,z});bySize[z].push_back(R.size()-1);return;}for(int sz=1;sz<=left;sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(z-1,INT_MAX);}}
static map<vector<int>,int>ids;static int id(const vector<int>&k){return ids.emplace(k,ids.size()).first->second;}
static int D;static bool STEM,KIND;
// word for a branch: 1 a path, 2 a stem into a star, 3 a caterpillar held by the end of its spine, 0 none of these
static bool cater(int t){int big=-1,k=0;for(int c:R[t].ch)if(R[c].size>1){big=c;k++;}return k==0||(k==1&&cater(big));}
static int kind(int t){int e=t;while(R[e].ch.size()==1)e=R[e].ch[0];if(R[e].ch.empty())return 1;bool star=true;for(int c:R[e].ch)if(R[c].size>1)star=false;return star?2:cater(t)?3:0;}
// description of rooted tree t at depth d
static vector<unordered_map<int,int>>memoD(200);
int desc(int t,int d){auto it=memoD[d].find(t);if(it!=memoD[d].end())return it->second;
 int e=t,len=0;if(STEM)while(R[e].ch.size()==1){e=R[e].ch[0];len++;}
 vector<int>k{d,R[t].size,len,KIND?kind(t):0};if(d>1){vector<int>c;for(int x:R[e].ch)c.push_back(desc(x,d-1));sort(c.begin(),c.end());k.insert(k.end(),c.begin(),c.end());}
 return memoD[d][t]=id(k);}
// ROOT= another rule for where to start: end (of a longest path), centre (middle of it), big (most neighbours)
static int height(int t){int h=0;for(int c:R[t].ch)h=max(h,1+height(c));return h;}
static int diam(int t){int a=0,b=0,d=0;for(int c:R[t].ch){int h=1+height(c);d=max(d,diam(c));if(h>a){b=a;a=h;}else b=max(b,h);}return max(d,a+b);}
static int maxdeg(int t,bool root){int m=R[t].ch.size()+(root?0:1);for(int c:R[t].ch)m=max(m,maxdeg(c,false));return m;}
static bool isroot(int t,const string&w){if(w=="end")return R[t].ch.size()==1&&height(t)==diam(t);
 if(w=="centre"){int a=0,b=0;for(int c:R[t].ch){int h=1+height(c);if(h>a){b=a;a=h;}else b=max(b,h);}return a-b<=1;}
 if(w=="big")return (int)R[t].ch.size()==maxdeg(t,true);
 if(w=="centroid"){int z=R[t].size;for(int c:R[t].ch)if(2*R[c].size>z)return false;}
 return true;}
static string canon(int t){vector<string>v;for(int c:R[t].ch)v.push_back(canon(c));sort(v.begin(),v.end());string s="(";for(auto&x:v)s+=x;return s+")";}
static inline int runs(u x){return __builtin_popcount(x&~(x<<1));}
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int main(int ac,char**av){D=atoi(av[1]);int nmax=atoi(av[2]);double limit=ac>3?atof(av[3]):1e9;STEM=getenv("STEM")!=0;KIND=getenv("KIND")!=0;
 int RUNS=getenv("RUNS")?atoi(getenv("RUNS")):3,HALF=getenv("HALF")?atoi(getenv("HALF")):99;bool SINGLE=getenv("RULE")&&string(getenv("RULE"))=="single";int depth=min(D,60);
 // TREES=file: one tree a line, "label|0-1 0-2 ..."; the opponent may only choose splits that occur in these trees
 vector<pair<string,vector<vector<int>>>>file;if(getenv("TREES")){ifstream f(getenv("TREES"));string line;while(getline(f,line)){auto bar=line.find('|');stringstream ss(line.substr(bar+1));string e;vector<vector<int>>adj(1);while(ss>>e){int a,b;sscanf(e.c_str(),"%d-%d",&a,&b);if((int)adj.size()<=max(a,b))adj.resize(max(a,b)+1);adj[a].push_back(b);adj[b].push_back(a);}file.push_back({line.substr(0,bar),adj});}}
 static map<vector<int>,int>intern;vector<vector<int>>rootsOf;
 auto add=[&](const vector<vector<int>>&adj,int v){function<int(int,int)>go=[&](int a,int up){vector<int>c;for(int w:adj[a])if(w!=up)c.push_back(go(w,a));sort(c.begin(),c.end());auto r=intern.emplace(c,R.size());if(r.second){int z=1;for(int x:c)z+=R[x].size;R.push_back({c,z});}return r.first->second;};return go(v,-1);};
 for(auto&t:file){rootsOf.push_back({});for(size_t v=0;v<t.second.size();v++)rootsOf.back().push_back(add(t.second,v));}
 int nfile=file.empty()?0:file[0].second.size();const double each=getenv("EACH")?atof(getenv("EACH")):1e9;
  for(int n=nmax;n<=nmax;n++){const bool CH=nfile||getenv("ANYSTART")!=0;int big=CH?n-1:n/2;if(!nfile)genTo(CH?n:max(1,n/2));
  vector<int>starts;vector<int>subs;if(nfile){set<int>sn,ss;function<void(int)>rec=[&](int t){if(ss.insert(t).second)for(int c:R[t].ch)rec(c);};for(auto&v:rootsOf)for(int t:v){if(sn.insert(t).second)starts.push_back(t);for(int c:R[t].ch)rec(c);}subs.assign(ss.begin(),ss.end());}
  else{for(int sz=1;sz<=big;sz++)for(int t:bySize[sz])subs.push_back(t);if(CH)starts=bySize[n];}
  vector<int>ty(R.size(),-1);map<int,int>num;vector<int>tsize;vector<set<vector<int>>>o;
  auto type=[&](int t){if(ty[t]<0){auto r=num.emplace(desc(t,depth),num.size());if(r.second){tsize.push_back(R[t].size);o.push_back({});}ty[t]=r.first->second;}return ty[t];};
  for(int t:subs){int T=type(t);vector<int>k;for(int c:R[t].ch)k.push_back(type(c));sort(k.begin(),k.end());o[T].insert(k);}
  map<vector<int>,set<vector<int>>>rootsplit;map<vector<int>,vector<int>>example;
  if(CH)for(int t:starts){vector<int>key{desc(t,depth)},k;for(int c:R[t].ch)k.push_back(type(c));sort(k.begin(),k.end());rootsplit[key].insert(k);example.emplace(key,R[t].ch);}
  else {vector<int>cur;function<void(int,int)>rec=[&](int left,int maxid){if(!left){vector<int>key,k;for(int c:cur){if(depth>1)key.push_back(desc(c,depth-1));k.push_back(type(c));}sort(key.begin(),key.end());sort(k.begin(),k.end());rootsplit[key].insert(k);example.emplace(key,cur);return;}
     for(int sz=1;sz<=min(left,n/2);sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(n-1,INT_MAX);}
  int NT=tsize.size();vector<vector<vector<int>>>opt(NT);for(int t=0;t<NT;t++)opt[t].assign(o[t].begin(),o[t].end());
  vector<int>roots;vector<vector<int>>ex;for(auto&x:rootsplit){roots.push_back(opt.size());opt.emplace_back(x.second.begin(),x.second.end());ex.push_back(example[x.first]);}
  int NU=opt.size(); // codes below NU: a branch not yet revealed; above: the children still to be placed
  vector<vector<int>>rest;map<vector<int>,int>restid;auto rid=[&](const vector<int>&v){auto r=restid.emplace(v,NU+rest.size());if(r.second)rest.push_back(v);return r.first->second;};
  unordered_map<u64,bool>memo;long long nodes=0;time_t t0=time(0);bool out=false;typedef vector<pair<int,int>> Pend;
  u all=(1u<<n)-1;
  auto okfree=[&](u N){u F=all&~N;if(runs(F)>RUNS)return false;if(SINGLE){u inner=F&(F<<1);if(runs(inner)>1)return false;}return true;};
  const char*MV=getenv("MOVE"); // end: the new number ends a run of free numbers; main: it ends the longest run; a digit k: at most k in from an end
  auto okmove=[&](u N,int y){if(!MV)return true;u F=all&~N;if(isdigit(MV[0])){int a=y,b=y;while(a>0&&(F>>(a-1)&1))a--;while(b<n-1&&(F>>(b+1)&1))b++;return min(y-a,b-y)<=atoi(MV);}bool lo=y==0||!(F>>(y-1)&1),hi=y==n-1||!(F>>(y+1)&1);if(!lo&&!hi)return false;if(MV[0]!='m')return true;
   int a=y,b=y;while(a>0&&(F>>(a-1)&1))a--;while(b<n-1&&(F>>(b+1)&1))b++;int best=0,c=0;for(int i=0;i<n;i++){c=(F>>i&1)?c+1:0;best=max(best,c);}return b-a+1==best;};
  function<bool(u,int,Pend&)>win=[&](u N,int l,Pend&P)->bool{ // l = the next length, l = n-1-(edges drawn)
   if(P.empty())return true;if(out)return false;if(!(++nodes&4095)&&difftime(time(0),t0)>limit){out=true;return false;}
   u64 key;{Pend q=P;for(auto&e:q)e.first=n-1-e.first;sort(q.begin(),q.end());u M=0;for(int i=0;i<n;i++)if(N>>i&1)M|=1u<<(n-1-i);
    auto mk=[&](u N_,const Pend&p){u64 h=mix((u64)N_<<32|l);for(auto&e:p)h=mix(h^((u64)e.second<<8|e.first));return h;};key=min(mk(N,P),mk(M,q));}
   auto it=memo.find(key);if(it!=memo.end())return it->second;
   int half=0;for(auto&e:P)half+=e.second>=NU;
   // place one child of kids (held at x, taken off base) along the longest length
   auto child=[&](const Pend&base,int x,const vector<int>&kids){for(size_t j=0;j<kids.size();j++){int c=kids[j];if(j&&kids[j-1]==c)continue;
     vector<int>more=kids;more.erase(more.begin()+j);
     for(int y:{x-l,x+l}){if(y<0||y>=n||(N>>y&1)||!okfree(N|1u<<y)||!okmove(N,y))continue;Pend q=base;if(!more.empty())q.push_back({x,rid(more)});if(tsize[c]>1)q.push_back({y,c});
      int h=0;for(auto&e:q)h+=e.second>=NU;if(h>HALF)continue;sort(q.begin(),q.end());if(win(N|1u<<y,l-1,q))return true;}}
     return false;};
   bool res=false;for(size_t i=0;i<P.size()&&!res;i++){if(i&&P[i]==P[i-1])continue;int x=P[i].first,T=P[i].second;Pend base=P;base.erase(base.begin()+i);
    if(T>=NU){vector<int>kids=rest[T-NU];res=child(base,x,kids);}
    else{res=true;for(size_t k=0;k<opt[T].size();k++){vector<int>kids=opt[T][k];if(!child(base,x,kids)){res=false;break;}}}}
   if(!out)memo[key]=res;return res;};
  { // data mode: play on real trees, label every choice with the exact solver
   map<int,int>at;{int i=0;for(auto&x:rootsplit)at[x.first[0]]=roots[i++];}
   long want=atol(getenv("SAMPLES")),made=0;mt19937 rng(atoi(getenv("SEED")));
   struct It{int x;bool rev;int t;vector<int>k;}; // unrevealed: tree t; revealed: children k still to place
   auto code=[&](const It&e){if(!e.rev)return type(e.t);vector<int>v;for(int c:e.k)v.push_back(type(c));sort(v.begin(),v.end());return rid(v);};
   auto pend=[&](const vector<It>&w){Pend P;for(auto&e:w)P.push_back({e.x,code(e)});sort(P.begin(),P.end());return P;};
   auto trip=[&](int t){int e=t,len=0;while(R[e].ch.size()==1){e=R[e].ch[0];len++;}return array<int,3>{R[t].size,len,kind(t)};};
   auto ends=[&](int t){while(R[t].ch.size()==1)t=R[t].ch[0];return R[t].ch;};
   auto emit=[&](u N,int l,const vector<It>&w,int sel,bool label){printf("%d %d %u %d %zu",n,l,N,label,w.size());
     for(size_t i=0;i<w.size();i++){const It&e=w[i];vector<int>kids=e.rev?e.k:ends(e.t);array<int,3>me{0,0,0};if(e.rev){for(int c:e.k)me[0]+=R[c].size;}else me=trip(e.t);
       printf(" %d %d %d %d %d %d %zu",e.x,(int)e.rev,(int)((int)i==sel),me[0],me[1],me[2],kids.size());
       for(int c:kids){auto a=trip(c);int ns=0,ss=0,nl=0,mx=0;if(e.rev)for(int g:ends(c)){ns++;ss+=R[g].size;nl+=R[g].size==1;mx=max(mx,R[g].size);}printf(" %d %d %d %d %d %d %d",a[0],a[1],a[2],ns,ss,nl,mx);}}
     printf("\n");made++;};
   if(getenv("EVAL")){ // label positions read from stdin: "l used sel m" then per entry "x shown k tree..." (trees in brackets)
     unordered_map<string,int>byS;for(int z=1;z<=n;z++)for(int t:bySize[z])byS[canon(t)]=t;
     int l,sel,m;u N;while(cin>>l>>N>>sel>>m){vector<It>w(m);for(auto&e:w){int rev,k;cin>>e.x>>rev>>k;e.rev=rev;for(int i=0;i<k;i++){string z;cin>>z;if(rev)e.k.push_back(byS.at(z));else e.t=byS.at(z);}}
       bool res;if(sel<0){Pend P=pend(w);res=win(N,l,P);}else{const It&e=w[sel];int x=e.x;Pend base;{vector<It>q=w;q.erase(q.begin()+sel);base=pend(q);}
         auto child=[&](const vector<int>&kids){for(size_t j=0;j<kids.size();j++){if(j&&kids[j-1]==kids[j])continue;vector<int>more=kids;more.erase(more.begin()+j);
            for(int y:{x-l,x+l}){if(y<0||y>=n||(N>>y&1)||!okfree(N|1u<<y))continue;Pend q=base;if(!more.empty())q.push_back({x,rid(more)});if(tsize[kids[j]]>1)q.push_back({y,kids[j]});sort(q.begin(),q.end());if(win(N|1u<<y,l-1,q))return true;}}return false;};
         if(e.rev){vector<int>kids;for(int c:e.k)kids.push_back(type(c));sort(kids.begin(),kids.end());res=child(kids);}
         else{int T=type(e.t);if(w.size()==1&&N==(1u<<x))T=at.at(desc(e.t,depth));res=true;for(size_t q=0;q<opt[T].size();q++){vector<int>kids=opt[T][q];if(!child(kids)){res=false;break;}}}}
       printf("%d\n",(int)res);if(memo.size()>20000000)memo.clear();}
     break;}
   vector<int>trees=bySize[n];
   // after placing child j of entry i (its children shown) at y
   auto after=[&](const vector<It>&w,int i,const vector<int>&kids,int j,int y){vector<It>q;for(int z=0;z<(int)w.size();z++)if(z!=i)q.push_back(w[z]);vector<int>more=kids;more.erase(more.begin()+j);
     if(!more.empty())q.push_back({w[i].x,true,0,more});if(R[kids[j]].size>1)q.push_back({y,false,kids[j],{}});return q;};
   while(made<want){
    int t=trees[rng()%trees.size()];int d=desc(t,depth);int r=rng()%n;if(rng()&1)r=0;
    vector<It>w{{r,false,t,{}}};u N=1u<<r;int l=n-1;bool root=true;
    while(!w.empty()&&made<want){
     vector<int>lab(w.size());vector<int>good;
     for(size_t i=0;i<w.size();i++){Pend P=pend(w);bool res;
       // value of choosing entry i: every split the opponent may show must allow a placement
       const It&e=w[i];int x=e.x;Pend base;{vector<It>q=w;q.erase(q.begin()+i);base=pend(q);}
       auto child=[&](const vector<int>&kids){for(size_t j=0;j<kids.size();j++){if(j&&kids[j-1]==kids[j])continue;vector<int>more=kids;more.erase(more.begin()+j);
          for(int y:{x-l,x+l}){if(y<0||y>=n||(N>>y&1)||!okfree(N|1u<<y))continue;Pend q=base;if(!more.empty())q.push_back({x,rid(more)});if(tsize[kids[j]]>1)q.push_back({y,kids[j]});sort(q.begin(),q.end());if(win(N|1u<<y,l-1,q))return true;}}return false;};
       if(e.rev){vector<int>kids;for(int c:e.k)kids.push_back(type(c));sort(kids.begin(),kids.end());res=child(kids);}
       else{int T=root?at.at(d):type(e.t);res=true;for(size_t k=0;k<opt[T].size();k++){vector<int>kids=opt[T][k];if(!child(kids)){res=false;break;}}}
       lab[i]=res;if(res)good.push_back(i);emit(N,l,w,i,res);}
     int i=(!good.empty()&&rng()%10<8)?good[rng()%good.size()]:rng()%w.size();
     vector<int>kids=w[i].rev?w[i].k:R[w[i].t].ch;
     struct Mv{int j,y;bool v;};vector<Mv>mv;set<pair<int,int>>seen;
     for(size_t j=0;j<kids.size();j++)for(int y:{w[i].x-l,w[i].x+l}){if(y<0||y>=n||(N>>y&1)||!okfree(N|1u<<y)||!seen.insert({type(kids[j]),y}).second)continue;
       auto q=after(w,i,kids,j,y);Pend P=pend(q);bool v=win(N|1u<<y,l-1,P);mv.push_back({(int)j,y,v});if(!q.empty())emit(N|1u<<y,l-1,q,-1,v);}
     if(mv.empty())break;
     vector<int>g;for(size_t z=0;z<mv.size();z++)if(mv[z].v)g.push_back(z);
     Mv m=(!g.empty()&&rng()%10<8)?mv[g[rng()%g.size()]]:mv[rng()%mv.size()];
     w=after(w,i,kids,m.j,m.y);N|=1u<<m.y;l--;root=false;
     if(memo.size()>20000000)memo.clear();}
   }
   break;}
  int lost=0;string first;for(size_t q=0;q<roots.size();q++){bool w=false;for(int r=0;r<=(n-1)/2&&!w;r++){Pend P{{r,roots[q]}};w=win(1u<<r,n-1,P);}if(out)break;
   if(!w){lost++;if(first.empty()){function<string(int)>show=[&](int t){string s="(";for(int c:R[t].ch)s+=show(c);return s+")";};first="(";for(int t:ex[q])first+=show(t);first+=")";}if(getenv("FIRST"))break;}}
  if(out){printf("depth %d n %d: not decided in %.0f s\n",D,n,limit);break;}
  printf("depth %d n %d: %s (%d of %zu starting descriptions lose%s%s), %zu states, %.0f s\n",D,n,lost?"LOSE":"win",lost,roots.size(),lost?", first e.g. ":"",first.c_str(),memo.size(),difftime(time(0),t0));fflush(stdout);
  if(lost&&(n>=nmax||getenv("FIRST")))break;}
}
