// core.h : exact search for lines (labellings with a gap that has every arc above it) with some nodes pinned.
// side 0/1, places counted from the outer end, arc sum = place + place, sums 0..n-2 each once.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
#include <random>
using namespace std;
struct Tree{ int n=0; vector<vector<int>> ad; vector<int> side,par; int sz[2]={0,0}; int f(int v)const{return sz[side[v]];}
  static Tree parse(const string&nm,int*mark=nullptr){ Tree T; vector<int> st; for(char c:nm){ if(c=='('||c=='['){int v=T.n++; T.ad.push_back({}); int p=st.empty()?-1:st.back(); T.par.push_back(p); T.side.push_back(st.size()&1); if(p>=0){T.ad[p].push_back(v);T.ad[v].push_back(p);} st.push_back(v); if(c=='['&&mark)*mark=v;} else if(c==')'||c==']') st.pop_back(); }
    for(int v=0;v<T.n;v++)T.sz[T.side[v]]++; return T;}
  string code(int r,int p,int mark)const{ vector<string> k; for(int w:ad[r]) if(w!=p) k.push_back(code(w,r,mark)); sort(k.begin(),k.end()); string s=r==mark?"[":"("; for(auto&x:k)s+=x; return s+(r==mark?"]":")"); } };
// balance: can the pinned nodes keep their places?  weights deg-1 (0,1,2,...); exact subset-sum over places
struct Bal{ // small dynamic program with counts of weight 1 and 2 (max degree 3)
  static void side(const Tree&T,int c,const vector<int>&pin,vector<char>&out,int&OFF){ int m=T.sz[c]; vector<int> at(m,-1); int a=0,b=0,z=0; for(int v=0;v<T.n;v++) if(T.side[v]==c){ int w=(int)T.ad[v].size()-1; if(pin[v]>=0) at[pin[v]]=w; else if(w<=0) z++; else if(w==1)a++; else b++; }
    OFF=m*m*2+4; int W=2*OFF+1; vector<vector<char>> st((a+1)*(b+1)),ns; st[0].assign(W,0); st[0][OFF]=1; int used=0;
    for(int p=0;p<m;p++){ int x=2*p-(m-1); auto sh=[&](const vector<char>&v,int d,vector<char>&o){ if(o.empty())o.assign(W,0); for(int i=max(0,-d);i<W-max(0,d);i++) if(v[i]) o[i+d]=1; };
      ns.assign((a+1)*(b+1),{}); for(int i=0;i<=a;i++)for(int j=0;j<=b;j++){ auto&v=st[i*(b+1)+j]; if(v.empty())continue; if(at[p]>=0){ sh(v,at[p]*x,ns[i*(b+1)+j]); continue;} if(used-i-j<z) sh(v,0,ns[i*(b+1)+j]); if(i<a) sh(v,x,ns[(i+1)*(b+1)+j]); if(j<b) sh(v,2*x,ns[i*(b+1)+j+1]); }
      if(at[p]<0) used++; st.swap(ns); }
    out=st[a*(b+1)+b]; if(out.empty()) out.assign(W,0); }
  static bool ok(const Tree&T,const vector<int>&pin){ vector<char>A,B;int oa,ob; side(T,0,pin,A,oa); side(T,1,pin,B,ob); for(int i=0;i<(int)A.size();i++) if(A[i]){ int s=i-oa; int j=ob-s; if(j>=0&&j<(int)B.size()&&B[j]) return true;} return false; } };
