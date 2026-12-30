// Pieces and stacking for the checks of BRICKS11.md. Long pieces: deep letters d g i j by the ENDS11 writer's build()
// (assemble.cpp), lobster letters 0..3 by reader B's label() (lib.h). Nothing else is borrowed. Whole trees are tested here.
#pragma once
#include <bits/stdc++.h>
#include <atomic>
#include <mutex>
#include <thread>
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
namespace deepw {
using namespace std;
#define main writer_main
#include "../ends11/assemble.cpp"
#undef main
}
static mt19937 R;
static int rnd(int k){return R()%k;}
#define NEED(c,msg) do{if(!(c)){fprintf(stderr,"FAILED: %s (line %d)\n",msg,__LINE__);exit(1);}}while(0)
static bool isDeep(char c){return c=='d'||c=='g'||c=='i'||c=='j';}
static bool isDeepW(const W&w){return isDeep(w[0]);}
// branch at a spine node as a list of (parent index within letter) ; index 0 is the spine node
static vector<int> letterPar(char c){
  switch(c){case '0':return{-1};case '1':return{-1,0};case '2':return{-1,0,1};case '3':return{-1,0,1,1};
    case 'd':return{-1,0,1,2};           // leg of 3
    case 'g':return{-1,0,1,1,3};         // node with arms 1 and 2
    case 'i':return{-1,0,1,2,1,4};       // arms 2 and 2
    case 'j':return{-1,0,1,2,1,4,4};     // arm of 2 and a node with two leaves
  } NEED(false,"letter");return{};}
static int lnodes(const W&w){int n=0;for(char c:w)n+=letterPar(c).size();return n;}
// ---------- the tree
static int NN;static vector<int>COL;static vector<pair<int,int>>ED;static vector<vector<int>>ADJ;
static void newTree(){NN=0;ED.clear();ADJ.clear();}
static int addNode(){ADJ.push_back({});return NN++;}
static void addEdge(int a,int b){ED.push_back({a,b});ADJ[a].push_back(b);ADJ[b].push_back(a);}
typedef vector<vector<int>> Path; // letters: groups, spine node first
// a stretch from node `from` (or -1) to node `to` (or -1)
static Path hang(const W&w,int from,int to){Path p;int last=from;for(char c:w){auto par=letterPar(c);vector<int>g;for(int i=0;i<(int)par.size();i++){g.push_back(addNode());if(i)addEdge(g[par[i]],g[i]);}if(last>=0)addEdge(last,g[0]);last=g[0];p.push_back(g);}if(to>=0)addEdge(last,to);return p;}
static void colour(){COL.assign(NN,-1);vector<int>q{0};COL[0]=0;for(size_t i=0;i<q.size();i++)for(int y:ADJ[q[i]])if(COL[y]<0){COL[y]=1-COL[q[i]];q.push_back(y);}
  NEED((int)q.size()==NN&&(int)ED.size()==NN-1,"not a tree");for(auto&a:ADJ)NEED(a.size()<=3,"degree");}
static W letters(const Path&p){W w;for(auto&g:p){ // recognise the letter from its group
    vector<int>par(g.size(),-1);for(size_t i=1;i<g.size();i++){bool f=false;for(size_t j=0;j<i;j++)for(int y:ADJ[g[i]])if(y==g[j]){par[i]=j;f=true;}NEED(f,"group");}
    char found=0;for(char c:string("0123dgij"))if(letterPar(c)==par){found=c;break;}NEED(found,"unknown letter");w+=found;}return w;}
static vector<int>flat(const Path&p){vector<int>o;for(auto&g:p)o.insert(o.end(),g.begin(),g.end());return o;}
static int nodesOn(const vector<int>&ns,int c){int k=0;for(int x:ns)k+=COL[x]==c;return k;}
// ---------- blocks
struct Block{vector<pair<int,int>>v;
  array<int,2>size()const{array<int,2>a{0,0};for(auto&x:v)a[COL[x.first]]++;return a;}
  int place(int n)const{for(auto&x:v)if(x.first==n)return x.second;NEED(false,"node not in block");return -1;}
  int depth(int n)const{return size()[COL[n]]-1-place(n);}
  void flip(){auto a=size();for(auto&x:v)x.second=a[COL[x.first]]-1-x.second;}};
