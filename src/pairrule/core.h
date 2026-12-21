// core.h: graceful lines, the T2 single insert and the near-miss move N (bandfix "wnim"), canonical forms.
// A line on m dots (m <= 16) is a list of m-1 edges (a,b), a<b, on slots 0..m-1; graceful = lengths 1..m-1 once each.
// T2: gap g (0..m) whose crossing brackets are the k longest; new leaf at slot g on the old dot at distance m-k.
// N : same kind of gap g1, leaf l1 at distance D = m-1-k (one short; D doubled, D+1 empty), then on the m+1 line a
//     leaf l2 at gap g2 on a dot at distance D+2 such that the m+2 line is graceful (B1 with e = M+1).
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K;
typedef vector<pair<int,int>> Edges;

static inline K pack(Edges E){ sort(E.begin(),E.end()); K k=0; for(auto&e:E) k=(k<<8)|(unsigned)(e.first*16+e.second); return k; }
static inline void unpack(K k,int m,Edges&E){ E.resize(m-1); for(int i=m-2;i>=0;i--){ unsigned b=(unsigned)(k&255); E[i]={(int)(b>>4),(int)(b&15)}; k>>=8; } }
static inline Edges mirrorE(const Edges&E,int m){ Edges F; for(auto&e:E) F.push_back({m-1-e.second,m-1-e.first}); return F; }
// canonical up to mirror; returns key and whether the mirror was taken
static inline K canonK(const Edges&E,int m,bool&mir){ K a=pack(E), b=pack(mirrorE(E,m)); mir = b<a; return mir?b:a; }

struct Move {            // all slots pre-mirror; g1,p1 in source coords; g2,p2 in coords of the m+1 line (N only)
  int type;              // 0 = T2, 1 = N
  int g1,p1,g2,p2;       // gaps and parents
  int D,k;               // k = number of crossing brackets at g1; D = new length (T2: m-k; N: m-1-k)
};
static inline int shiftT(const Move&mv,int s){ int t=s+(s>=mv.g1); if(mv.type==1) t+= (t>=mv.g2); return t; } // old slot -> new slot
static inline int newL1(const Move&mv){ return mv.type==0? mv.g1 : mv.g1+(mv.g1>=mv.g2); }
static inline int newL2(const Move&mv){ return mv.g2; }
static inline int parL1(const Move&mv){ return shiftT(mv,mv.p1); }
static inline int parL2(const Move&mv){ return mv.p2+(mv.p2>=mv.g2); }

static inline Edges insertLeaf(const Edges&E,int g,int p){ Edges F; F.reserve(E.size()+1);
  for(auto&e:E) F.push_back({e.first+(e.first>=g),e.second+(e.second>=g)}); int pp=p+(p>=g); F.push_back({min(g,pp),max(g,pp)}); return F; }

// enumerate all T2 and N moves from graceful line E on m dots; cb(move, new edges (pre-mirror), new size)
template<class CB> void genMoves(const Edges&E,int m,bool wantT2,bool wantN,CB cb){
  int cnt[40];
  for(int g=0; g<=m; g++){
    int k=0, mn=1000; for(auto&e:E) if(e.first<g && g<=e.second){k++; mn=min(mn,e.second-e.first);}
    if(k>0 && mn!=m-k) continue;   // crossing lengths distinct; top-k iff min = m-k
    // T2
    if(wantT2){ int d=m-k; for(int pp: {g-d, g+d}){ if(pp<0||pp>m||pp==g) continue; int p = pp>g? pp-1: pp; if(p<0||p>=m) continue;
        Move mv{0,g,p,-1,-1,d,k}; cb(mv, insertLeaf(E,g,p), m+1); if(d==0) break; } }
    if(wantN){ int D=m-1-k; if(D<1) continue;
      for(int pp: {g-D, g+D}){ if(pp<0||pp>m||pp==g) continue; int p = pp>g? pp-1: pp; if(p<0||p>=m) continue;
        Edges E1=insertLeaf(E,g,p); int m1=m+1;
        for(int g2=0; g2<=m1; g2++){
          for(int l=0;l<=m1+1;l++) cnt[l]=0;
          for(auto&e:E1){ int L=e.second-e.first + (e.first<g2 && g2<=e.second); cnt[L]++; }
          int e2=D+2; // new length must fill: lengths 1..m1 except e2 present once each
          bool ok = (cnt[e2]==0); for(int l=1;l<=m1 && ok;l++) if(l!=e2 && cnt[l]!=1) ok=false;
          if(!ok) continue;
          for(int qq: {g2-e2, g2+e2}){ if(qq<0||qq>m1) continue; int q = qq>g2? qq-1: qq; if(q<0||q>=m1) continue;
            Move mv{1,g,p,g2,q,D,k}; cb(mv, insertLeaf(E1,g2,q), m+2); }
        }
      }
    }
  }
}

// ---- tree canonical forms (AHU strings) ----
static string encR(int r,int par,const vector<vector<int>>&A){ vector<string> c; for(int y:A[r]) if(y!=par) c.push_back(encR(y,r,A)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
static vector<vector<int>> adj(const Edges&E,int m){ vector<vector<int>> A(m); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);} return A; }
static string treeCanon(const vector<vector<int>>&A){ int m=A.size(); if(m==1) return "()"; vector<int> deg(m); vector<int> cur; vector<char> gone(m,0);
  for(int i=0;i<m;i++){deg[i]=A[i].size(); if(deg[i]<=1) cur.push_back(i);} int rem=m;
  while(rem>2){ vector<int> nx; for(int x:cur){gone[x]=1;rem--; for(int y:A[x]) if(!gone[y]&&--deg[y]==1) nx.push_back(y);} cur=nx; }
  string best; for(int c=0;c<m;c++) if(!gone[c]){string s=encR(c,-1,A); if(best.empty()||s<best) best=s;} return best; }
// rooted canonical string of every vertex (orbit labels)
static vector<string> rootedAll(const vector<vector<int>>&A){ vector<string> r(A.size()); for(size_t v=0;v<A.size();v++) r[v]=encR(v,-1,A); return r; }
static bool isGraceful(const Edges&E,int m){ vector<int> c(m+1,0); for(auto&e:E){int L=e.second-e.first; if(L<1||L>=m||c[L]) return false; c[L]=1;} return true; }
static string edgesStr(const Edges&E){ string s; for(auto&e:E){ if(!s.empty()) s+=" "; s+=to_string(e.first)+"-"+to_string(e.second);} return s; }
