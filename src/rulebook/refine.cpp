// refine.cpp: start from a base note (BASE="depth flags") and add one fact to a description only where the game is lost.
// A split is (description, fact); it stays for all larger sizes (more knowledge never turns a win into a loss).
// Usage: [BLOCKS="2 3 2"] ./refine nmin nmax [seconds per size]
#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; typedef uint32_t u; typedef uint64_t u64;
struct RT{vector<int>ch;int size;}; // rooted trees, children as ids
vector<RT>R;vector<vector<int>>bySize(1);
void genTo(int s){while((int)bySize.size()<=s){int z=bySize.size();bySize.push_back({});if(z==1){R.push_back({{},1});bySize[1]={(int)R.size()-1};continue;}vector<int>cur;
  function<void(int,int)>rec=[&](int left,int maxid){if(!left){R.push_back({cur,z});bySize[z].push_back(R.size()-1);return;}for(int sz=1;sz<=left;sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(z-1,INT_MAX);}}
static map<vector<int>,int>ids;static int id(const vector<int>&k){return ids.emplace(k,ids.size()).first->second;}
static bool cater(int t){int big=-1,k=0;for(int c:R[t].ch)if(R[c].size>1){big=c;k++;}return k==0||(k==1&&cater(big));}
static int kind(int t){int e=t;while(R[e].ch.size()==1)e=R[e].ch[0];if(R[e].ch.empty())return 1;bool star=true;for(int c:R[e].ch)if(R[c].size>1)star=false;return star?2:cater(t)?3:0;}

static map<tuple<int,int,int,int>,int>memoF;
static int desc(int t,int d,int fl){auto k_=make_tuple(t,d,fl,0);auto it=memoF.find(k_);if(it!=memoF.end())return it->second;
 int e=t,len=0;if(fl&1)while(R[e].ch.size()==1){e=R[e].ch[0];len++;}
 vector<int>k{d,fl,R[t].size,len,(fl&2)?kind(t):0};if(d>1){vector<int>c;for(int x:R[e].ch)c.push_back(desc(x,d-1,fl));sort(c.begin(),c.end());k.insert(k.end(),c.begin(),c.end());}
 return memoF[k_]=id(k);}
// base note: env BASE="depth flags" (flags 1 stems, 2 branch names); default "3 0"
static int BD=3,BF=0;
static int leaves(int t){if(R[t].ch.empty())return 1;int z=0;for(int c:R[t].ch)z+=leaves(c);return z;}
static int hgt(int t){int h=0;for(int c:R[t].ch)h=max(h,1+hgt(c));return h;}
static const int NF=5;static const char*FN[NF]={"leaves in the branch","height","children's child counts","one level deeper","whole shape"};
static int fact(int t,int f,int d){switch(f){case 0:return id({-10,leaves(t)});case 1:return id({-11,hgt(t)});
 case 2:{int e=t;if(BF&1)while(R[e].ch.size()==1)e=R[e].ch[0];vector<int>v{-12};for(int c:R[e].ch)v.push_back(R[c].ch.size());sort(v.begin()+1,v.end());return id(v);}
 case 3:return desc(t,d+1,BF);default:return id({-7,t});}}
typedef map<int,int> Splits; // key -> fact
static int key(int t,const Splits&S){int k=desc(t,BD,BF);for(auto it=S.find(k);it!=S.end();it=S.find(k))k=id({-1,k,fact(t,it->second,BD)});return k;}
static int rootkey(const vector<int>&ch,const Splits&S){vector<int>v{-2};for(int c:ch)v.push_back(desc(c,BD-1,BF));sort(v.begin()+1,v.end());int k=id(v);
 for(auto it=S.find(k);it!=S.end();it=S.find(k)){vector<int>w;for(int c:ch)w.push_back(fact(c,it->second,BD-1));sort(w.begin(),w.end());w.insert(w.begin(),{-3,k});k=id(w);}return k;}
static inline int runs(u x){return __builtin_popcount(x&~(x<<1));}
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static int BL=99,BN=99,BW=99,n;static map<int,long>hist;static bool HIST=false;
struct Game{ // one partition of the branches
 vector<int>ty;map<int,int>num;vector<int>tsize,rep;vector<set<vector<int>>>o;unordered_map<u64,bool>memo;const Splits&S;
 int type(int t){if(ty[t]<0){auto r=num.emplace(key(t,S),num.size());if(r.second){tsize.push_back(R[t].size);rep.push_back(t);o.push_back({});}ty[t]=r.first->second;}return ty[t];}
 Game(const Splits&S):S(S){ty.assign(R.size(),-1);for(int sz=1;sz<=n/2;sz++)for(int t:bySize[sz]){int T=type(t);vector<int>k;for(int c:R[t].ch)k.push_back(type(c));bigfirst(k);o[T].insert(k);}}
 void bigfirst(vector<int>&v){sort(v.begin(),v.end(),[&](int a,int b){return tsize[a]!=tsize[b]?tsize[a]>tsize[b]:a<b;});}
 typedef vector<pair<int,int>> Pend;
 bool win(u N,u L,Pend&P){
  if(P.empty())return true;
  u all=(n==32)?~0u:((1u<<n)-1);{u F=all&~N,A=F;for(auto&e:P)A|=1u<<e.first;for(int l=1;l<n;l++)if(!(L>>l&1)&&!(F&((A<<l)|(A>>l))))return false;} // some unused length can no longer be drawn
  u64 a,b;{Pend q=P;for(auto&e:q)e.first=n-1-e.first;sort(q.begin(),q.end());u M=0;for(int i=0;i<n;i++)if(N>>i&1)M|=1u<<(n-1-i);
   auto mk=[&](u N_,const Pend&p){u64 h=mix((u64)N_<<32|L);for(auto&e:p)h=mix(h^((u64)e.second<<8|e.first));return h;};a=mk(N,P);b=mk(M,q);}
  u64 kk=min(a,b);auto it=memo.find(kk);if(it!=memo.end())return it->second;
  vector<int>order(P.size());iota(order.begin(),order.end(),0);stable_sort(order.begin(),order.end(),[&](int i,int j){return tsize[P[i].second]>tsize[P[j].second];});
  bool res=false,stuck=true;for(int i:order){int x=P[i].first,T=P[i].second;Pend rest=P;rest.erase(rest.begin()+i);bool ok=true;
   for(auto&kids:o[T]){Pend now=rest;bool placed=false;
    function<bool(size_t,u,u,int)>place=[&](size_t j,u N_,u L_,int prevy)->bool{
     if(j==kids.size()){if(runs(L_)>BL||runs(N_)>BN)return false;Pend q=now;sort(q.begin(),q.end());if(BW<99){u z=0;for(auto&e:q)z|=1u<<e.first;if(runs(z)>BW)return false;}placed=true;return win(N_,L_,q);}
     int c=kids[j];int from=(j&&kids[j-1]==c)?prevy+1:0;
     for(int l=n-1;l>=1;l--){if(L_>>l&1)continue;for(int y:{x-l,x+l}){if(y<from||y<0||y>=n||(N_>>y&1))continue;bool push=tsize[c]>1;if(push)now.push_back({y,c});bool r=place(j+1,N_|1u<<y,L_|1u<<l,y);if(push)now.pop_back();if(r)return true;}}
     return false;};
    bool r=place(0,N,L,-1);if(placed)stuck=false;if(!r){ok=false;break;}}
   if(ok){res=true;break;}}
  if(!res&&stuck&&HIST)hist[P.size()]++; // lost at once: whatever node is picked, some split cannot even be placed
  memo[kk]=res;return res;}
 bool start(const set<vector<int>>&splits){int T=o.size();o.push_back({});tsize.push_back(n);for(auto&ch:splits){vector<int>k;for(int c:ch)k.push_back(type(c));bigfirst(k);o[T].insert(k);}
  for(int r=0;r<=(n-1)/2;r++){Pend P{{r,T}};if(win(1u<<r,0,P))return true;}return false;}
};
static vector<vector<int>>roots; // every centroid-rooted tree, as its list of branches
static bool winsStart(const vector<int>&which,const Splits&S,Game&G){ // which: indices into roots forming one original description
 map<int,set<vector<int>>>sub;for(int i:which)sub[rootkey(roots[i],S)].insert(roots[i]);for(auto&x:sub)if(!G.start(x.second))return false;return true;}
static string shape(int t){string s="(";for(int c:R[t].ch)s+=shape(c);return s+")";}
int main(int ac,char**av){if(getenv("BLOCKS"))sscanf(getenv("BLOCKS"),"%d %d %d",&BL,&BN,&BW);int nmin=atoi(av[1]),nmax=atoi(av[2]);double limit=ac>3?atof(av[3]):1e9;
 if(getenv("BASE"))sscanf(getenv("BASE"),"%d %d",&BD,&BF);
 Splits S;
 for(n=nmin;n<=nmax;n++){time_t t0=time(0);genTo(max(1,n/2));roots.clear();
  {vector<int>cur;function<void(int,int)>rec=[&](int left,int maxid){if(!left){roots.push_back(cur);return;}for(int sz=1;sz<=min(left,n/2);sz++)for(int t:bySize[sz]){if(t>maxid)continue;cur.push_back(t);rec(left-sz,t);cur.pop_back();}};rec(n-1,INT_MAX);}
  Splits none;map<int,vector<int>>st;for(size_t i=0;i<roots.size();i++)st[rootkey(roots[i],none)].push_back(i);
  vector<vector<int>>lost;{Game G(S);HIST=getenv("HIST")!=0;hist.clear();for(auto&x:st)if(!winsStart(x.second,S,G))lost.push_back(x.second);HIST=false;}
  printf("n %d: %zu of %zu starting descriptions lose with the %zu splits carried over\n",n,lost.size(),st.size(),S.size());
  if(!hist.empty()){printf("  positions lost at once, by number of waiting nodes:");for(auto&h:hist)printf(" %d:%ld",h.first,h.second);printf("\n");}
  map<pair<int,int>,int>added;int done=0,unfixed=0;
  for(auto&which:lost){if(difftime(time(0),t0)>limit)break;
   {Game G(S);if(winsStart(which,S,G)){done++;continue;}}
   // the descriptions this start can reach
   bool fixed_=false;for(int f=0;f<NF&&!fixed_;f++){
    Splits T=S;vector<int>newk;map<int,int>sizeOf;
    for(int round=0;round<4;round++){ // split everything reachable by fact f, again if the parts need it
     set<int>seen;vector<int>stack_;for(int i:which)for(int c:roots[i])stack_.push_back(c);
     while(!stack_.empty()){int t=stack_.back();stack_.pop_back();if(seen.count(t))continue;seen.insert(t);
       for(int c:R[t].ch)stack_.push_back(c);}
     map<int,pair<set<int>,int>>parts;for(int t:seen)if(R[t].size>1){int k=key(t,T);parts[k].first.insert(fact(t,f,BD));parts[k].second=R[t].size;}
     for(auto&p:parts)if(p.second.first.size()>1&&!T.count(p.first)){T[p.first]=f;newk.push_back(p.first);sizeOf[p.first]=p.second.second;}
     {set<vector<int>>a;map<int,set<int>>rp;for(int i:which){vector<int>w;for(int c:roots[i])w.push_back(fact(c,f,BD-1));sort(w.begin(),w.end());w.insert(w.begin(),-4);rp[rootkey(roots[i],T)].insert(id(w));}
      for(auto&p:rp)if(p.second.size()>1&&!T.count(p.first)){T[p.first]=f;newk.push_back(p.first);sizeOf[p.first]=n;}}
     break;}
    Game G(T);if(!winsStart(which,T,G))continue;
    fixed_=true; // now drop every split that is not needed, largest branches first
    sort(newk.begin(),newk.end(),[&](int a,int b){return sizeOf[a]>sizeOf[b];});
    for(int k:newk){if(difftime(time(0),t0)>limit)break;Splits U=T;U.erase(k);Game H(U);if(winsStart(which,U,H))T=U;}
    for(int k:newk)if(T.count(k)){added[{f,sizeOf[k]}]++;}
    S=T;
   }
   if(fixed_)done++;else{unfixed++;printf("  no single kind of split saves (");for(int c:roots[which[0]])printf("%s",shape(c).c_str());printf(")\n");}
  }
  printf("  handled %d of %zu, unfixed %d; new splits %d:",done,lost.size(),unfixed,[&]{int z=0;for(auto&a:added)z+=a.second;return z;}());
  for(auto&a:added)printf(" [%s, %s of %d nodes x%d]",FN[a.first.first],a.first.second==n?"whole tree":"branch",a.first.second,a.second);
  printf("; total %zu; %.0f s\n",S.size(),difftime(time(0),t0));
  {Game G(S);int l2=0;if(difftime(time(0),t0)<=limit){for(auto&x:st)if(!winsStart(x.second,S,G))l2++;printf("  replay of all descriptions: %d lose\n",l2);}}
  fflush(stdout);}
}
