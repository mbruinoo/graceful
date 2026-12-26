// Referee A, Statement T. Own code, written from the text of ANYLETTERS.md only.
// Words over 0,1,2 without 000; trie of all words; tree of a word; a search for labellings by increasing edge sum.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned int u32; typedef unsigned char u8;
struct Trie{ // every class K word with at most N nodes; id 0 = empty word
  vector<array<int,3>> ch; vector<int> par; vector<u8> let_,sz,len,c0; // c0 = nodes on the side of the first spine node
  vector<int> rev; vector<vector<int>> by;
  void build(int N){ by.assign(N+1,{}); ch.push_back({-1,-1,-1}); par.push_back(-1); let_.push_back(9); sz.push_back(0); len.push_back(0); c0.push_back(0); by[0].push_back(0);
    for(int n=0;n<=N;n++) for(size_t t=0;t<by[n].size();t++){ int i=by[n][t]; for(int l=0;l<3;l++){ if(n+l+1>N) continue;
        if(l==0&&len[i]>=2&&let_[i]==0&&let_[par[i]]==0) continue;
        int j=ch.size(); ch[i][l]=j; ch.push_back({-1,-1,-1}); par.push_back(i); let_.push_back(l); sz.push_back(n+l+1); len.push_back(len[i]+1);
        int own=(l==2)?2:1, oth=l?1:0; c0.push_back(c0[i]+((len[i]&1)?oth:own)); by[n+l+1].push_back(j);} }
    rev.assign(ch.size(),0); for(size_t i=1;i<ch.size();i++){ int r=0; for(int j=i;j;j=par[j]) r=ch[r][let_[j]]; rev[i]=r; } }
  vector<int> word(int i)const{ vector<int> w; for(;i;i=par[i]) w.push_back(let_[i]); reverse(w.begin(),w.end()); return w; }
  int cnt(int i,int s)const{ return s? sz[i]-c0[i]:c0[i]; }          // side 0 = side of first spine node
  int lastside(int i)const{ return (len[i]-1)&1; }
};
// number in trie R of the word that has number i in trie S
static int conv(const Trie&S,const Trie&R,int i){ int r=0; for(int l:S.word(i)) r=R.ch[r][l]; return r; }
static string str(const vector<int>&w){ string s; for(int c:w) s+=char('0'+c); return s; }
struct Tree{ int n=0,cnt[2]={0,0}; int side[80]; int deg[80]; int nb[80][3]; vector<int> spine;
  int add(int s){ side[n]=s; deg[n]=0; cnt[s]++; return n++; }
  void edge(int a,int b){ nb[a][deg[a]++]=b; nb[b][deg[b]++]=a; }
  void addword(const vector<int>&w,int s0,bool link=false){ int prev=link?spine.back():-1; for(int c:w){ int v=add(s0); if(prev>=0) edge(prev,v); prev=v; spine.push_back(v);
      if(c){ int u=add(1-s0); edge(v,u); if(c==2){ int t=add(s0); edge(u,t);} } s0^=1; } }
};
// is f (place on own side) an alpha-labelling from the definition?
static bool good(const Tree&T,const int*f){ vector<char> u[2]={vector<char>(T.cnt[0]),vector<char>(T.cnt[1])}; vector<char> S(T.n); int e=0;
  for(int v=0;v<T.n;v++){ int s=T.side[v]; if(f[v]<0||f[v]>=T.cnt[s]||u[s][f[v]]) return false; u[s][f[v]]=1; }
  for(int v=0;v<T.n;v++) for(int i=0;i<T.deg[v];i++){ int w=T.nb[v][i]; if(w>v){ if(T.side[v]==T.side[w]) return false; int t=f[v]+f[w]; if(t>T.n-2||S[t]) return false; S[t]=1; e++; } } return e==T.n-1; }
