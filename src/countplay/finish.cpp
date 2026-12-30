// Can this position be finished? Same game as count.cpp (longest first, at most MAXB blocks), n <= 127, with a time limit.
// stdin, one query a line: n seconds k  used... (k numbers)  w  then w times: x nb tree...   stdout: 1 found, 0 none exists, T out of time
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u;
map<vector<int>,int> fid; vector<vector<int>> F_; vector<int> sz; int size_of(int f){while((int)sz.size()<=f){int g=sz.size(),t=1;for(int c:F_[g])t+=size_of(c);sz.push_back(t);}return sz[f];}
int forest(vector<int> v){sort(v.begin(),v.end());auto it=fid.find(v);if(it!=fid.end())return it->second;int i=F_.size();F_.push_back(v);fid[v]=i;return i;}
int parse(const string&s,size_t&p){vector<int>c;p++;while(s[p]=='(')c.push_back(parse(s,p));p++;return forest(c);}
int n,MAXB=3,ORDER=0; u full; unordered_set<string> fail; mt19937 rng; chrono::steady_clock::time_point stop_at; long nodes; bool out;
static int pc(u v){return __builtin_popcountll((unsigned long long)v)+__builtin_popcountll((unsigned long long)(v>>64));}
bool solve(u used,vector<pair<int,int>>&w){
  if(w.empty())return true;
  if(out||(++nodes%256==0&&chrono::steady_clock::now()>stop_at)){out=true;return false;}
  int l=n-pc(used);
  {u fr=~used&full,e=fr;for(auto&p:w)e|=(u)1<<p.first;for(int d=1;d<=l;d++)if(!(fr&((e<<d)|(e>>d))))return false;}
  string key((char*)&used,sizeof(u));key.append((char*)w.data(),w.size()*sizeof(w[0]));
  if(fail.count(key))return false;
  struct Mv{int i,j,y;};vector<Mv>mv;
  for(size_t i=0;i<w.size();i++){int x=w[i].first;const vector<int>&ch=F_[w[i].second];
    for(size_t j=0;j<ch.size();j++){if(j&&ch[j]==ch[j-1])continue;
      for(int y:{x-l,x+l}){if(y<0||y>=n||(used>>y&1))continue;u fr=~(used|(u)1<<y)&full;if(pc(fr&~(fr<<1))>MAXB)continue;mv.push_back({(int)i,(int)j,y});}}}
  shuffle(mv.begin(),mv.end(),rng);
  if(ORDER){auto key_=[&](const Mv&m){u fr=~(used|(u)1<<m.y)&full;return make_pair(-size_of(F_[w[m.i].second][m.j]),pc(fr&~(fr<<1)));};
    stable_sort(mv.begin(),mv.end(),[&](const Mv&a,const Mv&b){return key_(a)<key_(b);});}
  for(auto&m:mv){vector<pair<int,int>>q=w;vector<int>rest=F_[w[m.i].second];int c=rest[m.j];rest.erase(rest.begin()+m.j);
    if(rest.empty())q.erase(q.begin()+m.i);else q[m.i].second=forest(rest);
    if(!F_[c].empty())q.push_back({m.y,c});
    sort(q.begin(),q.end());
    if(solve(used|(u)1<<m.y,q))return true;
    if(out)return false;}
  if(fail.size()<3000000)fail.insert(key);
  return false;}
int main(){forest({});if(getenv("ORDER"))ORDER=1;if(getenv("MAXB"))MAXB=atoi(getenv("MAXB"));double sec;int k;
  while(cin>>n>>sec>>k){full=(((u)1)<<n)-1;u used=0;for(int i=0,a;i<k;i++){cin>>a;used|=(u)1<<a;}
    int nw;cin>>nw;vector<pair<int,int>>w;for(int i=0;i<nw;i++){int x,nb;cin>>x>>nb;vector<int>c;for(int j=0;j<nb;j++){string t;cin>>t;size_t p=0;c.push_back(parse(t,p));}w.push_back({x,forest(c)});}
    sort(w.begin(),w.end());fail.clear();rng.seed(1);out=false;nodes=0;stop_at=chrono::steady_clock::now()+chrono::microseconds((long)(sec*1e6));
    bool r=solve(used,w);puts(r?"1":out?"T":"0");fflush(stdout);}}