struct Solver{ const Tree&T; int n; vector<int> pos,W; int row[2][256]; char used[520]; long long nodes=0,limit=-1; bool over=false; mt19937 rng; bool rnd=false; bool balp=true; vector<int> forb; // forb: sums-ends hook unused
  Solver(const Tree&t,unsigned seed=1):T(t),n(t.n),pos(t.n,-1),W(t.n),rng(seed){ memset(row,-1,sizeof row); memset(used,0,sizeof used); for(int v=0;v<n;v++)W[v]=(int)T.ad[v].size()-1; }
  bool can(int u,int p){ int c=T.side[u]; if(p<0||p>=T.sz[c]||row[c][p]>=0) return false; int k=0,loc[64]; for(int w:T.ad[u]) if(pos[w]>=0){ int s=p+pos[w]; if(used[s])return false; for(int i=0;i<k;i++) if(loc[i]==s) return false; loc[k++]=s; } return true; }
  void put(int u,int p){ pos[u]=p; row[T.side[u]][p]=u; for(int w:T.ad[u]) if(pos[w]>=0) used[p+pos[w]]=1; }
  void take(int u){ for(int w:T.ad[u]) if(pos[w]>=0) used[pos[u]+pos[w]]=0; row[T.side[u]][pos[u]]=-1; pos[u]=-1; }
  bool balance(){ // min/max of the weighted sum still reachable must contain 0
    long lo=0,hi=0; for(int c=0;c<2;c++){ int m=T.sz[c]; int cnt[4]={0,0,0,0}; for(int v=0;v<n;v++) if(T.side[v]==c){ if(pos[v]>=0){ long x=W[v]*(2L*pos[v]-(m-1)); lo+=x;hi+=x;} else cnt[min(3,max(0,W[v]))]++; }
      int c3=cnt[3]; if(c3) return true; int a=cnt[2],b=cnt[1]; for(int p=m-1;p>=0&&(a||b);p--) if(row[c][p]<0){ long x=2L*p-(m-1); if(a){hi+=2*x;a--;} else {hi+=x;b--;} }
      a=cnt[2];b=cnt[1]; for(int p=0;p<m&&(a||b);p++) if(row[c][p]<0){ long x=2L*p-(m-1); if(a){lo+=2*x;a--;} else {lo+=x;b--;} } }
    return lo<=0&&hi>=0; }
  struct Opt{int u,p,v,q;};
  void opts(int s,vector<Opt>&O,size_t cap){ O.clear(); for(int i=max(0,s-T.sz[1]+1);i<=min(T.sz[0]-1,s);i++){ int j=s-i,x=row[0][i],y=row[1][j]; if(x>=0&&y>=0)continue;
      if(x>=0||y>=0){ int a=x>=0?x:y,p=x>=0?j:i; bool lf=false; for(int w:T.ad[a]) if(pos[w]<0){ if(T.ad[w].size()==1){ if(lf)continue; lf=true;} if(can(w,p)) O.push_back({w,p,-1,0}); } }
      else for(int v=0;v<n;v++) if(T.side[v]==0&&pos[v]<0&&can(v,i)){ bool lf=false; if(T.ad[v].size()==1){ int b=T.ad[v][0]; bool tw=false; for(int w:T.ad[b]) if(w<v&&T.ad[w].size()==1&&pos[w]<0) tw=true; if(tw)continue; }
        for(int w:T.ad[v]) if(pos[w]<0&&can(w,j)){ if(T.ad[w].size()==1){ if(lf)continue; lf=true;} O.push_back({v,i,w,j}); } }
      if(O.size()>cap) return; } }
  bool rec(){ nodes++; if(limit>=0&&nodes>limit){over=true;return false;} int lo=0,hi=n-2; while(lo<=hi&&used[lo])lo++; if(lo>hi) return true; while(used[hi])hi--; if(balp&&!balance()) return false;
    vector<Opt> A,B; opts(lo,A,1000000); if(A.empty())return false; if(hi!=lo){ opts(hi,B,A.size()); if(B.empty())return false; if(B.size()<A.size()) A.swap(B); }
    if(rnd) shuffle(A.begin(),A.end(),rng);
    for(auto&o:A){ put(o.u,o.p); if(o.v>=0){ if(!can(o.v,o.q)){take(o.u);continue;} put(o.v,o.q);} if(rec()) return true; if(o.v>=0)take(o.v); take(o.u); if(over) return false; }
    return false; }
  void clear(){ for(int v=0;v<n;v++) if(pos[v]>=0){row[T.side[v]][pos[v]]=-1;pos[v]=-1;} memset(used,0,sizeof used); nodes=0; over=false; }
  // 1 found (pos filled), 0 impossible, -1 budget
  int solve(const vector<int>&pin,long long lim=-1){ clear(); limit=lim; for(int v=0;v<n;v++) if(pin[v]>=0){ if(!can(v,pin[v])) return 0; put(v,pin[v]); } if(rec()){ check(); return 1;} return over?-1:0; }
  void check(){ vector<char> s(n,0),a(n,0),b(n,0); for(int v=0;v<n;v++){ auto&x=T.side[v]?b:a; if(pos[v]<0||pos[v]>=T.sz[T.side[v]]||x[pos[v]]) {puts("BAD");abort();} x[pos[v]]=1; for(int w:T.ad[v]) if(w>v){ int e=pos[v]+pos[w]; if(e>n-2||s[e]){puts("BAD");abort();} s[e]=1; } } }
};
