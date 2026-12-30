// Can a player who knows only a bounded description of each unbuilt branch always finish? (exact AND/OR search)
// State: numbers used, lengths used, and for each numbered node with something still to hang on it (number, description).
// Move: pick one such node; the opponent says how its branch splits (any split consistent with the description);
// place all its children. Root = a centroid; its number is chosen knowing its description. Winning for n nodes means a
// rule "state -> move -> state" that builds every tree on n nodes.
// Description of depth d: d = 1 the number of nodes; d = 2 the sizes of the child branches; d = 3 their depth-2
// descriptions; and so on (d = 99: the whole shape).
// Usage: [BLOCKS="lengths numbers waiting"] ./game depth nmax [seconds]   (limits on every state: the bounded numbers)
#include <bits/stdc++.h>
using namespace std; typedef uint32_t u;
struct RT{vector<int>ch;int size;}; // rooted trees, children as ids
vector<RT>R;vector<vector<int>>bySize;
void gen(int nmax){bySize.assign(nmax+1,{});R.push_back({{},1});bySize[1]={0};
 for(int s=2;s<=nmax;s++){vector<int>cur;function<void(int,int)>rec=[&](int left,int maxid){if(!left){R.push_back({cur,s});bySize[s].push_back(R.size()-1);return;}
   for(int sz=1;sz<=left;sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(s-1,INT_MAX);}}
static inline int runs(u x){return __builtin_popcount(x&~(x<<1));}
int main(int ac,char**av){int BL=99,BN=99,BW=99;if(getenv("BLOCKS"))sscanf(getenv("BLOCKS"),"%d %d %d",&BL,&BN,&BW); // most blocks of: lengths used, numbers used, waiting numbers
 int D=atoi(av[1]),nmax=atoi(av[2]);double limit=ac>3?atof(av[3]):1e9;gen(nmax);
 // types: description of each rooted tree at depth D (and of lower depths, built level by level)
 vector<int>ty(R.size());{vector<int>prev(R.size());for(size_t i=0;i<R.size();i++)prev[i]=R[i].size;
  int levels=min(D,nmax+1)-1;for(int l=0;l<levels;l++){map<vector<int>,int>id;vector<int>nx(R.size());for(size_t i=0;i<R.size();i++){vector<int>k{R[i].size};for(int c:R[i].ch)k.push_back(prev[c]);sort(k.begin()+1,k.end());auto it=id.emplace(k,id.size()).first;nx[i]=it->second;}prev=nx;}
  map<pair<int,int>,int>id;for(size_t i=0;i<R.size();i++)ty[i]=id.emplace(make_pair(R[i].size,prev[i]),id.size()).first->second;}
 int NT=*max_element(ty.begin(),ty.end())+1;vector<int>tsize(NT);vector<vector<vector<int>>>opt(NT); // how a branch of this type can split
 {vector<set<vector<int>>>o(NT);for(size_t i=0;i<R.size();i++){tsize[ty[i]]=R[i].size;vector<int>k;for(int c:R[i].ch)k.push_back(ty[c]);sort(k.begin(),k.end(),[&](int a,int b){return make_pair(R[0].size,a)<make_pair(R[0].size,b);});o[ty[i]].insert(k);}
  for(int t=0;t<NT;t++){opt[t].assign(o[t].begin(),o[t].end());for(auto&v:opt[t])sort(v.begin(),v.end(),[&](int a,int b){return tsize[a]!=tsize[b]?tsize[a]>tsize[b]:a<b;});}}
 for(int n=2;n<=nmax;n++){
  unordered_map<string,bool>memo;long long nodes=0;time_t t0=time(0);bool out=false;
  typedef vector<pair<int,int>> Pend; // (number, type)
  function<bool(u,u,Pend&)>win=[&](u N,u L,Pend&P)->bool{
   if(P.empty())return true;if(out)return false;if(!(++nodes&4095)&&difftime(time(0),t0)>limit){out=true;return false;}
   // mirror image: keep the smaller of the two keys
   string a,b;{Pend q=P;for(auto&e:q)e.first=n-1-e.first;sort(q.begin(),q.end());u M=0;for(int i=0;i<n;i++)if(N>>i&1)M|=1u<<(n-1-i);
    auto mk=[&](u N_,const Pend&p){string k((char*)&N_,4);k.append((char*)&L,4);for(auto&e:p){k+=(char)e.first;k.append((char*)&e.second,2);}return k;};a=mk(N,P);b=mk(M,q);}
   string&key=a<b?a:b;auto it=memo.find(key);if(it!=memo.end())return it->second;
   // the player picks a node; large branches first
   vector<int>order(P.size());iota(order.begin(),order.end(),0);stable_sort(order.begin(),order.end(),[&](int i,int j){return tsize[P[i].second]>tsize[P[j].second];});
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
  // every centroid-rooted type must be winnable
  set<int>roots;map<int,int>example;for(int t:bySize[n]){int big=0;for(int c:R[t].ch)big=max(big,R[c].size);if(2*big<=n&&!roots.count(ty[t])){roots.insert(ty[t]);example[ty[t]]=t;}}
  // at a centroid only the splits with no child over half are possible
  auto saved=opt;for(int t:roots){vector<vector<int>>k;for(auto&v:opt[t]){bool ok=true;for(int c:v)ok&=2*tsize[c]<=n;if(ok)k.push_back(v);}opt[t]=k;}
  int lost=0;string first;for(int T:roots){bool w=false;for(int r=0;r<=(n-1)/2&&!w;r++){Pend P{{r,T}};w=win(1u<<r,0,P);}if(out)break;
   if(!w){lost++;if(first.empty()){function<string(int)>show=[&](int t){string s="(";for(int c:R[t].ch)s+=show(c);return s+")";};first=show(example[T]);}}}
  opt=saved;
  if(out){printf("depth %d n %d: not decided in %.0f s\n",D,n,limit);break;}
  printf("depth %d n %d: %s (%d of %zu starting descriptions lose%s%s), %zu states, %.0f s\n",D,n,lost?"LOSE":"win",lost,roots.size(),lost?", first e.g. ":"",first.c_str(),memo.size(),difftime(time(0),t0));fflush(stdout);
  if(lost>0&&n>=nmax)break;}
}
