// k = nodes: tournament of stronger properties. usage: t n mode < trees   (mode A | B)
// A: modulus n, any two nodes p,q, any difference f(q)-f(p)=delta.
// B: modulus n+1, node p, spare number = f(p)+-x (sign by p's colour), spare length l, all x,l != 0.
#include <bits/stdc++.h>
using namespace std;
int N,n; mt19937 rng(1);
struct R{ vector<int> ord,par,col; }; // tree rooted at p
R root(const vector<vector<int>>&adj,int p){ R r; vector<pair<int,int>> st={{p,-1}}; vector<int> id(n,-1);
  while(!st.empty()){auto [u,q]=st.back(); st.pop_back(); id[u]=r.ord.size(); r.ord.push_back(u); r.par.push_back(q<0?-1:id[q]); r.col.push_back(q<0?0:!r.col[id[q]]); for(int w:adj[u]) if(w!=q) st.push_back({w,u});} return r; }
// search: f(root)=0, masks on values, lengths used mask preset
long long steps,lim; int f[64]; unsigned allow[64];
bool rec(const R&r,int i,unsigned used,unsigned ulen,int dirflip){
  if(i==n) return true; if(++steps>lim) return false;
  unsigned cand=allow[i]&~used; int off=rng()%N;
  for(int t=0;t<N;t++){int x=(t+off)%N; if(!(cand>>x&1)) continue; int d=(r.col[i]? x-f[r.par[i]] : f[r.par[i]]-x)+N; d%=N; if(ulen>>d&1) continue; f[i]=x; if(rec(r,i+1,used|1u<<x,ulen|1u<<d,dirflip)) return true; if(steps>lim) return false; }
  return false; }
bool find(const R&r,unsigned used0,unsigned ulen0){ // restarts, then exhaustive
  for(lim=2000;;lim*=4){ steps=0; f[0]=0; if(rec(r,1,used0|1u,ulen0|1u,0)) return true; if(steps<=lim) return false; } }
int main(int c,char**v){ n=atoi(v[1]); char mode=v[2][0]; string line; int id=0,bad=0,cells_bad=0; string first; N= mode=='A'? n : n+1;
  while(getline(cin,line)){ istringstream is(line); vector<vector<int>> adj(n); vector<int> pv; int a,i=1; while(is>>a){adj[a].push_back(i); adj[i].push_back(a); i++; pv.push_back(a);} 
    int fails=0; string ex;
    for(int p=0;p<n;p++){ R r=root(adj,p); 
      if(mode=='A'){ for(int q=p+1;q<n;q++){ int qi=find_if(r.ord.begin(),r.ord.end(),[&](int u){return u==q;})-r.ord.begin();
            vector<int> seen(N,-1);
            for(int d=1;d<N;d++){ if(seen[d]>=0) continue; for(int j=0;j<n;j++)allow[j]=(1u<<N)-1; allow[qi]=1u<<d; bool ok=find(r,0,0);
              for(int u=1;u<N;u++) if(__gcd(u,N)==1){ seen[d*u%N]=ok; }
              if(!ok){ fails++; if(ex.empty()) ex="p="+to_string(p)+" q="+to_string(q)+" delta="+to_string(d);} } } }
      else { for(int j=0;j<n;j++)allow[j]=(1u<<N)-1;
          // C: spare length l (root free). D: node p, spare number f(p)+x, some l.  E: node p, spare length l, some x.
          if(mode=='B'){ for(int l=1;l<N;l++) if(!find(r,1u<<1,1u<<l)){ fails++; fprintf(stderr,"T[%s] p=%d r=%d\n",line.c_str(),p,l); if(ex.empty()) ex="p="+to_string(p)+" r="+to_string(l);} }
          if(mode=='C'){ if(p) break; for(int l=1;l<N;l++){ if(!find(r,0,1u<<l)){ fails++; if(ex.empty()) ex="spare length "+to_string(l);} } }
          if(mode=='D'){ for(int x=1;x<N;x++) if(!find(r,1u<<x,0)){ fails++; if(ex.empty()) ex="p="+to_string(p)+" spare number f(p)+"+to_string(x);} }
          if(mode=='E'){ for(int l=1;l<N;l++){ bool ok=false; for(int t=0;t<N-1&&!ok;t++){ int x=(l-1+t)%(N-1)+1; ok=find(r,1u<<x,1u<<l); } if(!ok){ fails++; if(ex.empty()) ex="p="+to_string(p)+" spare length "+to_string(l);} } } } }
    if(fails){ bad++; if(first.empty()) first="tree ["+line+"] "+ex; } id++; }
  printf("mode %c n=%d N=%d trees %d failing %d first %s\n",mode,n,N,id,bad,first.c_str()); fflush(stdout); }
