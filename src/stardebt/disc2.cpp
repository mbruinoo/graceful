// "The same game, longest length first" of notes/star_cutting_board.md, written from the board's words (disc.cpp not read).
//   ./disc2 depth words n [shard shards]   (trees of n nodes on stdin, one per line: "a b a b ...")   words: 0 plain, 1 stem length + branch name; depth 9 = whole tree in view
// Guesses where the words leave room (see the board entry):
//  G1 the player picks a waiting node; if it is unshown the opponent then shows its children's notes, and the player must place one of its children now.
//  G2 words=1: every branch mentioned carries size, stem length (one-child nodes from its root) and a name (path / star on a stem / caterpillar by spine end / other);
//     the depth count skips the stem: depth d lists the depth d-1 notes of the children of the node where the stem ends.
//  G3 the start node is chosen per tree with the whole tree in view; it gets number 0 (n-1 is the mirror image); "3 runs" is checked after every edge.
#include <bits/stdc++.h>
using namespace std;
int D,W,n;
map<vector<int>,int> shp; vector<vector<int>> kids; vector<int> sz;
int shape(vector<int> k){sort(k.begin(),k.end());auto it=shp.find(k);if(it!=shp.end())return it->second;int s=1;for(int c:k)s+=sz[c];kids.push_back(k);sz.push_back(s);return shp[k]=kids.size()-1;}
bool isPath(int s){while(kids[s].size()==1)s=kids[s][0];return kids[s].empty();}
int stemEnd(int s,int&k){k=0;while(kids[s].size()==1){s=kids[s][0];k++;}return s;}
int nameOf(int s){if(isPath(s))return 0;int k;int z=stemEnd(s,k);bool leaves=true;for(int c:kids[z])leaves&=kids[c].empty();if(leaves)return 1;
 int u=s;for(;;){int big=-1,cnt=0;for(int c:kids[u])if(!kids[c].empty()){big=c;cnt++;}if(cnt>1)return 3;if(!cnt)return 2;u=big;}}
map<vector<int>,int> nid; vector<int> nsize; map<pair<int,int>,int> nmemo;
int note(int s,int d){auto it=nmemo.find({s,d});if(it!=nmemo.end())return it->second;vector<int> key;int k=0,z=s;
 if(d>=9){key={9,s};}else{key={d,sz[s]};if(W){z=stemEnd(s,k);key.push_back(k);key.push_back(nameOf(s));}
  if(d>1){vector<int> c;for(int x:kids[z])c.push_back(note(x,d-1));sort(c.begin(),c.end());key.insert(key.end(),c.begin(),c.end());}}
 auto j=nid.find(key);int r;if(j!=nid.end())r=j->second;else{r=nsize.size();nsize.push_back(sz[s]);nid[key]=r;}return nmemo[{s,d}]=r;}
map<int,set<vector<int>>> splits;                       // note -> possible multisets of children's notes
set<int> seen; void learn(int s){if(!seen.insert(s).second)return;vector<int> c;for(int x:kids[s]){learn(x);c.push_back(note(x,D));}sort(c.begin(),c.end());splits[note(s,D)].insert(c);}
struct E{uint8_t num;uint8_t shown;vector<int> v; bool operator<(const E&o)const{return tie(num,shown,v)<tie(o.num,o.shown,o.v);}};
unordered_map<string,bool> memo;
bool runsOK(uint32_t U){uint32_t F=~U&((1u<<n)-1);return __builtin_popcount(F&~(F<<1))<=3;}
bool win(uint32_t U,const vector<E>&w){
 int l=n-__builtin_popcount(U); if(!l)return true;
 string K((char*)&U,4);for(auto&e:w){K+=char(e.num);K+=char(e.shown);K+=char(e.v.size());K.append((const char*)e.v.data(),e.v.size()*4);}
 auto it=memo.find(K);if(it!=memo.end())return it->second;
 bool res=false;
 for(size_t i=0;i<w.size()&&!res;i++){
  int p=w[i].num;
  auto withSplit=[&](const vector<int>&ch)->bool{       // place one child of node i
   for(size_t j=0;j<ch.size();j++){if(j&&ch[j]==ch[j-1])continue;
    for(int x:{p-l,p+l}){if(x<0||x>=n||(U>>x&1)||!runsOK(U|1u<<x))continue;
     vector<E> v;for(size_t a=0;a<w.size();a++)if(a!=i)v.push_back(w[a]);
     vector<int> rest=ch;rest.erase(rest.begin()+j);if(!rest.empty())v.push_back({(uint8_t)p,1,rest});
     if(nsize[ch[j]]>1)v.push_back({(uint8_t)x,0,{ch[j]}});
     sort(v.begin(),v.end());if(win(U|1u<<x,v))return true;}}
   return false;};
  if(w[i].shown)res=withSplit(w[i].v);
  else{res=true;for(auto&ch:splits[w[i].v[0]])if(!withSplit(ch)){res=false;break;}}
 }
 if(memo.size()>4000000)memo.clear();
 return memo[K]=res;}
int main(int c,char**v){D=atoi(v[1]);W=atoi(v[2]);n=atoi(v[3]);int si=c>5?atoi(v[4]):0,sk=c>5?atoi(v[5]):1;
 vector<vector<vector<int>>> T;string line;while(getline(cin,line)){istringstream in(line);vector<vector<int>> g(n);int a,b;while(in>>a>>b){g[a].push_back(b);g[b].push_back(a);}T.push_back(g);}
 vector<vector<int>> roots;function<int(const vector<vector<int>>&,int,int)> sh=[&](const vector<vector<int>>&g,int u,int p){vector<int>k;for(int w:g[u])if(w!=p)k.push_back(sh(g,w,u));return shape(k);};
 for(auto&g:T){vector<int> r;for(int u=0;u<n;u++)r.push_back(sh(g,u,-1));sort(r.begin(),r.end());r.erase(unique(r.begin(),r.end()),r.end());roots.push_back(r);}
 for(auto&r:roots)for(int s:r)learn(s);              // the opponent may split in any way some rooted tree of this size allows
 unordered_map<int,bool> res;int lost=0,tried=0;
 for(size_t t=si;t<T.size();t+=sk){bool ok=false;tried++;
  for(int s:roots[t]){int m=note(s,D);auto it=res.find(m);bool r=it!=res.end()?it->second:(res[m]=win(1,{{0,0,{m}}}));if(r){ok=true;break;}}
  if(!ok){if(++lost<=2){printf("lost tree:");for(int a=0;a<n;a++)for(int b:T[t][a])if(a<b)printf(" %d-%d",a,b);puts("");fflush(stdout);}}}
 printf("depth %d words %d n %d: %zu trees, %d tried here, %d lost\n",D,W,n,T.size(),tried,lost);}
