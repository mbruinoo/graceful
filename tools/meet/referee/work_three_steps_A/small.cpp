// Referee A: (1) every tree with <=3 edges per node to N nodes, filtered by the definition (a leaf-to-leaf path with all nodes within 3 steps);
// (2) the same trees from words, up to isomorphism; (3) complete search for an alpha-labelling of every tree of the class.
#include "lib.h"
typedef vector<vector<int>> G;
static string rooted(const G&g,int x,int p){ vector<string>c; for(int y:g[x]) if(y!=p)c.push_back(rooted(g,y,x)); sort(c.begin(),c.end()); string s="("; for(auto&t:c)s+=t; return s+")"; }
static string canon(const G&g){ int n=g.size(); vector<int>deg(n),lv; for(int i=0;i<n;i++){deg[i]=g[i].size(); if(deg[i]<=1)lv.push_back(i);} int left=n; while(left>2){ left-=lv.size(); vector<int>nx; for(int x:lv)for(int y:g[x]) if(--deg[y]==1)nx.push_back(y); lv=nx;}
  string a=rooted(g,lv[0],-1); if(lv.size()==2){string b=rooted(g,lv[1],-1); a=min(a,b);} return a; }
static G fromcanon(const string&s){ G g; vector<int>st; for(char c:s){ if(c=='('){int x=g.size(); g.push_back({}); if(!st.empty()){g[x].push_back(st.back()); g[st.back()].push_back(x);} st.push_back(x);} else st.pop_back(); } return g; }
// member: 0 none, 1 has a path (any branches), 3 has a path whose nodes carry no full fork
static int member(const G&g){ int n=g.size(); if(n==1) return 0; int res=0; vector<int>lv; for(int i=0;i<n;i++) if(g[i].size()==1) lv.push_back(i);
  for(size_t a=0;a<lv.size();a++){ vector<int>par(n,-2),q={lv[a]}; par[lv[a]]=-1; for(size_t h=0;h<q.size();h++)for(int y:g[q[h]]) if(par[y]==-2){par[y]=q[h];q.push_back(y);}
    for(size_t b=a+1;b<lv.size();b++){ vector<int>d(n,-1),qq; for(int x=lv[b];x>=0;x=par[x]){d[x]=0;qq.push_back(x);} size_t P=qq.size();
      bool ok=true; for(size_t h=0;h<qq.size();h++)for(int y:g[qq[h]]) if(d[y]<0){d[y]=d[qq[h]]+1; if(d[y]>3)ok=false; qq.push_back(y);}
      if(!ok) continue; res|=1; bool fork=false; for(size_t h=0;h<P&&!fork;h++){int u=qq[h]; for(int v:g[u]) if(d[v]==1){ int full=0; for(int c:g[v]) if(d[c]==2 && g[c].size()==3) full++; if(full==2)fork=true; }}
      if(!fork) return 3; } }
  return res; }
// complete search: colours numbered 0..size-1, edge sums 0..m-1 distinct
struct Sol{ int rot=0; int n; vector<int>ord,par,col,f; uint64_t use[2],sums,full[2],allsum; long nodes=0;
  long budget; mt19937 rng{7}; bool rec(int i){ if(i==n) return true; if(--budget<0) return false; int x=ord[i],c=col[x],p=par[x]; uint64_t av=full[c]&~use[c]; if(p>=0){ int fp=f[p]; av&=~(sums>>fp); if(fp<63) av&=(allsum>>fp); }
    while(av){ int v; if(budget<0)return false; uint64_t hi=rot? av&(~0ull<<rot):av; v=__builtin_ctzll(hi?hi:av); av&=~(1ull<<v); f[x]=v; use[c]|=1ull<<v; if(p>=0)sums|=1ull<<(v+f[p]); if(rec(i+1))return true; use[c]^=1ull<<v; if(p>=0)sums^=1ull<<(v+f[p]); } return false; }
  bool solve(const G&g){ n=g.size(); long lim=3000;
    for(int att=0;;att++){ bool complete = att>=200; par.assign(n,-1); col.assign(n,0); f.assign(n,0);
      int r=0; for(int i=0;i<n;i++) if(g[i].size()>g[r].size()) r=i; if(att&&!complete) r=rng()%n; rot=(att&&!complete)? rng()%8:0;
      ord={r}; for(int h=0;h<(int)ord.size();h++){int x=ord[h]; vector<int>nb=g[x]; if(att&&!complete) shuffle(nb.begin(),nb.end(),rng); for(int y:nb) if(y!=par[x]){par[y]=x;col[y]=!col[x];ord.push_back(y);}}
      int sz[2]={0,0}; for(int c:col)sz[c]++; full[0]=(1ull<<sz[0])-1; full[1]=(1ull<<sz[1])-1; allsum=(1ull<<(n-1))-1; use[0]=use[1]=sums=0;
      budget = complete? (1L<<62) : lim; bool ok=rec(0);
      if(ok){ set<int>S; set<int>C[2]; for(int i=0;i<n;i++){ if(f[i]<0||f[i]>=sz[col[i]]) exit(9); C[col[i]].insert(f[i]); for(int y:g[i]) if(y>i){int t=f[i]+f[y]; if(t>=n-1)exit(9); S.insert(t);} }
        if((int)S.size()!=n-1||(int)C[0].size()!=sz[0]||(int)C[1].size()!=sz[1]) exit(9); return true; }
      if(budget>=0) return false;   // the search ran out on its own: there is none
      if(att%20==19) lim*=4; } } };
