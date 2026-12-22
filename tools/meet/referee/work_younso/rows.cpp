// Independent test of Younso hexagon:2611.01156v1 sections 3-4, from the definitions in section 2.
// Letters: 0,L,P,C (degree 3).  Enumerate ALL valid rows (a,w,b) with |w|<=K, ports 0..3, S, F; then close the recurrence.
#include <bits/stdc++.h>
#ifdef _OPENMP
#include <omp.h>
#endif
using namespace std; static long LIM=0; static long cut=0;
struct T{int n; vector<int> par; vector<int> col; int e,t; int sz[2];};
// build tree of a word; caps optional. node order = BFS from e so every node after the first has an earlier parent
static T build(const vector<int>&w,bool lc,bool rc){
  vector<vector<int>> adj; auto nw=[&](int p){adj.push_back({}); int v=adj.size()-1; if(p>=0){adj[p].push_back(v);adj[v].push_back(p);} return v;};
  vector<int> sp; for(size_t i=0;i<w.size();i++) sp.push_back(nw(i?sp[i-1]:-1));
  for(size_t i=0;i<w.size();i++){ if(w[i]>=1){int h=nw(sp[i]); for(int k=1;k<w[i];k++) nw(h);} }
  if(lc) nw(sp[0]); if(rc) nw(sp.back());
  T r; r.n=adj.size(); r.par.assign(r.n,-1); r.col.assign(r.n,0); vector<int> ord{sp[0]},pos(r.n,-1); pos[sp[0]]=0;
  for(size_t i=0;i<ord.size();i++) for(int x:adj[ord[i]]) if(pos[x]<0){pos[x]=ord.size(); r.par[pos[x]]=i; r.col[pos[x]]=!r.col[i]; ord.push_back(x);}
  r.e=0; r.t=pos[sp.back()]; r.sz[0]=r.sz[1]=0; for(int c:r.col) r.sz[c]++; return r;}
// extension: class-permutations with edge sums 0..B-2. returns 4x5 bit matrix: [a][b], b=4 -> any (finished)
struct Ext{const T&t; int B; unsigned us=0; unsigned uv[2]={0,0}; int f[40]; unsigned found=0,want; bool fin; long k=0;
  Ext(const T&t,bool fin):t(t),fin(fin){B=t.n;}
  void rec(int i,int a){ if(LIM&&++k>LIM) return; if(i==B){int b=t.sz[t.col[t.t]]-1-f[t.t]; if(fin) found|=1u<<4; else if(b<=3) found|=1u<<b; return;}
    if(!fin && i>t.t){int b=t.sz[t.col[t.t]]-1-f[t.t]; if(b>3||(found>>b&1)) return;} if(fin&&found) return;
    int c=t.col[i],p=f[t.par[i]]; for(int x=0;x<t.sz[c];x++) if(!(uv[c]>>x&1)&&!(us>>(x+p)&1)&&x+p<=B-2){uv[c]|=1u<<x;us|=1u<<(x+p);f[i]=x;rec(i+1,a);uv[c]&=~(1u<<x);us&=~(1u<<(x+p));}}
  unsigned run(int a){ if(a>=t.sz[0]) return 0; found=0;us=0;uv[0]=1u<<a;uv[1]=0;f[0]=a;rec(1,a);if(LIM&&k>LIM){
#pragma omp atomic
 cut++;}return found;}};
// start: ordinary graceful, port of exit in {s, I-1-s}
struct St{const T&t;int B;unsigned uv=0,ud=0;int f[40];unsigned found=0;bool fin;long k=0; St(const T&t,bool fin):t(t),fin(fin){B=t.n;}
  void rec(int i){ if(LIM&&++k>LIM) return; if(fin&&found) return; if(i==B){ if(fin) found|=16; else for(int s=0;s<4;s++) if(f[t.t]==s||f[t.t]==B-1-s) found|=1u<<s; return;}
    if(!fin&&i>t.t){int m=min(f[t.t],B-1-f[t.t]); if(m>3||(found>>m&1)) return;}
    int p=i?f[t.par[i]]:0; for(int x=0;x<B;x++) if(!(uv>>x&1)){int d=abs(x-p); if(i&&(ud>>d&1)) continue; uv|=1u<<x; if(i)ud|=1u<<d; f[i]=x; rec(i+1); uv&=~(1u<<x); if(i)ud&=~(1u<<d);}}
  unsigned run(){rec(0);if(LIM&&k>LIM){
#pragma omp atomic
 cut++;}return found;}};
