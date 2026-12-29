// referee A's walk on 0123abcde. usage: walk rows.txt walk | walk rows.txt words MAXNODES out.txt
// A configuration is a node of the (minimised) trie of block words: a place in a block part way, or, if its
// "done" mask has bit q, a chain ending on place q.  Joins used: ring; shared node x+d... via d only and e.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static const char AL[]="edabc0123"; const int L=9;
static const int SZ[L]={1,2,3,4,5,3,4,5,6};
static int lid(char c){return strchr(AL,c)-AL;}
// branch lists -> the splits of a letter into two letters (both orders), from the table
static vector<pair<int,int>> SP[L];
static void mksplits(){ vector<vector<int>> br={{},{0},{1},{2},{3},{0,0},{0,1},{0,2},{0,3}};
  for(int i=0;i<L;i++)for(int j=0;j<L;j++){auto v=br[i];v.insert(v.end(),br[j].begin(),br[j].end());sort(v.begin(),v.end());
    for(int k=0;k<L;k++)if(br[k]==v)SP[k].push_back({i,j});} }
struct TN{array<int,L>c{};u64 end=0;};
static vector<TN> T(1),D(1); static int RT[64],CAPR,CAPN;
static void load(const char*p){
  auto nn=[&]{T.push_back(TN{});return (int)T.size()-1;};
  int root[64];for(int i=0;i<64;i++)root[i]=nn(); int cap=nn();
  auto add=[&](int r,const string&w,int q){assert(q>=0&&q<64);int n=r;for(char c:w){int l=lid(c);if(!T[n].c[l]){int m=nn();T[n].c[l]=m;}n=T[n].c[l];}T[n].end|=1ull<<q;};
  ifstream f(p);string line;long nr=0;
  while(getline(f,line)){istringstream s(line);string k,a,w;int q,fl,x;s>>k>>a>>w>>q>>fl>>x;nr++;string r(w.rbegin(),w.rend());
    if(k=="B"){int pp=stoi(a);add(root[pp],w,q);add(root[q],r,pp);}                       // block, turned block
    else{add(cap,w,q);add(root[q],r+"e",x);}                                            // cap block, turned
  }
  map<pair<array<int,L>,u64>,int> M;vector<int> cls(T.size(),0);
  for(int n=T.size()-1;n>0;n--){array<int,L>k;bool any=T[n].end;for(int l=0;l<L;l++){k[l]=T[n].c[l]?cls[T[n].c[l]]:0;any|=k[l]!=0;}
    if(!any)continue;auto it=M.find({k,T[n].end});if(it==M.end()){D.push_back(TN{k,T[n].end});it=M.insert({{k,T[n].end},D.size()-1}).first;}cls[n]=it->second;}
  for(int i=0;i<64;i++)RT[i]=cls[root[i]]; CAPR=cls[cap];
  fprintf(stderr,"rows %ld, trie %zu, minimal %zu\n",nr,T.size(),D.size());vector<TN>().swap(T);
}
typedef vector<int> Set;
static void step(const Set&s,int l,Set&o){
  static vector<u32>mark;static u32 st=0;if(mark.size()<D.size())mark.assign(D.size(),0);st++;o.clear();
  u64 done=0;for(int n:s)done|=D[n].end;
  static vector<int>src;src=s;for(u64 m=done;m;m&=m-1){int q=__builtin_ctzll(m);if(RT[q])src.push_back(RT[q]);}
  auto put=[&](int n){if(n&&mark[n]!=st){mark[n]=st;o.push_back(n);}};
  for(int n:src)put(D[n].c[l]);
  // shared node: the node gets mu1 from a block ending there on place 0, and mu2 from a block starting there on own number 0
  bool z[L]={0};for(int m=0;m<L;m++){for(int n:src){int c=D[n].c[m];if(c&&(D[c].end&1)){z[m]=1;break;}}}
  for(int r=0;r<3;r++)for(int m=0;m<L;m++)if(!z[m])for(auto&pr:SP[m])if(z[pr.first]){int c=D[RT[0]].c[pr.second];if(c&&(D[c].end&1)){z[m]=1;break;}}
  for(auto&pr:SP[l])if(z[pr.first]&&RT[0])put(D[RT[0]].c[pr.second]);
  sort(o.begin(),o.end());
}
// parity: v e is a parity word iff v = x0 y1 x1 ... y_t x_t with x in {e,0}, y in {a,c}, t odd
static int kind(int k,int l){ if(k==4)return 4; bool x=l==0||l==5, y=l==2||l==4; if(k<2)return x?k+2:4; return y?1-(k-2):4; }
static bool finishes(const Set&s){Set o;step(s,0,o);for(int n:o)if(D[n].end)return true;return false;}
int main(int argc,char**argv){
  mksplits();load(argv[1]);Set start={CAPN};
  // the cap alone is a chain ending on place 0: a node whose only property is done 0
  D.push_back(TN{});D.back().end=1;int capalone=D.size()-1;start={capalone};if(CAPR)start.push_back(CAPR);sort(start.begin(),start.end());
  if(string(argv[2])=="walk"){
    struct S{size_t off;u32 len;uint8_t k,n;int par;char let;};vector<S>V;vector<int>pool;vector<vector<u32>>watch(D.size());
    vector<u32>mk(D.size(),0);u32 stp=0;priority_queue<pair<long,int>,vector<pair<long,int>>,greater<pair<long,int>>>Q;long refused=0,followed=0,par=0;
    auto word=[&](int i){string w;while(V[i].par>=0){w+=V[i].let;i=V[i].par;}reverse(w.begin(),w.end());return w;};
    auto push=[&](const Set&s,int k,int n,int p,char let){ // add unless covered by a kept state
      stp++;for(int x:s)mk[x]=stp;
      for(int x:s)for(u32 j:watch[x]){S&t=V[j];if(t.len>s.size()||t.n<n||(t.k!=k&&t.k!=4))continue;u32 i=0;while(i<t.len&&mk[pool[t.off+i]]==stp)i++;if(i==t.len)return;}
      V.push_back({pool.size(),(u32)s.size(),(uint8_t)k,(uint8_t)n,p,let});pool.insert(pool.end(),s.begin(),s.end());int id=V.size()-1;
      if(!s.empty()){int b=s[0];for(int x:s)if(watch[x].size()<watch[b].size())b=x;watch[b].push_back(id);} // empty sets are never dropped against
      Q.push({(long)s.size()*64+28-n,id});};
    push(start,0,1,-1,0);
    while(!Q.empty()){int i=Q.top().second;Q.pop();followed++;S s=V[i];Set cur(pool.begin()+s.off,pool.begin()+s.off+s.len),o;
      // the tree of v e has n+1 nodes
      if(finishes(cur)){}else{if(s.k==3)par++;else if(s.n+1>27){if(refused++<10)printf("REFUSED %se %d\n",word(i).c_str(),s.n+1);}}
      for(int l=0;l<L;l++){step(cur,l,o);push(o,kind(s.k,l),min(28,s.n+SZ[l]),i,AL[l]);}
      if(followed%50000==0)fprintf(stderr,"followed %ld kept %zu queue %zu refused %ld\n",followed,V.size(),Q.size(),refused);
    }
    printf("states followed %ld, refused %ld, excused-parity states %ld\n",followed,refused,par);return refused!=0;
  }
  // every word v e of at most MAX nodes with no chain.  memo: (set, node budget) below which nothing fails
  int MAX=atoi(argv[3]);FILE*f=fopen(argv[4],"w");map<Set,int>ids;unordered_map<u64,u64>memo; // value: number of words below
  long words=0,fails=0;string w;
  function<pair<bool,u64>(const Set&,int)>go=[&](const Set&s,int nodes){ // nodes = 1 + letters so far
    auto it=ids.emplace(s,ids.size()).first;u64 key=(u64)it->second*64+nodes;auto m=memo.find(key);if(m!=memo.end())return make_pair(true,m->second);
    bool clean=true;u64 cnt=0;if(nodes+1<=MAX){cnt=1;if(!finishes(s)){clean=false;fails++;fprintf(f,"%se %d\n",w.c_str(),nodes+1);}}
    Set o;for(int l=0;l<L;l++){if(nodes+SZ[l]+1>MAX)continue;step(s,l,o);w+=AL[l];auto r=go(o,nodes+SZ[l]);w.pop_back();clean&=r.first;cnt+=r.second;}
    if(clean)memo[key]=cnt;return make_pair(clean,cnt);};
  auto r=go(start,1);printf("words of at most %d nodes: %llu, without a chain %ld\n",MAX,(unsigned long long)r.second,fails);fclose(f);
}
