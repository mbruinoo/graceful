// referee A: an independent alpha-labeller for lobster words with both spine ends prescribed.
// Small pieces: backtracking. Long ones: a cut (Kotzig) or a block round a shorter word, recursively.
#pragma once
#include "lob.h"
typedef vector<int> Word; typedef vector<int> Lab; // Lab: place (from the bottom of its side) per node of build(w)
struct G{ int n,E,S[2]; vector<int> col; vector<vector<int>> adj; };
struct BT{ const G&g; vector<unsigned long long> allow; vector<int> pl; vector<char> used[2],sum; long nodes=0,limit; vector<pair<int,int>> ed; mt19937&rng;
  BT(const G&g,long limit,mt19937&r):g(g),limit(limit),rng(r){ pl.assign(g.n,-1); used[0].assign(g.S[0],0); used[1].assign(g.S[1],0); sum.assign(g.E+1,0);
    for(int v=0;v<g.n;v++) for(int u:g.adj[v]) if(u>v) ed.push_back({v,u}); shuffle(ed.begin(),ed.end(),rng); }
  bool put(int v,int p,int k){ int c=g.col[v]; if(p<0||p>=g.S[c]||used[c][p]) return false; if(!allow.empty()&&p<64&&!((allow[v]>>p)&1)) return false; int i=0; for(;i<(int)g.adj[v].size();i++){ int u=g.adj[v][i]; if(pl[u]<0) continue; int s=p+pl[u]; if(s<k||s>=g.E||sum[s]) break; sum[s]=1; }
    if(i<(int)g.adj[v].size()){ for(int j=0;j<i;j++){int u=g.adj[v][j]; if(pl[u]>=0) sum[p+pl[u]]=0;} return false; }
    pl[v]=p; used[c][p]=1; return true; }
  void take(int v){ int c=g.col[v],p=pl[v]; pl[v]=-1; used[c][p]=0; for(int u:g.adj[v]) if(pl[u]>=0) sum[p+pl[u]]=0; }
  bool dfs(int k){ while(k<g.E&&sum[k]) k++; if(k==g.E){ // isolated nodes, if any
        for(int v=0;v<g.n;v++) if(pl[v]<0){ int c=g.col[v]; for(int p=0;p<g.S[c];p++) if(!used[c][p]){ if(put(v,p,0)){ if(dfs(k)) return true; take(v);} } return false; }
        return true; }
    if(++nodes>limit) return false;
    for(auto&e:ed){ int a=e.first,b=e.second; if(pl[a]>=0&&pl[b]>=0) continue; if(pl[b]>=0) swap(a,b);
      if(pl[a]>=0){ int p=k-pl[a]; if(put(b,p,k)){ if(sum[k]&&dfs(k+1)) return true; take(b);} }
      else { for(int i=0;i<g.S[g.col[a]]&&i<=k;i++){ if(!put(a,i,k)) continue; if(put(b,k-i,k)){ if(sum[k]&&dfs(k+1)) return true; take(b);} take(a); if(nodes>limit) return false; } }
      if(nodes>limit) return false; }
    return false; } };
// fixed: list of (node, place)
static mt19937 RNG(12345);
inline bool backtrack(const G&g,const vector<pair<int,int>>&fx,Lab&out,long limit,int tries){
  for(int t=0;t<tries;t++){ BT bt(g,limit,RNG); bool ok=true; for(auto&f:fx) if(!bt.put(f.first,f.second,0)){ok=false;break;} if(!ok) return false;
    if(bt.dfs(0)){ out=bt.pl; return true; } if(bt.nodes<=limit) return false; }
  return false; }
inline bool isAlpha(const Tree&t,const Lab&l){ if((int)l.size()!=t.n) return false; vector<char> u[2]; u[0].assign(t.sz[0],0); u[1].assign(t.sz[1],0); vector<char> s(t.n-1,0);
  for(int v=0;v<t.n;v++){ int c=t.col[v]; if(l[v]<0||l[v]>=t.sz[c]||u[c][l[v]]) return false; u[c][l[v]]=1; }
  int ne=0; for(int v=0;v<t.n;v++) for(int x:t.adj[v]) if(x>v){ int q=l[v]+l[x]; if(q<0||q>=t.n-1||s[q]) return false; s[q]=1; ne++; } return ne==t.n-1; }