static Block stackBlocks(const vector<Block>&bs){Block o;array<int,2>off{0,0};for(auto&b:bs){for(auto&x:b.v)o.v.push_back({x.first,x.second+off[COL[x.first]]});auto a=b.size();off[0]+=a[0];off[1]+=a[1];}return o;}
// ---------- a long piece: first spine node on place p of its side, last on place q
static long PIECES[2],FALLBACK;
// direct search for one piece (when the ENDS11 writer's assembler, which is not the walk, gives up)
static vector<int>directDeep(const Path&path,int a,int b){ ::T t;map<int,int>id;vector<int>ns=flat(path);for(int v:ns)id[v]=t.add(COL[v]^COL[ns[0]]);for(auto&e:ED)if(id.count(e.first)&&id.count(e.second))t.edge(id[e.first],id[e.second]);
  vector<int>o=solve(t,{{0,a},{id[path.back()[0]],b}},t.n-2,400,3000);if(!o.empty()&&!isAlpha(t,o))o.clear();return o;}
static Block piece(const Path&path,int p,int q){
  W w=letters(path);vector<int>ns=flat(path);int f=path[0][0],l=path.back()[0];int A=nodesOn(ns,COL[f]),B=nodesOn(ns,COL[l]);bool deep=isDeepW(w);
  for(char c:w)NEED(isDeep(c)==deep,"one stretch, one alphabet");
  NEED((int)ns.size()>=(deep?22:26),"piece short");NEED(p>=0&&p<A&&q>=0&&q<B,"place out of range");NEED(!(COL[f]==COL[l]&&p==q),"same place");
  auto D=[](int x,int y){return min(x,y)<=4&&(min(x,y)>0||max(x,y)>=5);};bool low=D(p,q),top=D(A-1-p,B-1-q);NEED(low||top,"not a D pair");
  vector<int>out;
  if(deep){int a=p,b=q;if(!low){a=A-1-p;b=B-1-q;}deepw::Lab L;if(deepw::build(w,a,b,L))for(auto&x:L)out.insert(out.end(),x.begin(),x.end());
    else{out=directDeep(path,a,b);NEED(!out.empty(),("deep piece not labelled "+w+" "+to_string(a)+" "+to_string(b)).c_str());FALLBACK++;}
    NEED(out.size()==ns.size(),"size");if(!low)for(size_t i=0;i<ns.size();i++)out[i]=nodesOn(ns,COL[ns[i]])-1-out[i];}
  else{NEED(!excludedPair(w,p,q),"excluded pair");bool ok=false;for(int k=0;k<20&&!ok;k++){labCalls=0;ok=label(w,p,q,out);}NEED(ok,"lobster piece not labelled");}
  Block b;for(size_t i=0;i<ns.size();i++)b.v.push_back({ns[i],out[i]});
  NEED(b.place(f)==p&&b.place(l)==q,"piece ends");PIECES[deep]++;return b;}
// near end on place p, far end anything allowed (D pair, counted from the bottom)
static Block pieceNear(const Path&path,int p){vector<int>ns=flat(path);int f=path[0][0],l=path.back()[0];int B=nodesOn(ns,COL[l]);
  int q=p>=5?(rnd(2)?4:1):(rnd(2)?5:6);if(COL[f]==COL[l]&&q==p)q=p>=5?2:7;NEED(q<B,"far place");return piece(path,p,q);}