struct Search{ const Tree&T; int E; int f[80]; int at[2][80]; char res[160]; char un[80]; long left; bool stop=false; mt19937*rng=nullptr; function<bool()> hit; // hit: return true to stop
  Search(const Tree&t):T(t){ memset(f,-1,sizeof f); memset(at,-1,sizeof at); memset(res,0,sizeof res); for(int v=0;v<T.n;v++) un[v]=T.deg[v]; E=0; for(int v=0;v<T.n;v++) E+=T.deg[v]; E/=2; left=LONG_MAX; }
  int cap[80]; bool caps=false;
  bool put(int v,int x,int s){ int sd=T.side[v]; if(x<0||x>=T.cnt[sd]||at[sd][x]>=0) return false; if(caps&&!okplace(v,x)) return false;
    int d=T.deg[v],i=0; for(;i<d;i++){ int w=T.nb[v][i]; if(f[w]>=0){ int t=f[w]+x; if(t<s||t>=E||res[t]) break; res[t]=1; } }
    if(i<d){ while(i--){ int w=T.nb[v][i]; if(f[w]>=0) res[f[w]+x]=0; } return false; }
    f[v]=x; at[sd][x]=v; for(i=0;i<d;i++){ int w=T.nb[v][i]; un[w]--; } return true; }
  void unput(int v){ int x=f[v]; for(int i=0;i<T.deg[v];i++){ int w=T.nb[v][i]; un[w]++; if(f[w]>=0) res[f[w]+x]=0; } at[T.side[v]][x]=-1; f[v]=-1; }
  function<bool(int,int)> okp; bool okplace(int v,int x){ return okp(v,x); }
  bool dead(int s){ // an open node or an empty place must still be able to reach a sum >= s
    int hi[2]; for(int c=0;c<2;c++){ hi[c]=T.cnt[c]-1; while(hi[c]>=0&&at[c][hi[c]]>=0) hi[c]--; }
    for(int c=0;c<2;c++) for(int x=0;x<T.cnt[c]&&x+hi[1-c]<s;x++){ int v=at[c][x]; if(v>=0&&un[v]>0) return true; }
    return false; }
  void dfs(int s){ if(stop) return; if(--left<0){ stop=true; return; } while(s<E&&res[s]) s++; if(s==E){ if(hit()) stop=true; return; }
    if(dead(s)) return;
    struct C{ int a,x,b,y; }; C c[400]; int m=0; int lo=max(0,s-T.cnt[1]+1),h=min(s,T.cnt[0]-1);
    for(int i=lo;i<=h;i++){ int j=s-i,u=at[0][i],v=at[1][j];
      if(u>=0&&v>=0) continue;
      if(u>=0){ if(un[u]) for(int k=0;k<T.deg[u];k++) if(f[T.nb[u][k]]<0) c[m++]={T.nb[u][k],j,-1,0}; }
      else if(v>=0){ if(un[v]) for(int k=0;k<T.deg[v];k++) if(f[T.nb[v][k]]<0) c[m++]={T.nb[v][k],i,-1,0}; }
      else for(int a=0;a<T.n&&m<390;a++) if(T.side[a]==0&&f[a]<0) for(int k=0;k<T.deg[a];k++){ int b=T.nb[a][k]; if(f[b]<0) c[m++]={a,i,b,j}; } }
    if(m>=390){ fprintf(stderr,"cand overflow\n"); exit(1);}    
    if(rng) shuffle(c,c+m,*rng);
    for(int i=0;i<m&&!stop;i++){ if(!put(c[i].a,c[i].x,s)) continue; if(c[i].b<0){ dfs(s); unput(c[i].a); }
      else { if(put(c[i].b,c[i].y,s)){ dfs(s); unput(c[i].b);} unput(c[i].a);} } }
};
// whole word with ends on (p,q): 1 found (f filled), 0 impossible, -1 gave up
static int solve(const Tree&T,int p,int q,int*out,long lim,int tries,unsigned seed){ int a=T.spine.front(),b=T.spine.back(); 
  mt19937 rng(seed); for(int t=0;t<tries;t++){ Search S(T); S.left=lim; if(t||tries>1) S.rng=&rng; bool ok=false; S.hit=[&]{ ok=true; memcpy(out,S.f,sizeof S.f); return true; };
    if(!S.put(a,p,0)) return 0; if(b!=a){ if(!S.put(b,q,0)) return 0; } else if(p!=q) return 0; S.dfs(0); if(ok) return 1; if(S.left>=0) return 0; } return -1; }
