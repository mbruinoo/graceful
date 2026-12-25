// INNER4: tables of labellings, written from the definition and the joining rule. No sum masks above 64, words are strings.
// Side of step i inside a word = i mod 2. place = number of nodes of the same side below. An alpha-labelling: places fill both sides, sums of the two places along the edges are 0..n-2 once each.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
#define MUST(c) do{ if(!(c)){ fprintf(stderr,"MUST %s:%d %s\n",__FILE__,__LINE__,#c); abort(); } }while(0)
static const int NP=25, NX=13; // pieces to NP nodes; complete search to NX nodes, joins above
struct Sz{ int s[2]; int n()const{return s[0]+s[1];} };
static Sz sizes(const char*w,int L){ Sz z{{0,0}}; for(int i=0;i<L;i++){ z.s[i&1]++; if(w[i]=='1') z.s[1-(i&1)]++; } return z; }
static bool ok3(const string&w){ return w.find("000")==string::npos; }
template<class F> static void words(int n,F f){ string s; function<void(int)> go=[&](int m){ if(m==n){ f(s); return; } for(int c=0;c<2;c++){ if(m+1+c>n) continue; s.push_back('0'+c); if(s.size()<3||s.compare(s.size()-3,3,"000")) go(m+1+c); s.pop_back(); } }; go(0); }
// complete search: calls out(places of steps, places of leaves)
template<class F> static void search(const string&w,F out){ int L=w.size(); Sz S=sizes(w.data(),L); bool us[2][64]={},su[128]={}; int st[64],le[64]; function<void(int)> go=[&](int i){ if(i==L){ out(st,le); return; } int k=i&1; for(int x=0;x<S.s[k];x++){ if(us[k][x]||(i&&su[x+st[i-1]])) continue; us[k][x]=true; st[i]=x; int q=i?x+st[i-1]:127; su[q]=true; if(w[i]=='1'){ for(int y=0;y<S.s[1-k];y++) if(!us[1-k][y]&&!su[x+y]){ us[1-k][y]=su[x+y]=true; le[i]=y; go(i+1); us[1-k][y]=su[x+y]=false; } } else go(i+1); us[k][x]=false; su[q]=false; } }; go(0); }
struct Pieces{ vector<int> at; vector<u32> r; static u32 key(const char*w,int L){ u32 k=1; for(int i=0;i<L;i++) k=2*k+(w[i]=='1'); return k; }
  const u32* row(const char*w,int L)const{ int a=at[key(w,L)]; MUST(a>=0); return &r[a]; } // row[p] = mask of places of the last step
  void build(){ at.assign(1u<<(NP+1),-1); for(int n=1;n<=NP;n++){ vector<string> W; words(n,[&](const string&s){W.push_back(s);}); for(auto&w:W){ at[key(w.data(),w.size())]=r.size(); r.resize(r.size()+sizes(w.data(),w.size()).s[0],0); }
      #pragma omp parallel for schedule(dynamic,32)
      for(size_t z=0;z<W.size();z++){ const string&w=W[z]; int L=w.size(); Sz S=sizes(w.data(),L); u32*M=&r[at[key(w.data(),L)]]; int ls=(L-1)&1; if(n<=NX){ search(w,[&](int*st,int*){ M[st[0]]|=1u<<st[L-1]; }); continue; }
        for(int c=1;c<L;c++){ Sz A=sizes(w.data(),c); int zs=(c-1)&1,us=c&1; int Q=S.s[us]-A.s[us],P=A.s[zs]; const u32*X=row(w.data(),c),*Y=row(w.data()+c,L-c);
          for(int p=0;p<A.s[0];p++) for(u32 m=X[p];m;m&=m-1){ int q=__builtin_ctz(m); int u=P-1-q; if(u<Q) M[p]|=Y[u]<<A.s[ls]; // left part low
              u=Q-1-q; if(u>=0) M[p+S.s[0]-A.s[0]]|=Y[u]; } } } } } // left part high
  u32 last(const char*w,int L)const{ Sz S=sizes(w,L); const u32*q=row(w,L); u32 m=0; for(int p=0;p<S.s[0];p++) m|=q[p]; return m; } };