// ---------- test from the definition: places fill each side, lengths 1..n-1, alpha
static bool isGood(const Block&o){
  if((int)o.v.size()!=NN)return false;vector<int>pl(NN,-1);for(auto&x:o.v){if(pl[x.first]>=0)return false;pl[x.first]=x.second;}
  int sz[2]={0,0};for(int v=0;v<NN;v++)sz[COL[v]]++;vector<int>lab(NN);vector<char>seen(NN),diff(NN);
  for(int v=0;v<NN;v++){if(pl[v]<0||pl[v]>=sz[COL[v]])return false;lab[v]=COL[v]==0?sz[0]-1-pl[v]:sz[0]+pl[v];if(seen[lab[v]])return false;seen[lab[v]]=1;}
  for(auto&e:ED){int d=abs(lab[e.first]-lab[e.second]);if(d<1||d>=NN||diff[d])return false;diff[d]=1;if((lab[e.first]<sz[0])==(lab[e.second]<sz[0]))return false;}return true;}
static Block damaged(Block o){int i,j;do{i=rnd(o.v.size());j=rnd(o.v.size());}while(COL[o.v[i].first]!=COL[o.v[j].first]||i==j);swap(o.v[i].second,o.v[j].second);return o;}
// ---------- words
static bool rich(const W&w){if(w.find("000")!=W::npos)return false;for(int i=0;i+8<=(int)w.size();i++){bool odd=true,a=true,b=true;for(int k=0;k<8;k++){char c=w[i+k];odd&=c=='1'||c=='3';a&=c==(k%2?'2':'0');b&=c==(k%2?'0':'2');}if(odd||a||b)return false;}return true;}
// at least `target` nodes (at most target+6)
static W deepWord(int target){W w;int style=rnd(4);string al=style==0?"d":style==1?"j":style==2?"gj":"dgij";while(lnodes(w)<target)w+=rnd(6)?al[rnd(al.size())]:"dgij"[rnd(4)];return w;}
static W lobWord(int target){W w;int style=rnd(3),t=0;while(lnodes(w)<target){NEED(++t<100000,"no word");char c=style==0?'0'+rnd(4):style==1?(rnd(8)?'3':'0'):(rnd(8)?'0':'2');if(rnd(8)==0||t>4*target)c='0'+rnd(4);
    if(rich(w.substr(w.size()>7?w.size()-7:0)+c))w+=c;}NEED(rich(w),"rich");return w;}
// ---------- the small blocks U = a bare node u + the first letters; found by search, tested from the definition
struct Row{vector<int>pl;bool ok=false;};
static map<tuple<W,int,int>,Row>TB; // (letters, place of u, depth of the last spine node x)
static const Row& small(const W&hw,int d,int dl){
  auto k=make_tuple(hw,d,dl);auto it=TB.find(k);if(it!=TB.end())return it->second;Row r;
  ::T t;int u=t.add(0),last=u,s=1;for(char c:hw){auto par=letterPar(c);vector<int>g;for(int i=0;i<(int)par.size();i++){int col=s;for(int j=i;j>0;j=par[j])col^=1;g.push_back(t.add(col));if(i)t.edge(g[par[i]],g[i]);}t.edge(last,g[0]);last=g[0];s^=1;}
  int sx=t.sz[t.side[last]]-1-dl;if(d<t.sz[0]&&sx>=0){vector<int>o=solve(t,{{u,d},{last,sx}},t.n-2,40,20000);if(!o.empty()&&isAlpha(t,o)){r.pl=o;r.ok=true;}}
  return TB[k]=r;}
// smallest depth of x for u on place d, or -1
static int minDl(const W&hw,int d){for(int dl=0;dl<=9;dl++)if(small(hw,d,dl).ok)return dl;return -1;}
static int otherCount(char c){auto par=letterPar(c);int k=0;for(int i=1;i<(int)par.size();i++){int col=0;for(int j=i;j>0;j=par[j])col^=1;k+=col;}return k;}
static int ownCount(char c){return letterPar(c).size()-otherCount(c);}
static Block ublock(int uu,const Path&head,int d,int dl){W hw=letters(head);const Row&r=small(hw,d,dl);NEED(r.ok,("no small block "+hw+" d="+to_string(d)).c_str());
  Block U;U.v.push_back({uu,r.pl[0]});vector<int>fl=flat(head);for(size_t i=0;i<fl.size();i++)U.v.push_back({fl[i],r.pl[i+1]});
  NEED(U.place(uu)==d&&U.depth(head.back()[0])==dl,"small block in tree colours");return U;}