int main(int c,char**v){int K=atoi(v[1]); if(c>2) LIM=atol(v[2]); 
  // tables: ext[len][code][a] mask, start[len][code]
  vector<vector<array<unsigned,5>>> tab(K+1),opt(K+1); long tr=0;
  for(int L=1;L<=K;L++){int N=1<<(2*L); tab[L].assign(N,{});opt[L].assign(N,{});
    #pragma omp parallel for schedule(dynamic)
    for(int x=0;x<N;x++){vector<int> w(L);for(int i=0;i<L;i++) w[i]=x>>(2*(L-1-i))&3;
      T a=build(w,0,0),b=build(w,0,1),s=build(w,1,0),sf=build(w,1,1);
      for(int q=0;q<4;q++){Ext e(a,0);unsigned m=e.run(q);Ext g(b,1);m|=g.run(q);tab[L][x][q]=m;opt[L][x][q]=m|(LIM&&e.k>LIM?15u:0u)|(LIM&&g.k>LIM?16u:0u);}
      St e(s,0);unsigned m=e.run();St g(sf,1);m|=g.run();tab[L][x][4]=m;opt[L][x][4]=m|(LIM&&e.k>LIM?15u:0u)|(LIM&&g.k>LIM?16u:0u);}
    for(auto&r:tab[L]) for(auto m:r) tr+=__builtin_popcount(m);
    printf("len<=%d distinct transitions %ld, searches cut short %ld\n",L,tr,cut); fflush(stdout);
    // closure with blocks <= L: state = last min(L-1,j) letters, last min(L,j+1) port sets (bit4 = S)
    typedef pair<vector<int>,vector<int>> S; map<S,pair<S,int>> seen; deque<S> q; S s0{{},{16}}; seen[s0]={s0,-1}; q.push_back(s0); bool ok=true;
    while(!q.empty()&&ok){S s=q.front();q.pop_front(); for(int a=0;a<4&&ok;a++){vector<int> w=s.first;w.push_back(a);unsigned U=0; 
        for(int l=1;l<=min<int>(L,w.size());l++){int code=0;for(int i=w.size()-l;i<(int)w.size();i++)code=code*4+w[i]; if(l-1>=(int)s.second.size())break; unsigned M=s.second[l-1]; for(int p=0;p<5;p++) if(M>>p&1) U|=tab[l][code][p];}
        if(!(U&17)){ok=false; string r(1,"0LPC"[a]); S y=s; while(seen[y].second>=0){r+="0LPC"[seen[y].second]; y=seen[y].first;} reverse(r.begin(),r.end()); bool o=false;{vector<unsigned> P{16};unsigned U=0;for(int j=1;j<=(int)r.size();j++){U=0;for(int l=1;l<=min(L,j);l++){int code=0;for(int i=j-l;i<j;i++)code=code*4+(int)string("0LPC").find(r[i]);for(int p=0;p<5;p++)if(P[j-l]>>p&1)U|=opt[l][code][p];}P.push_back(U&15);}o=U&17;}
          printf("  max block %d: rejected %s (%s)\n",L,r.c_str(),o?"undecided: rests on searches cut short":"definite: no table of such rows serves it");break;}
        S n; n.first=w; if((int)n.first.size()>L-1) n.first.erase(n.first.begin()); n.second=s.second; n.second.insert(n.second.begin(),U&15); if((int)n.second.size()>L)n.second.pop_back();
        if(!seen.count(n)){seen[n]={s,a};q.push_back(n);}}}
    if(ok) printf("  max block %d: CLOSES, %zu states\n",L,seen.size()); fflush(stdout);
  }}