static Pieces TB;
// blocks round v: T.m[a][c] = mask of places of the last step, a = place of the first step, c = place of v <= CX
static int CX=10;
struct Blk{ int F,G,V; vector<u64> m; u64&at(int a,int c){return m[a*(CX+1)+c];} u64 at(int a,int c)const{return m[a*(CX+1)+c];} };
static unordered_map<string,Blk> SMALL; static const int NB=13;
static string bkey(const string&w,int v,int lf){ return w+char('A'+v)+char('0'+lf); }
static void smallBlocks(){ vector<string> W; for(int n=NB;n>=1;n--) words(n,[&](const string&s){W.push_back(s);});
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t z=0;z<W.size();z++){ const string&w=W[z]; int L=w.size(); Sz S=sizes(w.data(),L); vector<Blk> T(2*L); for(int i=0;i<2*L;i++){ int v=i/2,lf=i&1; T[i].F=S.s[0];T[i].G=S.s[(L-1)&1];T[i].V=S.s[(v+lf)&1]; T[i].m.assign(T[i].F*(CX+1),0); }
    search(w,[&](int*st,int*le){ for(int v=0;v<L;v++){ if(st[v]<=CX) T[2*v].at(st[0],st[v])|=1ull<<st[L-1]; if(w[v]=='1'&&le[v]<=CX) T[2*v+1].at(st[0],le[v])|=1ull<<st[L-1]; } });
    #pragma omp critical
    for(int i=0;i<2*L;i++) if(!(i&1)||w[i/2]=='1') SMALL[bkey(w,i/2,i&1)]=T[i]; } }
struct Blocks{ unordered_map<string,Blk> mem; size_t used=0; void trim(size_t lim=12000000){ if(used>lim){ mem.clear(); used=0; } }
  const Blk& get(const string&w,int v,int lf){ string k=bkey(w,v,lf); auto s=SMALL.find(k); if(s!=SMALL.end()) return s->second; auto it=mem.find(k); if(it!=mem.end()) return it->second; int L=w.size(); Sz S=sizes(w.data(),L); MUST(S.s[0]<=64&&S.s[1]<=64&&S.n()>NB); Blk T; int vs=(v+lf)&1,ls=(L-1)&1; T.F=S.s[0];T.G=S.s[ls];T.V=S.s[vs]; T.m.assign(T.F*(CX+1),0);
    for(int c=1;c<L;c++){ Sz A=sizes(w.data(),c),B{{S.s[0]-A.s[0],S.s[1]-A.s[1]}}; int zs=(c-1)&1,us=c&1,P=A.s[zs],Q=B.s[us]; if(v>=c){ if(A.n()>NP) continue; const Blk Y=get(w.substr(c),v-c,lf); const u32*X=TB.row(w.data(),c); for(int p=0;p<A.s[0];p++) for(u32 m=X[p];m;m&=m-1){ int q=__builtin_ctz(m),u=P-1-q; if(u<Q) for(int e=0;e+A.s[vs]<=CX;e++) T.at(p,e+A.s[vs])|=Y.at(u,e)<<A.s[ls]; u=Q-1-q; if(u>=0) for(int e=0;e<=CX;e++) T.at(p+B.s[0],e)|=Y.at(u,e); } }
      else { if(B.n()>NP) continue; const Blk X=get(w.substr(0,c),v,lf); const u32*Y=TB.row(w.data()+c,L-c); for(int p=0;p<X.F;p++) for(int e=0;e<=CX;e++) for(u64 m=X.at(p,e);m;m&=m-1){ int q=__builtin_ctzll(m),u=P-1-q; if(u<Q) T.at(p,e)|=(u64)Y[u]<<A.s[ls]; u=Q-1-q; if(u>=0&&e+B.s[vs]<=CX) T.at(p+B.s[0],e+B.s[vs])|=(u64)Y[u]; } } }
    used+=T.m.size()+20; return mem[k]=T; } };