inline G graphOf(const Tree&t){ G g; g.n=t.n; g.E=t.n-1; g.S[0]=t.sz[0]; g.S[1]=t.sz[1]; g.col=t.col; g.adj=t.adj; return g; }
inline int nodesOf(const Word&w){ int n=0; for(int c:w) n+=c+1; return n; }
inline Word sub(const Word&w,int a,int b){ return Word(w.begin()+a,w.begin()+b); }
static map<pair<Word,pair<int,int>>,pair<bool,Lab>> MEMO;
bool solveB(const Word&w,int p,int q,Lab&out,int depth=0);
bool solveAll(const Word&w,int p,int q,Lab&out);
inline Lab flipLab(const Tree&t,Lab l){ for(int v=0;v<t.n;v++) l[v]=t.sz[t.col[v]]-1-l[v]; return l; }
// p, q are places counted from the bottom, of the first and the last spine node
inline bool solveB(const Word&w,int p,int q,Lab&out,int depth){
  Tree t=build(w); int L=w.size(); int f=t.spine[0],l=t.spine[L-1]; int cf=t.col[f],cl=t.col[l];
  if(p<0||q<0||p>=t.sz[cf]||q>=t.sz[cl]) return false; if(cf==cl&&p==q&&f!=l) return false;
  if(t.n<=22){ auto key=make_pair(w,make_pair(p,q)); auto it=MEMO.find(key); if(it!=MEMO.end()){out=it->second.second; return it->second.first;}
    Lab r; vector<pair<int,int>> fx={{f,p}}; if(l!=f) fx.push_back({l,q}); bool ok=backtrack(graphOf(t),fx,r,200000,3); MEMO[key]={ok,r}; out=r; return ok; }
  if(excluded(w.data(),L,{p,false},{q,false})) return false;
  auto key=make_pair(w,make_pair(p,q)); if(t.n<=60){ auto it=MEMO.find(key); if(it!=MEMO.end()){out=it->second.second; return it->second.first;} }
  auto done=[&](const Lab&r){ out=r; if(!isAlpha(t,r)){fprintf(stderr,"labeller bug\n"); exit(1);} if(t.n<=60) MEMO[key]={true,r}; return true; };
  // normalise: the smaller of the two places (counted from whichever end of the sides) goes first
  int tp=t.sz[cf]-1-p, tq=t.sz[cl]-1-q;
  if(min(tp,tq)<min(p,q)){ Lab r; if(!solveB(w,tp,tq,r,depth)) return false; return done(flipLab(t,r)); }
  if(q<p){ Word rw(w.rbegin(),w.rend()); Lab r; if(!solveB(rw,q,p,r,depth)) return false;
    // map the reversed word's nodes back
    Lab m(t.n); Tree tr=build(rw); vector<int> off(L+1,0),offr(L+1,0); for(int i=0;i<L;i++) off[i+1]=off[i]+w[i]+1; for(int i=0;i<L;i++) offr[i+1]=offr[i]+rw[i]+1;
    bool swapc = tr.col[tr.spine[0]] != cl; // colour names
    for(int i=0;i<L;i++) for(int j=0;j<=w[i];j++) m[off[i]+j]=r[offr[L-1-i]+j]; (void)swapc; return done(m); }
  // Tool 2: cut off a short piece x
  for(int i=1;i<L;i++){ Word x=sub(w,0,i),y=sub(w,i,L); int nx=nodesOf(x); if(nx>36) break; if(nx<7) continue; if(nodesOf(y)<8) break;
    Tree tx=build(x); int zc=tx.col[tx.spine[i-1]]; int z=tx.sz[zc]; int glast=tx.sz[(L-1)&1]; // colour of the last spine node of w
    for(int d=0;d<=8;d++){ if(z-1-d<0||q-glast<0) continue; Lab lx,ly; if(!solveB(x,p,z-1-d,lx,depth+1)) continue; if(!solveB(y,d,q-glast,ly,depth+1)) continue;
      Lab r(t.n); for(int v=0;v<tx.n;v++) r[v]=lx[v]; for(int v=tx.n;v<t.n;v++) r[v]=ly[v-tx.n]+tx.sz[t.col[v]]; return done(r); } }
  // Tool 1: a block x + y round M
  int tries=0;
  for(int k=10;k<=19;k++) for(int i=1;i<L-1;i++){ int nx=nodesOf(sub(w,0,i)); if(nx>=k) break;
    for(int j=L-1;j>i;j--){ int ny=nodesOf(sub(w,j,L)); if(nx+ny>k) break; if(nx+ny<k) continue;
      Word x=sub(w,0,i),y=sub(w,j,L),M=sub(w,i,j); if(nodesOf(M)<8) continue; Tree tx=build(x),ty=build(y),tm=build(M);
      // the forest x + y, colours as in w
      G g; g.n=tx.n+ty.n; g.E=g.n-2; g.col.resize(g.n); g.adj=tx.adj; g.S[0]=g.S[1]=0;
      for(int v=0;v<tx.n;v++) g.col[v]=tx.col[v]; for(int v=0;v<ty.n;v++){ g.col[tx.n+v]=ty.col[v]^(j&1); vector<int> a; for(int u:ty.adj[v]) a.push_back(u+tx.n); g.adj.push_back(a); }
      for(int v=0;v<g.n;v++) g.S[g.col[v]]++;
      int xl=tx.spine[i-1], yf=tx.n+ty.spine[0], yl=tx.n+ty.spine.back();
      int qq=q - (tm.sz[cl^(i&1)]); // place of q inside the block (top part of y is not needed: lowest places)
      // q is a place in the whole tree: the block holds the lowest places, so q must lie in the block
      if(q>=g.S[cl]) continue; (void)qq;
      for(int a=0;a<=5;a++) for(int b=0;b<=5;b++){ if(++tries>600) return false; int pa=g.S[g.col[xl]]-1-a, pb=g.S[g.col[yf]]-1-b; if(pa<0||pb<0) continue;
        vector<pair<int,int>> fx={{tx.spine[0],p}}; if(xl!=tx.spine[0]) fx.push_back({xl,pa}); else if(pa!=p) continue;
        if(yl!=yf){ fx.push_back({yf,pb}); fx.push_back({yl,q}); } else { if(pb!=q) continue; fx.push_back({yf,pb}); }
        vector<pair<int,int>> cand; if(a>=1) cand.push_back({a-1,b}); if(b>=1) cand.push_back({a,b-1});
        vector<pair<int,int>> ok; for(auto&c:cand){ Lab lm; if(!excluded(M.data(),M.size(),{c.first,false},{c.second,false})) ok.push_back(c); } if(ok.empty()) continue;
        Lab lb; if(!backtrack(g,fx,lb,20000,1)) continue;
        for(auto&c:ok){ Lab lm; if(!solveB(M,c.first,c.second,lm,depth+1)) continue;
          Lab r(t.n); for(int v=0;v<tx.n;v++) r[v]=lb[v];
          for(int v=0;v<tm.n;v++) r[tx.n+v]=lm[v]+g.S[tm.col[v]^(i&1)];
          for(int v=0;v<ty.n;v++) r[tx.n+tm.n+v]=lb[tx.n+v]; return done(r); } } } }
  return false; }
