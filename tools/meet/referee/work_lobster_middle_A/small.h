// Referee A. Exact small pieces, exclusion (count mod 2 with forcing), core solutions. Written from the text of T (README 43.1 / reader B section 0, 2).
#pragma once
#include <bits/stdc++.h>
#include <shared_mutex>
using namespace std;
inline int own(int l){return l==2?2:1;} inline int oth(int l){return l==0?0:1;}
inline int cntn(const string&w){int n=0;for(char c:w)n+=1+(c-'0');return n;}
inline void sides(const string&w,int s,int z[2]){z[0]=z[1]=0;for(char c:w){z[s]+=own(c-'0');z[s^1]+=oth(c-'0');s^=1;}}
const int REGLEN=6; inline int&REGL(){static int r=REGLEN;return r;}
inline bool legalTail(const string&w){int n=w.size();if(n>=3&&w[n-1]=='0'&&w[n-2]=='0'&&w[n-3]=='0')return false;int R=REGL();
  if(n>=R){bool one=1,alt=1;for(int i=n-R;i<n;i++){if(w[i]!='1')one=0;if(w[i]=='1')alt=0;if(i>n-R&&w[i]==w[i-1])alt=0;}if(one||alt)return false;}return true;}
inline bool legal(const string&w){for(size_t i=1;i<=w.size();i++)if(!legalTail(w.substr(0,i)))return false;return true;}
struct Tree{int n=0;vector<int>par,side,deg;vector<int>sp;vector<vector<int>>adj;
  void word(const string&w,int s,bool fresh=true){int prev=-1;for(char c:w){int v=nn(prev,s);sp.push_back(v);if(c!='0'){int u=nn(v,s^1);if(c=='2')nn(u,s);}prev=v;s^=1;}}
  int nn(int p,int s){par.push_back(p);side.push_back(s);deg.push_back(0);adj.push_back({});if(p>=0){deg[p]++;deg[n]++;adj[p].push_back(n);adj[n].push_back(p);}return n++;}};
// quick test: if some side has both a two-node and an odd node outside the first and last 3 letters, nothing can be excluded
inline bool mayexcl(const string&w){bool two[2]={0,0},odd[2]={0,0};for(size_t i=3;i+3<w.size();i++){int s=i&1;char c=w[i];if(c=='0')two[s]=1;else if(c=='1')odd[0]=odd[1]=1;else odd[s]=1,two[s^1]=1;}return !(two[0]&&odd[0])&&!(two[1]&&odd[1]);}
// excluded: definition of reader B section 2. word starts on side s
inline bool excluded(const string&w,int s,int P,int Q){if(!mayexcl(w))return false;Tree t;t.word(w,s);int z[2];sides(w,s,z);vector<int>pl(t.n,-1);
  int f=t.sp.front(),l=t.sp.back();pl[f]=P;pl[l]=Q;
  for(int e:{f,l}){int x=pl[e];if(t.deg[e]!=1)continue;for(int top=0;top<2;top++){int d=top?z[t.side[e]]-1-x:x;if(d)continue;int u=t.adj[e][0];
     pl[u]=top?z[t.side[u]]-1:0;if(t.deg[u]==2){int o=t.adj[u][0]==e?t.adj[u][1]:t.adj[u][0];pl[o]=top?z[t.side[o]]-2:1;}}}
  long tot=0;for(int c=0;c<2;c++){bool two=1,odd=1;long st=0,so=0;for(int v=0;v<t.n;v++)if(t.side[v]==c){if(t.deg[v]==2){if(pl[v]<0)two=0;else st+=pl[v];}else{if(pl[v]<0)odd=0;else so+=pl[v];}}
    if(two)tot+=st;else if(odd)tot+=(long)z[c]*(z[c]-1)/2-so;else return false;}
  return ((tot-(long)(z[0]-1)*(z[1]-1))%2+2)%2!=0;}
