// Can a player who knows only a bounded description of each unbuilt branch always finish? (exact AND/OR search)
// State: numbers used, lengths used, and for each numbered node with something still to hang on it (number, description).
// Move: pick one such node; the opponent says how its branch splits (any split consistent with the description);
// place all its children. Root = a centroid; its number is chosen knowing its description. Winning for n nodes means a
// rule "state -> move -> state" that builds every tree on n nodes.
// Description of depth d: d = 1 the number of nodes; d = 2 the sizes of the child branches; d = 3 their depth-2
// descriptions; and so on (d = 99: the whole shape).
// STEM=1: a stem (a run of nodes with one child each) is one item: its length is known, and what sits at its end is known to
// depth d as if the stem were not there.
// KIND=1: the note also names a branch as a path, a star on a stem, or a caterpillar, when it is one.
// Usage: [BLOCKS="lengths numbers waiting"] [STEM=1] [KIND=1] [ROOT=end|centre|big|centroid|any|choice [ONLY=canonical-tree]] [PICK=big|small|end|mid] ./game depth nmax [seconds]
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
int main(int ac,char**av){int BL=99,BN=99,BW=99;if(getenv("BLOCKS"))sscanf(getenv("BLOCKS"),"%d %d %d",&BL,&BN,&BW); // most blocks of: lengths used, numbers used, waiting numbers
 D=atoi(av[1]);int nmax=atoi(av[2]);double limit=ac>3?atof(av[3]):1e9;
 STEM=getenv("STEM")!=0;KIND=getenv("KIND")!=0;int depth=min(D,60);
  for(int n=2;n<=nmax;n++){
  if(getenv("ONLY")){string o=getenv("ONLY");if((int)count(o.begin(),o.end(),'(')!=n)continue;}
  const char*RW=getenv("ROOT");const bool CHOICE=RW&&string(RW)=="choice"; // any start, chosen tree by tree
  int big=RW?n-1:n/2;genTo(RW?n:max(1,n/2));
  // types of branches (at most half the tree) and how each can split
  vector<int>ty(R.size(),-1);map<int,int>num;vector<int>tsize;vector<set<vector<int>>>o;
  auto type=[&](int t){if(ty[t]<0){auto r=num.emplace(desc(t,depth),num.size());if(r.second){tsize.push_back(R[t].size);o.push_back({});}ty[t]=r.first->second;}return ty[t];};
  auto bigfirst=[&](vector<int>&v){sort(v.begin(),v.end(),[&](int a,int b){return tsize[a]!=tsize[b]?tsize[a]>tsize[b]:a<b;});};
  for(int sz=1;sz<=big;sz++)for(int t:bySize[sz]){int T=type(t);vector<int>k;for(int c:R[t].ch)k.push_back(type(c));bigfirst(k);o[T].insert(k);}
  // centroid roots: every multiset of branches of at most half the tree
  map<vector<int>,set<vector<int>>>rootsplit;map<vector<int>,vector<int>>example;
  if(RW)for(int t:bySize[n]){if(!isroot(t,RW))continue;if(getenv("ONLY")){static int want=-1;if(want<0)for(int u_:bySize[n])if(canon(u_)==getenv("ONLY"))want=desc(u_,depth);if(desc(t,depth)!=want)continue;}vector<int>key{desc(t,depth)},k;for(int c:R[t].ch)k.push_back(type(c));bigfirst(k);rootsplit[key].insert(k);example.emplace(key,R[t].ch);}
  else {vector<int>cur;function<void(int,int)>rec=[&](int left,int maxid){if(!left){vector<int>key,k;for(int c:cur){if(depth>1)key.push_back(desc(c,depth-1));k.push_back(type(c));}sort(key.begin(),key.end());bigfirst(k);rootsplit[key].insert(k);example.emplace(key,cur);return;}
     for(int sz=1;sz<=min(left,n/2);sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(n-1,INT_MAX);}
  int NT=tsize.size();vector<vector<vector<int>>>opt(NT+rootsplit.size());tsize.resize(NT+rootsplit.size(),n);
  for(int t=0;t<NT;t++)opt[t].assign(o[t].begin(),o[t].end());
  vector<int>roots;vector<vector<int>>ex;{int i=NT;for(auto&x:rootsplit){opt[i].assign(x.second.begin(),x.second.end());roots.push_back(i++);ex.push_back(example[x.first]);}}
  unordered_map<u64,bool>memo;long long nodes=0;time_t t0=time(0);bool out=false;
  typedef vector<pair<int,int>> Pend; // (number, type)
  function<bool(u,u,Pend&)>win=[&](u N,u L,Pend&P)->bool{
   if(P.empty())return true;if(out)return false;if(!(++nodes&4095)&&difftime(time(0),t0)>limit){out=true;return false;}
   // mirror image: keep the smaller of the two keys
   u64 a,b;{Pend q=P;for(auto&e:q)e.first=n-1-e.first;sort(q.begin(),q.end());u M=0;for(int i=0;i<n;i++)if(N>>i&1)M|=1u<<(n-1-i);
    auto mk=[&](u N_,const Pend&p){u64 h=mix((u64)N_<<32|L);for(auto&e:p)h=mix(h^((u64)e.second<<8|e.first));return h;};a=mk(N,P);b=mk(M,q);}
   u64 key=min(a,b);auto it=memo.find(key);if(it!=memo.end())return it->second;
   // the player picks a node; large branches first
   vector<int>order(P.size());iota(order.begin(),order.end(),0);stable_sort(order.begin(),order.end(),[&](int i,int j){return tsize[P[i].second]>tsize[P[j].second];});
   // PICK=big or small: the player may only take a largest (smallest) waiting branch
   static const char*PK=getenv("PICK");if(PK&&(PK[0]=='e'||PK[0]=='m')){auto far=[&](int i){return min(P[i].first,n-1-P[i].first);};int want=far(order[0]);for(int i:order)want=PK[0]=='e'?min(want,far(i)):max(want,far(i));order.erase(remove_if(order.begin(),order.end(),[&](int i){return far(i)!=want;}),order.end());}
   else if(PK){int want=tsize[P[order[PK[0]=='b'?0:order.size()-1]].second];order.erase(remove_if(order.begin(),order.end(),[&](int i){return tsize[P[i].second]!=want;}),order.end());}
   bool res=false;for(int i:order){int x=P[i].first,T=P[i].second;Pend rest=P;rest.erase(rest.begin()+i);bool all=true;
    for(auto&kids:opt[T]){ // the opponent picks a split
     Pend now=rest;
     function<bool(size_t,u,u,int)>place=[&](size_t j,u N_,u L_,int prevy)->bool{
      if(j==kids.size()){if(runs(L_)>BL||runs(N_)>BN)return false;Pend q=now;sort(q.begin(),q.end());if(BW<99){u z=0;for(auto&e:q)z|=1u<<e.first;if(runs(z)>BW)return false;}return win(N_,L_,q);}
      int c=kids[j];int from=(j&&kids[j-1]==c)?prevy+1:0; // equal children: numbers in increasing order
      for(int l=n-1;l>=1;l--){if(L_>>l&1)continue;for(int y:{x-l,x+l}){if(y<from||y<0||y>=n||(N_>>y&1))continue;bool push=tsize[c]>1;if(push)now.push_back({y,c});bool r=place(j+1,N_|1u<<y,L_|1u<<l,y);if(push)now.pop_back();if(r)return true;}}
      return false;};
     if(!place(0,N,L,-1)){all=false;break;}}
    if(all){res=true;break;}}
   if(!out)memo[key]=res;return res;};
  if(CHOICE){map<int,int>at;{int i=NT;for(auto&x:rootsplit)at[x.first[0]]=i++;} unordered_map<string,int>byc;for(int t:bySize[n])byc[canon(t)]=t;
   vector<char>seen(R.size(),0);unordered_map<int,bool>res;long trees=0,lostT=0;string ex1;
   for(int t:bySize[n]){if(seen[t])continue;
    vector<vector<int>>adj(1);function<void(int,int)>grow=[&](int r,int v){for(int c:R[r].ch){int w=adj.size();adj.push_back({v});adj[v].push_back(w);grow(c,w);}};grow(t,0);
    function<string(int,int)>cs=[&](int v,int up){vector<string>k;for(int w:adj[v])if(w!=up)k.push_back(cs(w,v));sort(k.begin(),k.end());string z="(";for(auto&x:k)z+=x;return z+")";};
    vector<pair<int,int>>rt;for(int v=0;v<n;v++){int big=0;function<int(int,int)>sz=[&](int a,int up){int z=1;for(int w:adj[a])if(w!=up){int y=sz(w,a);if(a==v)big=max(big,y);z+=y;}return z;};sz(v,-1);int u_=byc.at(cs(v,-1));seen[u_]=1;rt.push_back({big,u_});}
    sort(rt.begin(),rt.end()); // the centroid first
    trees++;bool w=false;for(auto&q:rt){int d=desc(q.second,depth);auto it=res.find(d);bool g;if(it!=res.end())g=it->second;else{int T=at.at(d);g=false;for(int r=0;r<=(n-1)/2&&!g;r++){Pend P{{r,T}};g=win(1u<<r,0,P);}if(out)break;res[d]=g;}if(g){w=true;break;}}
    if(out)break;if(!w){lostT++;if(ex1.empty())ex1=canon(t);if(getenv("FIRST"))break;}}
   if(out){printf("depth %d n %d: not decided in %.0f s\n",D,n,limit);break;}
   printf("depth %d n %d, best start per tree: %s (%ld of %ld trees lose%s%s), %zu states, %.0f s\n",D,n,lostT?"LOSE":"win",lostT,trees,lostT?", first ":"",ex1.c_str(),memo.size(),difftime(time(0),t0));fflush(stdout);
   if(lostT&&(n>=nmax||getenv("FIRST")))break;continue;}
  int lost=0;string first;for(size_t q=0;q<roots.size();q++){int T=roots[q];bool w=false;for(int r=0;r<=(n-1)/2&&!w;r++){Pend P{{r,T}};w=win(1u<<r,0,P);}if(out)break;
   if(!w){lost++;if(first.empty()){function<string(int)>show=[&](int t){string s="(";for(int c:R[t].ch)s+=show(c);return s+")";};first="(";for(int t:ex[q])first+=show(t);first+=")";}}
   if(lost&&getenv("FIRST"))break;}
  if(out){printf("depth %d n %d: not decided in %.0f s\n",D,n,limit);break;}
  printf("depth %d n %d: %s (%d of %zu starting descriptions lose%s%s), %zu states, %.0f s\n",D,n,lost?"LOSE":"win",lost,roots.size(),lost?", first e.g. ":"",first.c_str(),memo.size(),difftime(time(0),t0));fflush(stdout);
  if(lost>0&&(n>=nmax||getenv("FIRST")))break;}
}