inline bool solveAll(const Word&w,int p,int q,Lab&out);
inline bool solve(const Word&w,End a,End b,Lab&out){ Tree t=build(w); int L=w.size(); int sf=t.sz[t.col[t.spine[0]]], sl=t.sz[t.col[t.spine[L-1]]];
  return solveAll(w, a.top?sf-1-a.val:a.val, b.top?sl-1-b.val:b.val, out); }

inline Lab unreverse(const Word&w,const Lab&r){ int L=w.size(); Word rw(w.rbegin(),w.rend()); vector<int> off(L+1,0),offr(L+1,0); for(int i=0;i<L;i++){off[i+1]=off[i]+w[i]+1; offr[i+1]=offr[i]+rw[i]+1;}
  Lab m(off[L]); for(int i=0;i<L;i++) for(int j=0;j<=w[i];j++) m[off[i]+j]=r[offr[L-1-i]+j]; return m; }
inline bool solveAll(const Word&w,int p,int q,Lab&out){
  if(solveB(w,p,q,out)) return true;
  Tree t=build(w); int L=w.size(); int sf=t.sz[t.col[t.spine[0]]], sl=t.sz[t.col[t.spine[L-1]]]; Word rw(w.rbegin(),w.rend()); Tree tr=build(rw);
  // place of a node in the reversed tree has the same value: sides are the same sets
  Lab r; if(solveB(rw,q,p,r)){ out=unreverse(w,r); return true; }
  if(solveB(w,sf-1-p,sl-1-q,r)){ out=flipLab(t,r); return true; }
  if(solveB(rw,sl-1-q,sf-1-p,r)){ out=flipLab(t,unreverse(w,r)); return true; }
  return false; }