int main(int argc,char**argv){ int N=atoi(argv[1]);
  // words -> trees up to isomorphism (letters after the cap, last one e)
  vector<unordered_set<string>> wAll(N+1),wNoK(N+1); long nwords=0;
  { string w; Stretch s; function<void(int,bool)> rec=[&](int nodes,bool hask){ int tot=nodes+1; if(tot<=N){ build(w+"e",true,s); G g(s.n); for(auto&e:s.ed){g[e.first].push_back(e.second);g[e.second].push_back(e.first);} string c=canon(g); wAll[tot].insert(c); if(!hask){wNoK[tot].insert(c); nwords++;} }
      for(int l=0;l<NL;l++){ int m=nodes+lnodes(l); if(m+1>N) continue; w+=LET[l]; rec(m,hask||l==10); w.pop_back(); } }; rec(1,false); }
  printf("words over ten letters (with the far e) to %d nodes: %ld\n",N,nwords);
  vector<string> lev={"()"}; long tAll=0,tNoK=0,mis=0; Sol sol;
  for(int n=2;n<=N;n++){ unordered_set<string> nx; for(auto&c:lev){ G g=fromcanon(c); int m=g.size(); for(int x=0;x<m;x++) if(g[x].size()<3){ G h=g; h.push_back({x}); h[x].push_back(m); nx.insert(canon(h)); } }
    lev.assign(nx.begin(),nx.end()); sort(lev.begin(),lev.end()); long a=0,b=0;
    { atomic<size_t> nx2{0}; atomic<long> A{0},B{0},M{0}; vector<string> none; mutex mu; vector<thread> th;
      for(int t=0;t<3;t++) th.emplace_back([&]{ Sol so; size_t i; while((i=nx2++)<lev.size()){ const string&c=lev[i]; G g=fromcanon(c); int mm=member(g); bool inA=mm&1,inB=mm&2; A+=inA; B+=inB; if(inA!=(wAll[n].count(c)>0))M++; if(inB!=(wNoK[n].count(c)>0))M++;
          if(inA && !so.solve(g)){ lock_guard<mutex> l(mu); none.push_back(c+(inB?"1":"0")); } } });
      for(auto&x:th)x.join(); a=A; b=B; mis+=M; sort(none.begin(),none.end());
      for(auto&cc:none){ string c=cc.substr(0,cc.size()-1); bool inB=cc.back()=='1'; Stretch s; vector<string> found; function<void(string,int)> rec=[&](string w,int nodes){ if(nodes+1==n){ build(w+"e",true,s); G t(s.n); for(auto&e:s.ed){t[e.first].push_back(e.second);t[e.second].push_back(e.first);} if(canon(t)==c) found.push_back(w+"e"); return;} for(int l=0;l<NL;l++) if(nodes+lnodes(l)+1<=n) rec(w+LET[l],nodes+lnodes(l)); }; rec("",1);
        printf("NO LABELLING n=%d kfree=%d words:",n,inB?1:0); for(auto&x:found)printf(" %s",x.c_str()); printf("\n"); } }
    tAll+=a; tNoK+=b; printf("n=%d subcubic %zu class(all letters) %ld class(no full fork) %ld | from words %zu %zu\n",n,lev.size(),a,b,wAll[n].size(),wNoK[n].size()); fflush(stdout); }
  printf("totals: all %ld, no-k %ld, membership mismatches %ld\n",tAll,tNoK,mis); }
