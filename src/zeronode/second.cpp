// Second program for the longest-edge table; shares no code with all.cpp / nonleaf.py.
// It lists every graceful tree on 0..n-1 by choosing, for each length from the longest down,
// where the edge of that length goes (skipping cycles), and records which (tree, longest edge)
// and which (tree, longest edge, next longest) occur. No tree generator, no per-edge search.
// The length n-2 edge is taken as (0,n-2): replacing x by n-1-x gives the other case.
// g++ -O3 -march=native -pthread -o second second.cpp ; ./second n [outfile]
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u;
static u mix(u x){ x+=0x9e3779b97f4a7c15ULL; x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL; x=(x^(x>>27))*0x94d049bb133111ebULL; return x^(x>>31); }
struct R{ int sz; vector<int> ch; u h; };      // rooted trees, h = mix(1 + sum over children of mix(h))
vector<R> T; unordered_map<u,int> id;
void gen(int m){ // all rooted trees with m nodes, as multisets of smaller ones (indices non-increasing)
  vector<int> c; function<void(int,int,u)> go=[&](int left,int maxi,u s){ if(!left){ u h=mix(1+s); if(id.count(h)){fprintf(stderr,"collision\n");exit(1);} id[h]=T.size(); T.push_back({m,c,h}); return; }
    for(int i=0;i<=maxi && i<(int)T.size();i++) if(T[i].sz<=left && T[i].sz<m){ c.push_back(i); go(left-T[i].sz,i,s+mix(T[i].h)); c.pop_back(); } };
  go(m-1,INT_MAX,0); }
string code(int i){ vector<string> v; for(int c:T[i].ch) v.push_back(code(c)); sort(v.begin(),v.end()); string s="("; for(auto&x:v)s+=x; return s+")"; }
int n;
struct W{ int p[32]; uint32_t adj[32]; unordered_set<u> E,N; u last=~0ULL;
  int f(int x){ while(p[x]!=x) x=p[x]; return x; }
  u h(int v,int from){ u s=0; uint32_t m=adj[v]; if(from>=0) m&=~(1u<<from); while(m){ int w=__builtin_ctz(m); m&=m-1; s+=mix(h(w,v)); } return mix(1+s); }
  void leaf(){ u a=h(0,n-1), b=h(n-1,0), c=h(n-2,0);
    u e = mix(min(a,b))+3*mix(max(a,b)); E.insert(e);
    N.insert(mix(a)+3*mix(b)+7*mix(c)); }
  void go(int l){ if(!l){ leaf(); return; }
    for(int i=0;i+l<n;i++){ int x=f(i),y=f(i+l); if(x==y) continue; p[x]=y; adj[i]|=1u<<(i+l); adj[i+l]|=1u<<i; go(l-1); p[x]=x; adj[i]&=~(1u<<(i+l)); adj[i+l]&=~(1u<<i); } }
  void add(int i,int j){ p[f(i)]=f(j); adj[i]|=1u<<j; adj[j]|=1u<<i; }
};
int main(int argc,char**argv){ n=atoi(argv[1]); int TH=4;
  for(int m=1;m<=n-1;m++) gen(m);
  // split the work on the positions of lengths n-3 and n-4
  vector<pair<int,int>> jobs; for(int i=0;i<3;i++) for(int j=0;j<4;j++) jobs.push_back({i,j});
  vector<W> w(TH); atomic<int> next{0}; vector<thread> th;
  for(int t=0;t<TH;t++) th.emplace_back([&,t]{ W&q=w[t]; for(int k;(k=next++)<(int)jobs.size();){
      for(int i=0;i<32;i++){q.p[i]=i;q.adj[i]=0;} q.add(0,n-1); q.add(0,n-2);
      auto [i,j]=jobs[k]; int a=i,b=i+n-3; if(q.f(a)==q.f(b)) continue; q.add(a,b);
      if(q.f(j)==q.f(j+n-4)) continue; q.add(j,j+n-4); q.go(n-5); } });
  for(auto&x:th)x.join();
  unordered_set<u> E,N; for(auto&q:w){ E.insert(q.E.begin(),q.E.end()); N.insert(q.N.begin(),q.N.end()); }
  // every (tree, edge between two non-leaf nodes) = unordered pair of rooted trees with >=2 nodes each
  vector<int> big; for(int i=0;i<(int)T.size();i++) if(T[i].sz>=2 && T[i].sz<=n-2) big.push_back(i);
  auto law=[&](int a,int b){ if(n%2) return false; int ev=0; function<void(int,int)> d=[&](int x,int up){ ev+=(T[x].ch.size()+up)%2==0; for(int c:T[x].ch) d(c,1); };
    d(a,1); d(b,1); return ev==2 && (T[a].ch.size()+1)%2==0 && (T[b].ch.size()+1)%2==0; };
  // whole trees (leaf edges too) with some edge that can never be longest: compare Van Bussel's thesis, Table 4.4
  set<u> badT; for(int a=0;a<(int)T.size();a++) for(int b=a;b<(int)T.size();b++) if(T[a].sz+T[b].sz==n){ u A=T[a].h,B=T[b].h; if(E.count(mix(min(A,B))+3*mix(max(A,B)))) continue;
    vector<vector<int>> g(1); function<void(int,int)> bd=[&](int t,int v){ for(int c:T[t].ch){ int w=g.size(); g.push_back({v}); g[v].push_back(w); bd(c,w); } };
    bd(a,0); int r=g.size(); g.push_back({0}); g[0].push_back(r); bd(b,r);
    function<u(int,int)> hs=[&](int v,int up){ u s=0; for(int w:g[v]) if(w!=up) s+=mix(hs(w,v)); return mix(1+s); };
    u best=~0ULL; for(int v=0;v<n;v++) best=min(best,hs(v,-1)); badT.insert(best); }
  printf("n=%d trees_with_an_edge_that_is_never_longest=%zu\n",n,badT.size());
  FILE*o=fopen(argc>2?argv[2]:"/dev/null","w"); long tot=0,no=0,lw=0,lawbad=0,nt=0,nno=0;
  for(int a:big) for(int b:big) if(T[a].sz+T[b].sz==n){
    u A=T[a].h,B=T[b].h; bool yes=E.count(mix(min(A,B))+3*mix(max(A,B)));
    if(a<=b){ tot++; bool L=law(a,b); if(L&&yes) lawbad++; if(!yes){ no++; if(L) lw++; else fprintf(o,"E %s %s\n",code(a).c_str(),code(b).c_str()); } }
    // next longest: any child c of the end numbered 0 (the other end gets n-1)
    set<int> cs(T[a].ch.begin(),T[a].ch.end());
    for(int c:cs){ if(!yes) continue; nt++; if(!N.count(mix(A)+3*mix(B)+7*mix(T[c].h))){ nno++; fprintf(o,"N %s %s %s\n",code(a).c_str(),code(b).c_str(),code(c).c_str()); } } }
  fclose(o);
  printf("n=%d nonleaf_edges=%ld no=%ld law=%ld other=%ld law_contradicted=%ld | next: cases=%ld impossible=%ld\n",n,tot,no,lw,no-lw,lawbad,nt,nno); }
