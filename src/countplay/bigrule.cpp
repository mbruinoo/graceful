// Exact F = number of ways to finish (longest first, at most three blocks of unused numbers).
// stdin: n, then one position a line "used k  x nb tree...tree  x nb ..." (trees as parentheses). stdout: F per line.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned u;
map<vector<int>,int> fid; vector<vector<int>> F_;          // forest = sorted list of branch ids; a branch is named by its forest of children
int forest(vector<int> v){sort(v.begin(),v.end());auto it=fid.find(v);if(it!=fid.end())return it->second;int i=F_.size();F_.push_back(v);fid[v]=i;return i;}
int n; u full;
unordered_map<string,double> memo; vector<int> sz; bool BIG; int MAXB=3;
int size_of(int f){while((int)sz.size()<=f){int g=sz.size(),t=1;for(int c:F_[g])t+=size_of(c);sz.push_back(t);}return sz[f];}
static inline bool dead(u used,int l,const vector<pair<int,int>>&w){u fr=~used&full,e=fr;for(auto&p:w)e|=1u<<p.first;for(int d=1;d<=l;d++)if(!(fr&((e<<d)|(e>>d))))return true;return false;}
double solve(u used,vector<pair<int,int>>&w){
  if(w.empty())return 1;
  int l=n-__builtin_popcount(used);
  if(dead(used,l,w))return 0;
  string key((char*)&used,4);key.append((char*)w.data(),w.size()*sizeof(w[0]));
  auto it=memo.find(key);if(it!=memo.end())return it->second;
  double s=0;int top=0;if(BIG)for(auto&p:w)for(int c:F_[p.second])top=max(top,size_of(c));
  for(size_t i=0;i<w.size();i++){int x=w[i].first;vector<int> ch=F_[w[i].second];
    for(size_t j=0;j<ch.size();j++){if(j&&ch[j]==ch[j-1])continue;if(BIG&&size_of(ch[j])<top)continue;int m=count(ch.begin(),ch.end(),ch[j]);
      for(int y:{x-l,x+l}){if(y<0||y>=n||(used>>y&1))continue;u nu=used|1u<<y;u fr=~nu&full;if(__builtin_popcount(fr&~(fr<<1))>MAXB)continue;
        vector<pair<int,int>> q=w;vector<int> rest=ch;rest.erase(rest.begin()+j);
        if(rest.empty())q.erase(q.begin()+i);else q[i].second=forest(rest);
        if(!F_[ch[j]].empty())q.push_back({y,ch[j]});
        sort(q.begin(),q.end());s+=m*solve(nu,q);if(BIG&&s>0){memo[key]=1;return 1;}}}}
  memo[key]=s;return s;}
int parse(const string&s,size_t&p){vector<int>c;p++;while(s[p]=='(')c.push_back(parse(s,p));p++;return forest(c);}
int main(){forest({});BIG=getenv("BIG");if(getenv("MAXB"))MAXB=atoi(getenv("MAXB"));cin>>n;full=(1u<<n)-1;u used;int k;
  while(cin>>used>>k){vector<pair<int,int>>w;for(int i=0;i<k;i++){int x,nb;cin>>x>>nb;vector<int>c;for(int j=0;j<nb;j++){string t;cin>>t;size_t p=0;c.push_back(parse(t,p));}w.push_back({x,forest(c)});}
    sort(w.begin(),w.end());printf("%.0f\n",solve(used,w));if(memo.size()>4000000)memo.clear();}}
