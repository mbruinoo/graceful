// env SHARD=i/k runs every k-th description; ONLY="..." runs the one description printed like that.
// The building game of notes/star_cutting_board.md, written from the board's words only. ./game2 depth n [L N W] (block limits, 0 = none)
// Note of depth 1: the branch's number of nodes. Depth d: the multiset of its children's notes of depth d-1.
// Start: the note of the root (a centroid: every child branch at most n/2 nodes); the player numbers the root.
// Move: the player picks a waiting node; the opponent gives every child a note of depth d that agrees with what was known; the player numbers the children.
// After every move: lengths used, numbers used and waiting numbers each lie in at most L, N, W blocks.
#include <bits/stdc++.h>
using namespace std; typedef uint32_t M;
int D,n,BL,BN,BW;
struct Note{int lev,size; vector<int> kids;};              // kids: ids of level lev-1
vector<Note> nt; map<pair<int,vector<int>>,int> ids;
int mk(int lev,vector<int> kids,int size){auto key=make_pair(lev,lev==1?vector<int>{size}:kids);auto it=ids.find(key);if(it!=ids.end())return it->second;
 nt.push_back({lev,size,kids});return ids[key]=nt.size()-1;}
int trunc_(int a){Note x=nt[a]; if(x.lev==2)return mk(1,{},x.size); vector<int> k;for(int c:x.kids)k.push_back(trunc_(c));sort(k.begin(),k.end());return mk(x.lev-1,k,x.size);}
map<pair<int,int>,vector<int>> Sm;
void multisets(const vector<int>&pool,size_t from,int left,vector<int>&cur,vector<vector<int>>&out){if(!left){out.push_back(cur);return;}
 for(size_t i=from;i<pool.size();i++)if(nt[pool[i]].size<=left){cur.push_back(pool[i]);multisets(pool,i,left-nt[pool[i]].size,cur,out);cur.pop_back();}}
vector<int>& S(int lev,int m){auto it=Sm.find({lev,m});if(it!=Sm.end())return it->second;vector<int> r;
 if(lev==1)r={mk(1,{},m)};else{vector<int> pool;for(int s=1;s<m;s++)for(int a:S(lev-1,s))pool.push_back(a);vector<int>cur;vector<vector<int>>o;multisets(pool,0,m-1,cur,o);
  for(auto&k:o){vector<int> q=k;sort(q.begin(),q.end());r.push_back(mk(lev,q,m));}}
 return Sm[{lev,m}]=r;}
// all ways the opponent may split a waiting node with note w: multisets of depth-D notes of its children
map<pair<int,bool>,vector<vector<int>>> Rm;
const vector<vector<int>>& splits(int w,bool root){auto it=Rm.find({w,root});if(it!=Rm.end())return it->second;set<vector<int>> out;int m=nt[w].size;
 if(D==1){vector<int> pool;for(int s=1;s<m;s++)if(!root||2*s<=n)pool.push_back(S(1,s)[0]);vector<int>cur;vector<vector<int>>o;multisets(pool,0,m-1,cur,o);for(auto&k:o){sort(k.begin(),k.end());out.insert(k);}}
 else{vector<int> kids=nt[w].kids,cur;function<void(size_t)> go=[&](size_t i){if(i==kids.size()){auto q=cur;sort(q.begin(),q.end());out.insert(q);return;}
   for(int a:S(D,nt[kids[i]].size))if(trunc_(a)==kids[i]){cur.push_back(a);go(i+1);cur.pop_back();}};go(0);}
 return Rm[{w,root}]=vector<vector<int>>(out.begin(),out.end());}
int runs(M x){return __builtin_popcount(x&~(x<<1));}
typedef vector<pair<int,int>> Wt;                           // (number, note)
unordered_map<string,bool> memo;
M rev(M u){M r=0;for(int i=0;i<n;i++)if(u>>i&1)r|=1u<<(n-1-i);return r;}
string key(M U,M E,const Wt&w){auto enc=[&](M u,Wt v){sort(v.begin(),v.end());string s((char*)&u,4);s.append((char*)&E,4);for(auto&p:v){s+=char(p.first);s.append((char*)&p.second,4);}return s;};
 Wt r=w;for(auto&p:r)p.first=n-1-p.first;return min(enc(U,w),enc(rev(U),r));}
bool win(M U,M E,Wt&w,bool root);
bool place(M U,M E,Wt&rest,int p,const vector<int>&ch){     // is there a numbering of the children that wins?
 int k=ch.size();vector<int> x(k);
 function<bool(int,M,M)> go=[&](int i,M u,M e)->bool{
  if(i==k){if(BN&&runs(u)>BN)return false;if(BL&&runs(e)>BL)return false;Wt w=rest;M wm=0;for(int j=0;j<k;j++)if(nt[ch[j]].size>1)w.push_back({x[j],ch[j]});
   for(auto&q:w)wm|=1u<<q.first;if(BW&&runs(wm)>BW)return false;return win(u,e,w,false);}
  int lo=(i&&ch[i]==ch[i-1])?x[i-1]+1:0;
  for(int a=lo;a<n;a++){if(u>>a&1)continue;int l=abs(a-p);if(e>>l&1)continue;x[i]=a;if(go(i+1,u|1u<<a,e|1u<<l))return true;}
  return false;};
 return go(0,U,E);}
bool win(M U,M E,Wt&w,bool root){
 if(w.empty())return true;
 string K=key(U,E,w);auto it=memo.find(K);if(it!=memo.end())return it->second;
 bool res=false;set<pair<int,int>> tried;
 for(size_t i=0;i<w.size()&&!res;i++){auto q=w[i];Wt rest=w;rest.erase(rest.begin()+i);bool all=true;
  for(auto&ch:splits(q.second,root)){if(!place(U,E,rest,q.first,ch)){all=false;break;}}
  res=all;}
 if(memo.size()>12000000)memo.clear();
 return memo[K]=res;}
string show(int a){Note&x=nt[a];if(x.lev==1)return to_string(x.size);string s="(";for(int c:x.kids)s+=show(c)+" ";return s+")";}
int main(int c,char**v){D=atoi(v[1]);n=atoi(v[2]);if(c>5){BL=atoi(v[3]);BN=atoi(v[4]);BW=atoi(v[5]);}
 vector<int> starts;
 if(D==1)starts=S(1,n);else for(int a:S(D,n)){bool ok=true;for(int k:nt[a].kids)ok&=2*nt[k].size<=n;if(ok)starts.push_back(a);}
 int lost=0;size_t done=0;
 const char*sh=getenv("SHARD"),*only=getenv("ONLY");int si=0,sk=1;if(sh)sscanf(sh,"%d/%d",&si,&sk);size_t idx=0;
 for(int a:starts){if(idx++%sk!=(size_t)si||(only&&show(a)!=only))continue;bool ok=false;for(int r=0;r<(n+1)/2&&!ok;r++){Wt w{{r,a}};ok=win(1u<<r,0,w,true);}
  if(!ok){lost++;if(lost<=3)printf("lost: %s\n",show(a).c_str());fflush(stdout);} done++;}
 printf("depth %d, n %d, limits %d/%d/%d: %zu starting descriptions, %zu tried here, %d lost\n",D,n,BL,BN,BW,starts.size(),done,lost);}
