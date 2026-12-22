// Referee A, src/slots: own exact search. Shares nothing with src/slots.
// Works tree by tree: nodes are put on places; the edge with sum s (place+place) is chosen
// for the sum with the fewest candidates. (sets.cpp of the worker works line by line.)
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef unsigned u32; typedef unsigned long long u64; typedef long long ll;
struct Tree{int n; vector<vector<int>> ad;};
inline Tree parse(const string&s){Tree t;t.n=s.size()/2;t.ad.assign(t.n,{});vector<int>st;int c=0;for(char ch:s){if(ch=='('){if(st.size()){t.ad[st.back()].push_back(c);t.ad[c].push_back(st.back());}st.push_back(c++);}else st.pop_back();}return t;}
inline string canon(const Tree&t,int v,int p){vector<string>k;for(int u:t.ad[v])if(u!=p)k.push_back(canon(t,u,v));sort(k.rbegin(),k.rend());string r="(";for(auto&x:k)r+=x;return r+")";}
inline string freecanon(const Tree&t){ // root at centroid(s)
  vector<int>cen;for(int v=0;v<t.n;v++){int mx=0;for(int u:t.ad[v]){function<int(int,int)>sz=[&](int a,int p){int r=1;for(int b:t.ad[a])if(b!=p)r+=sz(b,a);return r;};mx=max(mx,sz(u,v));}if(2*mx<=t.n)cen.push_back(v);}
  string b;for(int v:cen)b=max(b,canon(t,v,-1));return b;}
// all rooted trees with n nodes, every node with at most mc children
inline vector<vector<string>> rooted(int N,int mc){vector<vector<string>>R(N+1);R[1]={"()"};
  for(int n=2;n<=N;n++){ // multisets of children, non-increasing (size,index)
    function<void(int,int,int,int,string)>go=[&](int left,int ms,int mi,int k,string s){if(!left){R[n].push_back("("+s+")");return;}if(k==mc)return;
      for(int z=min(left,ms);z>=1;z--){int top=(z==ms)?min(mi,(int)R[z].size()-1):(int)R[z].size()-1;if(z<n)for(int i=top;i>=0;i--)go(left-z,z,i,k+1,s+R[z][i]);}};
    go(n-1,n-1,INT_MAX,0,"");}
  return R;}
