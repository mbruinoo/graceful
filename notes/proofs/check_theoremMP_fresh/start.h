// Lemma S of theoremG_B.md, written from the page (section 3). Convention here: v in A, so v is on low 0;
// the caller exchanges low and high when v is not in A.
#pragma once
#include <vector>
#include <array>
#include <functional>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct Tree { vector<vector<int>> adj; vector<long long> deg; long long N=-1; };   // deg may count leaves that are not in adj; then N is given
struct Pl { int node, end, place; };                               // end 0 low, 1 high
struct Start { const char* name; vector<Pl> pl; int s, sAt; int yEnd, p, yNode; int D; };
static bool isin(int x, initializer_list<int> l){ for(int y:l) if(x==y) return true; return false; }
static int placeOf(const Start&S,int x){ for(auto&q:S.pl) if(q.node==x) return q.place; return -1; }
// every start the page allows, for every admissible choice of w, t1, t2 and further nodes
struct Starts {
  const Tree&T; int v; vector<int> W2; function<void(Start&)> out; long long few=0;
  Starts(const Tree&T_,int v_,const vector<int>&W,function<void(Start&)> f):T(T_),v(v_),W2(W),out(f){}
  bool even(int x){ return T.deg[x]%2==0; }
  bool leaf(int x){ return T.deg[x]==1; }
  vector<int> best(int x, initializer_list<int> no){ vector<int> a,b; for(int y:T.adj[x]) if(!isin(y,no)){ b.push_back(y); if(!leaf(y)) a.push_back(y);} return a.empty()?b:a; }
  vector<int> rest(int x, initializer_list<int> no){ vector<int> b; for(int y:T.adj[x]) if(!isin(y,no)) b.push_back(y); return b; }
  void emit(Start S, vector<pair<int,int>> sp){ for(auto&q:sp){ S.s=q.first; S.sAt=q.second; out(S);} }
  vector<pair<int,int>> sp1(int w,int t1,int t2){ vector<pair<int,int>> r; for(int x:rest(v,{w,t1})) r.push_back({x,v}); for(int x:rest(t2,{w})) r.push_back({x,t2}); return r; }
  vector<pair<int,int>> sp2(int w,int t1,int t2){ vector<pair<int,int>> r; for(int x:rest(w,{v,t2})) r.push_back({x,w}); for(int x:rest(t1,{v})) r.push_back({x,t1}); return r; }
  Start S1(int w,int t1,int t2){ return {"S1",{{v,0,0},{t2,0,1},{w,1,0},{t1,1,2}},-1,-1,1,1,-1,3}; }
  Start S2(int w,int t1,int t2){ return {"S2",{{v,0,0},{t2,0,2},{w,1,0},{t1,1,1}},-1,-1,0,1,-1,3}; }
  void bad(const char*m){ printf("FAIL %s\n",m); exit(1); }
  void run(){ for(int w:rest(v,{})) if(!leaf(w)) for(int t1:best(v,{w})) for(int t2:best(w,{v})) go(w,t1,t2,0); }
  void go(int w,int t1,int t2,int dep){
    if(dep>4) bad("loop");
    bool outside=false; for(int x:W2) if(!isin(x,{v,w,t1,t2})) outside=true;
    if(outside){ auto a=sp1(w,t1,t2), b=sp2(w,t1,t2); if(a.empty()&&b.empty()) bad("no spare (i)"); if(!a.empty()) emit(S1(w,t1,t2),a); if(!b.empty()) emit(S2(w,t1,t2),b); return; }
    bool V=even(v),W=even(w),A=even(t1),B=even(t2);
    if(A&&B){ for(int n2:best(t1,{v})) go(t1,w,n2,dep+1); return; }
    if((!V&&!B) || (W&&B&&!V)){ auto a=sp1(w,t1,t2); if(rest(v,{w,t1}).empty()) bad("row 2"); emit(S1(w,t1,t2),a); return; }
    if(!W){ auto b=sp2(w,t1,t2); if(rest(w,{v,t2}).empty()) bad("row 3"); emit(S2(w,t1,t2),b); return; }
    // now v, w in W2
    if(A){ auto a=sp1(w,t1,t2); if(!a.empty()){ emit(S1(w,t1,t2),a); return; }
      for(int n2:best(t1,{v})){ auto c=sp1(t1,w,n2); if(c.empty()) bad("vwt1"); emit(S1(t1,w,n2),c);} return; }
    if(!B){ bool any=false; for(int x:rest(v,{w})) if(!leaf(x)){ any=true; for(int n2:best(x,{v})){ auto c=sp2(x,w,n2); if(c.empty()) bad("vw x"); emit(S2(x,w,n2),c);} }
      if(any) return;
      for(int b:rest(w,{v})) for(int c:rest(b,{w})) if(!leaf(c)){ any=true;
        for(int c2:rest(b,{w,c})) for(int d:rest(c,{b})){ vector<pair<int,int>> q; for(int x:rest(c,{b,d})) q.push_back({x,c}); if(q.empty()) bad("S3 spare");
          emit({"S3",{{v,0,0},{b,0,1},{d,0,3},{t1,1,0},{w,1,1},{c,1,2},{c2,1,3}},-1,-1,0,2,-1,6},q);} }
      if(any) return;
      vector<int> bs; for(int b:rest(w,{v})) if(!leaf(b)) bs.push_back(b); if(bs.size()<3){ few++; return; }
      for(int b:bs) for(int b2:bs) for(int b3:bs) if(b!=b2&&b!=b3&&b2!=b3) for(int c:rest(b,{w}))
        emit({"S4",{{v,0,0},{b,0,1},{b2,0,3},{t1,1,0},{w,1,1},{c,1,2}},-1,-1,0,2,-1,5},{{b3,w}});
      return; }
    { auto b=sp2(w,t1,t2); if(!b.empty()){ emit(S2(w,t1,t2),b); return; }
      bool any=false;
      for(int u:rest(t2,{w})) for(int d:rest(u,{t2})) if(!leaf(d)){ any=true;
        for(int d2:rest(u,{t2,d})) for(int e:rest(d,{u})){ vector<pair<int,int>> q; for(int x:rest(d,{u,e})) q.push_back({x,d}); if(q.empty()) bad("S5 spare");
          emit({"S5",{{v,0,0},{t2,0,1},{d,0,2},{d2,0,3},{t1,1,0},{w,1,1},{u,1,2},{e,1,4}},-1,-1,1,3,-1,7},q);} }
      if(any) return;
      vector<int> us; for(int u:rest(t2,{w})) if(!leaf(u)) us.push_back(u); if(us.size()<3){ few++; return; }
      for(int u:us) for(int u2:us) for(int u3:us) if(u!=u2&&u!=u3&&u2!=u3) for(int l:rest(u,{t2}))
        emit({"S6",{{v,0,0},{t2,0,1},{l,0,2},{t1,1,0},{w,1,1},{u,1,2},{u2,1,4}},-1,-1,1,3,-1,6},{{u3,t2}});
    }
  }
};
// 3.3: start along the path q (q[0]=v, last = y); spares at g = q[l-1]. W2 as list. Free shift used when needed.
// returns all starts; if needs m (spare in W2) or o, the parity is left to the caller.
static vector<Start> pathStarts(const Tree&T,const vector<int>&q,const vector<int>&W2,bool all,bool&failed){
  int l=(int)q.size()-1; vector<Start> R; failed=false;
  auto onp=[&](int x){ for(int y:q) if(x==y) return true; return false; };
  auto base=[&](int k,int t){ Start S; S.name=k?"shift":"path"; for(int i=0;i<=l;i++){ int pl=i/2; if(k&&i>=k&&(i-k)%2==0) pl++; S.pl.push_back({q[i],i%2,pl}); } if(k) S.pl.push_back({t,k%2,k/2}); S.D=l+(k?1:0); S.yEnd=l%2; S.yNode=q[l]; S.p=placeOf(S,q[l]); return S; };
  int g=q[l-1];
  bool outp=false; for(int x:W2) if(!onp(x)) outp=true;
  long long N=T.N; if(N<0){ N=0; for(long long d:T.deg) N+=d; N/=2; }
  auto sum=[&](const Start&S){ long long s=0; for(auto&p:S.pl) if(T.deg[p.node]%2==0) s+= p.end? N-p.place : p.place; return s; };
  auto spares=[&](Start S,int t){ for(int x:T.adj[g]) if(!onp(x)&&x!=t){ S.s=x; S.sAt=g; R.push_back(S); if(!all) break; } };
  Start S=base(0,-1);
  if(outp || sum(S)%2==0){ spares(S,-1); return R; }
  bool any=false;
  for(int k=1;k<=l&&(all||!any);k++){ int c=0; for(int i=k;i<=l;i+=2) c^=(T.deg[q[i]]%2==0); if(!c) continue;
    for(int t:T.adj[q[k-1]]) if(!onp(t)){ any=true; Start Z=base(k,t); if(sum(Z)%2) failed=true; spares(Z,t); if(!all) break; } }
  if(!any) failed=true;
  return R;
}
// full check of a start from the edges. returns 0 if good. kind: 0 sum even, 1 m decides, 2 needs o
static int checkStart(const Tree&T,const Start&S,const vector<int>&W2,int&kind){
  long long N=T.N; if(N<0){ N=0; for(long long d:T.deg) N+=d; N/=2; }
  auto find=[&](int x)->const Pl*{ for(auto&q:S.pl) if(q.node==x) return &q; return nullptr; };
  if(S.pl.size()>8) return 1;
  vector<int> df; int E=0;
  for(size_t i=0;i<S.pl.size();i++) for(size_t j=0;j<S.pl.size();j++) if(i!=j&&S.pl[i].node==S.pl[j].node) return 2;
  for(auto&a:S.pl){ if(a.place>4) return 3; for(int y:T.adj[a.node]) if(auto*b=find(y)) if(a.node<y){ if(a.end==b->end) return 4; df.push_back(a.place+b->place); E++; } }
  if(E!=(int)S.pl.size()-1) return 5;
  sort(df.begin(),df.end()); for(int i=0;i<E;i++) if(df[i]!=i) return 6;
  if(E!=S.D) return 7;
  vector<int> c[2]; for(auto&a:S.pl) c[a.end].push_back(a.place); if(S.yNode<0) c[S.yEnd].push_back(S.p);
  for(int e=0;e<2;e++){ sort(c[e].begin(),c[e].end()); for(size_t i=0;i<c[e].size();i++) if(c[e][i]!=(int)i) return 8; }
  if((int)c[1-S.yEnd].size()+S.p!=S.D) return 9;      // first free leaf place pays deficit D
  const Pl*g=find(S.sAt); if(!g||find(S.s)) return 10; bool ad=false; for(int y:T.adj[S.sAt]) ad|=y==S.s; if(!ad) return 11;
  if(g->end==S.yEnd) return 12;                        // spare must come to stand at y's own end
  // parity
  bool out=false,sw=false; long long sum=0; for(int x:W2){ if(auto*a=find(x)) sum+= a->end? N-a->place : a->place; else if(x==S.s) sw=true; else out=true; }
  kind= out?2: sw?1:0; if(kind==0&&sum%2) return 13;
  return 0;
}
