// Reader B, A'-26. Definitions only: words, sides, the parity rule, a search, a test from the definition.
// Written from the text (notes/proofs/aprime26_25dec.md); no code of the writer or of referee A was opened.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
using std::string; using std::vector; typedef uint64_t u64; typedef uint32_t u32;
inline int SLOPE(){ static int s=getenv("SLOPE")?atoi(getenv("SLOPE")):26; return s; }   // 26; the lead of section 8 uses 24
inline int mu(int n){ return SLOPE()*n/100-3; }
inline int nodes(const string&w){ int n=0; for(char c:w) n+= c=='1'?2:1; return n; }
struct Tree{ int L=0,n=0,sz[2]={0,0}; vector<int> side; vector<vector<int>> adj;   // steps are nodes 0..L-1, then the leaves
  Tree(){} explicit Tree(const string&w){ L=w.size(); n=L; for(int i=0;i<L;i++) side.push_back(i&1);
    adj.assign(L,{}); for(int i=1;i<L;i++) adj[i-1].push_back(i),adj[i].push_back(i-1);
    for(int i=0;i<L;i++) if(w[i]=='1'){ side.push_back(!(i&1)); adj.push_back({i}); adj[i].push_back(n++); }
    for(int s:side) sz[s]++; } };
// the parity rule of section 2, straight from the words of the text
inline bool allowed(const string&w,int p,int q){ int L=w.size(); Tree t(w); int A=t.sz[0],G=t.sz[(L-1)&1];
  if(p<0||q<0||p>=A||q>=G) return false; if(L==1) return p==q; if((L&1)&&p==q) return false;
  vector<int> pl(L,-1); pl[0]=p; pl[L-1]=q; auto force=[&](int e,int nb,int at,int own){ if(w[e]!='0'||nb==0||nb==L-1) return;
    if(at==0) pl[nb]=0; else if(at==own-1) pl[nb]=t.sz[nb&1]-1; };
  if(L>2){ force(0,1,p,A); force(L-1,L-2,q,G); }
  int D=(t.sz[0]-1)*(t.sz[1]-1); for(int i=0;i<L;i++) if(t.adj[i].size()==2){ if(pl[i]<0) return true; D+=pl[i]; } return D%2==0; }
// a labelling tested from the definition: both sides filled 0,1,..., every sum 0..n-2 once
inline bool verify(const string&w,int p,int q,const vector<int>&pl){ Tree t(w); if((int)pl.size()!=t.n||pl[0]!=p||pl[t.L-1]!=q) return false;
  vector<char> a[2],s(t.n,0); a[0].assign(t.sz[0],0); a[1].assign(t.sz[1],0);
  for(int v=0;v<t.n;v++){ int S=t.side[v]; if(pl[v]<0||pl[v]>=t.sz[S]||a[S][pl[v]]) return false; a[S][pl[v]]=1; }
  for(int v=0;v<t.n;v++) for(int u:t.adj[v]) if(u>v){ int x=pl[u]+pl[v]; if(x>t.n-2||s[x]) return false; s[x]=1; } return true; }
// search: always make the smallest or the largest sum that is missing (whichever has fewer ways)
struct Search{ Tree t; vector<int> pl; vector<int> at[2]; vector<char> sum; int left=0; long cap=0; u64 rng=88172645463325252ull; bool full=false;
  struct Op{ int v,a,u,b; }; 
  u32 rnd(){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng>>32; }
  bool put(int v,int a,vector<int>&un){ int S=t.side[v]; if(a<0||a>=t.sz[S]||at[S][a]>=0||pl[v]>=0) return false;
    pl[v]=a; at[S][a]=v; un.push_back(v); for(int u:t.adj[v]) if(pl[u]>=0){ int s=a+pl[u]; if(sum[s]) { sum[s]++; for(int k:t.adj[v]) { if(k==u) break; } bad=true; } else sum[s]=1; } return !bad; }
  bool bad=false;
  void undo(vector<int>&un){ while(!un.empty()){ int v=un.back(); un.pop_back(); for(int u:t.adj[v]) if(pl[u]>=0) sum[pl[v]+pl[u]]--; at[t.side[v]][pl[v]]=-1; pl[v]=-1; } bad=false; }
  void ways(int s,vector<Op>&o){ o.clear(); vector<Op> late; for(int a=std::max(0,s-t.sz[1]+1);a<=s&&a<t.sz[0];a++){ int b=s-a,v=at[0][a],u=at[1][b];
      if(v>=0&&u>=0) continue; if(v>=0){ for(int k:t.adj[v]) if(pl[k]<0) o.push_back({k,b,-1,0}); }
      else if(u>=0){ for(int k:t.adj[u]) if(pl[k]<0) o.push_back({k,a,-1,0}); }
      else for(int x=0;x<t.n;x++) if(t.side[x]==0&&pl[x]<0) for(int k:t.adj[x]) if(pl[k]<0) late.push_back({x,a,k,b}); }
    if(!full){ for(int i=(int)o.size()-1;i>0;i--) std::swap(o[i],o[rnd()%(i+1)]); for(int i=(int)late.size()-1;i>0;i--) std::swap(late[i],late[rnd()%(i+1)]); }
    o.insert(o.end(),late.begin(),late.end()); }
  bool go(){ int lo=0,hi=t.n-2; while(lo<=hi&&sum[lo]) lo++; if(lo>hi) return true; while(sum[hi]) hi--;
    if(!full&&--cap<0) return false; vector<Op> o,o2; ways(lo,o); if(o.empty()) return false; if(hi!=lo){ ways(hi,o2); if(o2.empty()) return false; if(o2.size()<o.size()) o.swap(o2); }
    vector<int> un; for(auto&x:o){ bool ok=put(x.v,x.a,un); if(ok&&x.u>=0) ok=put(x.u,x.b,un); if(ok&&go()) return true; undo(un); if(!full&&cap<0) return false; } return false; }
  void init(const string&w){ t=Tree(w); pl.assign(t.n,-1); at[0].assign(t.sz[0],-1); at[1].assign(t.sz[1],-1); sum.assign(2*t.n,0); bad=false; }
  // true: found and tested. With full=true, false means impossible.
  bool find(const string&w,int p,int q,int tries,long c){ for(int k=0;k<(full?1:tries);k++){ init(w); cap=c<<std::min(k/8,8); vector<int> un; if(!put(0,p,un)) return false; if(t.L==1? q!=p : !put(t.L-1,q,un)) return false;
      if(go()){ if(!verify(w,p,q,pl)){ fprintf(stderr,"WRONG LABELLING %s %d %d\n",w.c_str(),p,q); exit(1);} return true; } } return false; } };