inline bool tlow(int P,int Q,bool same){if(P<0||Q<0||(same&&P==Q))return false;int m=min(P,Q),M=max(P,Q);return m<=4&&!(m==0&&M<5);}
inline bool Tpair(int P,int Q,int zp,int zq,bool same){return P<zp&&Q<zq&&(tlow(P,Q,same)||tlow(zp-1-P,zq-1-Q,same));}
// exact search: alpha labelling with first spine node on P and last on Q
struct Ex{Tree t;int z[2];int P,Q,last;unsigned long us;unsigned long up[2];vector<int>pl;long cnt,lim;
  bool go(int v){if(v==t.n)return true;if(++cnt>lim)return false;int s=t.side[v],b=pl[t.par[v]];
    int lo=0,hi=z[s]-1;if(v==last)lo=hi=Q;
    for(int x=lo;x<=hi;x++){if(up[s]>>x&1)continue;if(v!=last&&s==t.side[last]&&x==Q)continue;int q=b+x;if(q>t.n-2)break;if(us>>q&1)continue;us|=1ul<<q;up[s]|=1ul<<x;pl[v]=x;if(go(v+1))return true;us&=~(1ul<<q);up[s]&=~(1ul<<x);if(cnt>lim)return false;}
    return false;}
  int run(const string&w,int s,int p,int q,long L=1L<<60){t=Tree();t.word(w,s);sides(w,s,z);P=p;Q=q;last=t.sp.back();us=0;up[0]=up[1]=0;pl.assign(t.n,-1);cnt=0;lim=L;
    if(p<0||q<0||p>=z[s]||q>=z[t.side[last]])return 0;if(last==0){if(p!=q)return 0;}else if(t.side[last]==s&&p==q)return 0;
    pl[0]=p;up[s]|=1ul<<p;if(last==0)last=-1;if(last<0){last=t.n+5;t.side.resize(t.n+6,9);}
    bool r=go(1);return r?1:cnt>lim?-1:0;}};
struct Memo{unordered_map<string,char>m;shared_mutex mu;
  bool met(const string&w,int P,int Q){string k=w+","+to_string(P)+","+to_string(Q);{shared_lock l(mu);auto i=m.find(k);if(i!=m.end())return i->second;}
    bool r=cut(w,P,Q);if(!r){Ex e;r=e.run(w,0,P,Q,40000)==1;} // the search may give up: then the pair counts as NOT met (this can only lose layouts)
    unique_lock l(mu);m[k]=r;return r;}
  bool cut(const string&w,int P,int Q){int z[2],y[2],e=(w.size()+1)%2;sides(w,0,z);if(P<0||Q<0||P>=z[0]||Q>=z[e]||(e==0&&P==Q&&w.size()>1))return false;
    for(int i=1;i<(int)w.size();i++){string a=w.substr(0,i),b=w.substr(i);sides(a,0,y);int s=(i+1)%2,g=y[e];if(P>=y[0]||Q<g)continue;int b0[2];sides(b,s^1,b0);
      for(int d=0;d<y[s]&&d<b0[s^1];d++){if(a.size()==1&&y[s]-1-d!=P)continue;if(b.size()==1&&Q-g!=d)continue;if(met(a,P,y[s]-1-d)&&met(b,d,Q-g))return true;}}
    return false;}};
// core: pieces u (starts side 0) and v (its last node on side 1) fill one layer; sums 0..k-2 without one (miss)
struct CoreSol{int pu,eu,fv,qv,miss;};
inline int startside(const string&v,int endside){return ((int)v.size()%2)?endside:endside^1;}
struct Core{Tree t;int z[2],k,su,sv,fu,lu,ff,lv;unsigned us,up[2];vector<int>pl;set<array<int,5>>out;
  void go(int v,int miss){if(v==t.n){for(int s=0;s<k-1;s++)if(!(us>>s&1)){out.insert({pl[fu],pl[lu],pl[ff],pl[lv],s});}return;}
    int s=t.side[v];for(int x=0;x<z[s];x++){if(up[s]>>x&1)continue;int q=-1;if(t.par[v]>=0){q=pl[t.par[v]]+x;if(q>k-2)break;if(us>>q&1)continue;us|=1u<<q;}up[s]|=1u<<x;pl[v]=x;go(v+1,miss);up[s]&=~(1u<<x);if(q>=0)us&=~(1u<<q);}}
  vector<CoreSol> run(const string&u,const string&v){t=Tree();int sv=startside(v,1);t.word(u,0);int a=t.sp.size();fu=t.sp[0];lu=t.sp.back();t.word(v,sv);ff=t.sp[a];lv=t.sp.back();k=t.n;int y[2];sides(u,0,z);sides(v,sv,y);z[0]+=y[0];z[1]+=y[1];us=up[0]=up[1]=0;pl.assign(k,-1);go(0,0);vector<CoreSol>r;for(auto&o:out)r.push_back({o[0],o[1],o[2],o[3],o[4]});return r;}};