// ---- balance: which places can node v have, by the rule alone
struct Bal{ // returns masks per node
  static vector<u32> masks(const Tree&t){int n=t.n;vector<int>col(n,-1);function<void(int,int,int)>dfs=[&](int v,int p,int c){col[v]=c;for(int u:t.ad[v])if(u!=p)dfs(u,v,!c);};dfs(0,-1,0);
    vector<u32>m(n,0);vector<set<int>> all(2);
    vector<int>sz(2,0);for(int v=0;v<n;v++)sz[col[v]]++;
    auto W=[&](int v){return max(0,(int)t.ad[v].size()-1);};
    // side sums (doubled distances): fill places with weights; optional v fixed at place p
    auto sums=[&](int c,int v,int p){map<int,int>cnt;for(int u=0;u<n;u++)if(col[u]==c&&u!=v)cnt[W(u)]++;vector<int>w,k;for(auto&x:cnt){w.push_back(x.first);k.push_back(x.second);}
      set<pair<vector<int>,int>>S;S.insert({k,0});for(int q=0;q<sz[c];q++){int x=2*q-(sz[c]-1);set<pair<vector<int>,int>>T;if(q==p){for(auto&a:S)T.insert({a.first,a.second+W(v)*x});}else for(auto&a:S)for(size_t i=0;i<w.size();i++)if(a.first[i]){auto b=a;b.first[i]--;b.second+=w[i]*x;T.insert(b);}S.swap(T);}
      set<int>r;for(auto&a:S)r.insert(a.second);return r;};
    set<int> tot[2]={sums(0,-1,-1),sums(1,-1,-1)};map<tuple<int,int,int>,bool>memo;
    for(int v=0;v<n;v++)for(int p=0;p<sz[col[v]];p++){auto key=make_tuple(col[v],W(v),p);auto it=memo.find(key);bool ok=false;if(it!=memo.end())ok=it->second;else{for(int s:sums(col[v],v,p))if(tot[!col[v]].count(-s)){ok=true;break;}memo[key]=ok;}if(ok)m[v]|=1u<<p;}
    return m;}
};
// ---- exact search
struct Solver{
  int n;const Tree*t;int col[32],sz[2],root;int pos[32],at[2][32],und[32],par[32],tw[32],touched[32];vector<int>kids[32];u32 freeP[2],sums;ll nodes,limit;bool out;int nU; // sums = still unused
  vector<int> order; function<bool()> onsol; mt19937 rng{1}; bool rnd=false;
  void init(const Tree&T,int r){t=&T;n=T.n;root=r;order.clear();for(int i=0;i<n;i++){kids[i].clear();tw[i]=-1;pos[i]=-1;und[i]=T.ad[i].size();touched[i]=0;}
    function<string(int,int,int)>d=[&](int v,int p,int c){par[v]=p;col[v]=c;order.push_back(v);vector<pair<string,int>>k;for(int u:T.ad[v])if(u!=p)k.push_back({d(u,v,!c),u});sort(k.begin(),k.end());string s="(";for(size_t i=0;i<k.size();i++){s+=k[i].first;kids[v].push_back(k[i].second);if(i&&k[i].first==k[i-1].first)tw[k[i].second]=k[i-1].second;}return s+")";};d(r,-1,0);
    sz[0]=sz[1]=0;for(int i=0;i<n;i++)sz[col[i]]++;for(int c=0;c<2;c++){freeP[c]=(1u<<sz[c])-1;for(int i=0;i<32;i++)at[c][i]=-1;}sums=(1u<<(n-1))-1;nodes=0;out=false;}
  bool canon_ok(int b){for(int x=b;x>=0;x=par[x]){if(touched[x])break; if(tw[x]>=0&&!touched[tw[x]])return false;}return true;} // untouched subtree with an equal untouched earlier sibling
  // place v at p; false if clash (state is then restored)
  bool put(int v,int p){int c=col[v];if(!(freeP[c]>>p&1))return false;u32 u=0;for(int w:t->ad[v])if(pos[w]>=0){int s=p+pos[w];if(!(sums>>s&1)||(u>>s&1))return false;u|=1u<<s;}
    sums&=~u;pos[v]=p;at[c][p]=v;freeP[c]&=~(1u<<p);for(int w:t->ad[v])if(pos[w]>=0){und[v]--;und[w]--;}for(int x=v;x>=0;x=par[x])touched[x]++;return true;}
  void take(int v){int c=col[v],p=pos[v];for(int w:t->ad[v])if(pos[w]>=0){und[v]++;und[w]++;sums|=1u<<(p+pos[w]);}pos[v]=-1;at[c][p]=-1;freeP[c]|=1u<<p;for(int x=v;x>=0;x=par[x])touched[x]--;}
  // returns true to stop
  bool go(){
    if(!sums){return onsol();}
    if(limit&&nodes>=limit){out=true;return true;}
    nodes++;
    u32 room[2]={0,0};int nun=0;
    for(int c=0;c<2;c++)for(int p=0;p<sz[c];p++){int v=at[c][p];if(v>=0&&und[v]){room[c]|=1u<<p;if(__builtin_popcount((sums>>p)&freeP[!c])<und[v])return false;}}
    int fe=0;for(int v=0;v<n;v++)if(pos[v]<0&&par[v]>=0&&pos[par[v]]<0)fe++;
    int bs=-1;ll bc=1e18;for(u32 m=sums;m;m&=m-1){int s=__builtin_ctz(m);ll k=0;int lo=max(0,s-sz[1]+1),hi=min(s,sz[0]-1);for(int i=lo;i<=hi;i++){int j=s-i;bool fi=freeP[0]>>i&1,fj=freeP[1]>>j&1;if(fi&&fj)k+=fe;else if(fj&&(room[0]>>i&1))k+=und[at[0][i]];else if(fi&&(room[1]>>j&1))k+=und[at[1][j]];}
      if(!k)return false;if(k<bc){bc=k;bs=s;}}
    int s=bs,lo=max(0,s-sz[1]+1),hi=min(s,sz[0]-1);struct O{int a,p,b,q;};O o[600];int no=0;
    for(int i=lo;i<=hi;i++){int j=s-i;bool fi=freeP[0]>>i&1,fj=freeP[1]>>j&1;
      if(fi&&fj){for(int v=0;v<n;v++)if(pos[v]<0&&par[v]>=0&&pos[par[v]]<0&&canon_ok(v))o[no++]={par[v],col[v]?i:j,v,col[v]?j:i};}
      else if(fj&&(room[0]>>i&1)){for(int w:t->ad[at[0][i]])if(pos[w]<0&&(w==par[at[0][i]]||canon_ok(w)))o[no++]={w,j,-1,0};}
      else if(fi&&(room[1]>>j&1)){for(int w:t->ad[at[1][j]])if(pos[w]<0&&(w==par[at[1][j]]||canon_ok(w)))o[no++]={w,i,-1,0};}}
    if(rnd)shuffle(o,o+no,rng);
    for(int k=0;k<no;k++){if(!put(o[k].a,o[k].p))continue;bool r=false;if(o[k].b<0)r=go();else if(put(o[k].b,o[k].q)){r=go();take(o[k].b);}take(o[k].a);if(r)return true;}
    return false;}
};