// parity with forcing (lobster_tails_26dec.md section 2). true = excluded
static bool excluded(const Tree&T,int p,int q){ int kn[80]; memset(kn,-1,sizeof kn); int A=T.spine.front(),B=T.spine.back(); kn[A]=p; kn[B]=q; bool bad=false;
  auto set=[&](int v,int x){ if(kn[v]>=0&&kn[v]!=x) bad=true; kn[v]=x; };
  auto force=[&](int e,int x){ if(T.deg[e]!=1) return; for(int top=0;top<2;top++){ int s=T.side[e]; if(x!=(top?T.cnt[s]-1:0)) continue; int u=T.nb[e][0],s2=1-s; set(u,top?T.cnt[s2]-1:0);
        if(T.deg[u]==2){ int w=T.nb[u][0]==e?T.nb[u][1]:T.nb[u][0]; set(w,top?T.cnt[s]-2:1);} } };
  force(A,p); force(B,q); if(bad) return true;
  int tot=0; for(int s=0;s<2;s++){ int un2=0,uno=0,k2=0,ko=0; for(int v=0;v<T.n;v++) if(T.side[v]==s){ if(T.deg[v]==2){ if(kn[v]<0) un2++; else k2+=kn[v]; } else { if(kn[v]<0) uno++; else ko+=kn[v]; } }
    if(!un2) tot+=k2; else if(!uno) tot+=T.cnt[s]*(T.cnt[s]-1)/2-ko; else return false; }
  return (tot-(T.cnt[0]-1)*(T.cnt[1]-1))&1; }
static bool inT(int p,int q){ int a=min(p,q),b=max(p,q); return a<=4&&!(a==0&&b<=4); }
// a block found by search: x, y (read inwards), rest pair (P,Q)
static bool bigblock(const Trie&R,int x,int y,int sg,int p,int q,int P,int Q,bool first){ Tree T; T.addword(R.word(x),0); int xl=T.spine.back(),ns=T.spine.size(); T.addword(R.word(y),sg); int A=T.spine[0],D=T.spine[ns],yl=T.spine.back(); if(T.deg[A]==0||T.deg[D]==0) return false;
  int a=first?P+1:P,b=first?Q:Q+1; int fa=T.cnt[T.side[xl]]-1-a,fb=T.cnt[T.side[yl]]-1-b; if(fa<0||fb<0) return false; if(xl==A&&fa!=p) return false; if(yl==D&&fb!=q) return false;
  mt19937 rng(x*31+y); for(int t=0;t<3;t++){ Search S(T); S.left=100000; S.rng=&rng; bool ok=false; int sf[80]; S.hit=[&]{ ok=true; memcpy(sf,S.f,sizeof sf); return true; }; if(!S.put(A,p,0)||!S.put(D,q,0)) return false; if(xl!=A&&!S.put(xl,fa,0)) return false; if(yl!=D&&!S.put(yl,fb,0)) return false; S.dfs(0);
    if(ok){ vector<char> u[2]={vector<char>(T.cnt[0]),vector<char>(T.cnt[1])},su(T.n); for(int v=0;v<T.n;v++){ if(sf[v]<0||u[T.side[v]][sf[v]]++) return false; for(int i=0;i<T.deg[v];i++) if(T.nb[v][i]>v){ int s=sf[v]+sf[T.nb[v][i]]; if(s>T.n-3||su[s]++) return false; } } return true; } if(S.left>=0) return false; } return false; }
template<class F> void par(size_t n,F fn){ int K=thread::hardware_concurrency(); atomic<size_t> nx{0}; vector<thread> t; for(int k=0;k<K;k++) t.emplace_back([&,k]{ size_t i; while((i=nx++)<n) fn(i,k); }); for(auto&x:t) x.join(); }
