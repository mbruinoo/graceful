// Referee on reader B, Statement T: own definitions, written from the text of lobster_anyletters_26dec.md (no code shared with the other three programs)
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <map>
#include <array>
#include <set>
#include <functional>
#include <algorithm>
using namespace std; typedef string S;
struct G { vector<int> side, deg, sp; vector<vector<int>> nb; int c[2]={0,0}; int m;           // the tree of a word, first spine node on side 0
  int nw(int s){ side.push_back(s); deg.push_back(0); nb.push_back({}); c[s]++; return side.size()-1; }
  void e(int a,int b){ nb[a].push_back(b); nb[b].push_back(a); deg[a]++; deg[b]++; }
  G(const S&w){ m=w.size(); for(int i=0;i<m;i++){ int v=nw(i&1); if(i) e(sp.back(),v); sp.push_back(v); if(w[i]>'0'){ int u=nw(1-(i&1)); e(v,u); if(w[i]=='2') e(u,nw(i&1)); } } }
  int n()const{ return side.size(); } int es()const{ return (m-1)&1; } };
inline int nodes(const S&w){ int n=0; for(char x:w) n+=x-'0'+1; return n; }
inline bool K(const S&w){ return w.find("000")==S::npos; }
inline bool inT(int p,int q){ return min(p,q)<=4 && !(min(p,q)==0 && max(p,q)<=4); }
// section 2: known places = the two ends and what they force; returns 1 excluded, 0 not, -1 if two forced places disagree
inline int excl(const G&t,int p,int q){ int n=t.n(); vector<int> k(n,-1); bool clash=false; auto put=[&](int v,int x){ if(k[v]>=0&&k[v]!=x) clash=true; k[v]=x; };
  int E[2]={t.sp[0],t.sp.back()}, at[2]={p,q}; put(E[0],p); put(E[1],q);
  for(int z=0;z<2;z++){ int v=E[z]; if(t.deg[v]!=1) continue; int u=t.nb[v][0]; for(int top=0;top<2;top++){ auto pl=[&](int y,int d){ return top? t.c[t.side[y]]-1-d : d; }; if(at[z]!=pl(v,0)) continue; put(u,pl(u,0)); if(t.deg[u]==2){ int o=t.nb[u][0]==v?t.nb[u][1]:t.nb[u][0]; put(o,pl(o,1)); } } }
  if(clash) return -1; long tot=0;
  for(int s=0;s<2;s++){ bool a2=true,a1=true; long s2=0,s1=0; for(int v=0;v<n;v++) if(t.side[v]==s){ if(t.deg[v]==2){ if(k[v]<0) a2=false; else s2+=k[v]; } else { if(k[v]<0) a1=false; else s1+=k[v]; } }
    if(a2) tot+=s2; else if(a1) tot+=(long)t.c[s]*(t.c[s]-1)/2-s1; else return 0; }
  return (tot-(long)(t.c[0]-1)*(t.c[1]-1))&1; }
inline void words(int N,function<void(const S&)> f){ S w; function<void(int)> r=[&](int left){ if(!left){ f(w); return; } for(int l=0;l<3&&l<left;l++){ if(!l&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0') continue; w+=char('0'+l); r(left-l-1); w.pop_back(); } }; r(N); }
// complete search for an alpha-labelling with the ends on (p,q); sums 0,1,2,... in turn; every find tested.  1 found, 0 impossible, -1 given up
struct Solve { const G&t; int n; vector<pair<int,int>> ed; vector<int> f; vector<char> us; unsigned oc[2]={0,0}; long st=0,cap;
  Solve(const G&g,long c):t(g),n(g.n()),f(n,-1),cap(c){ for(int v=0;v<n;v++) for(int u:t.nb[v]) if(v<u) ed.push_back({v,u}); us.assign(ed.size(),0); }
  bool put(int v,int x){ int s=t.side[v]; if(x<0||x>=t.c[s]||(oc[s]>>x&1)) return false; f[v]=x; oc[s]|=1u<<x; return true; } void off(int v){ oc[t.side[v]]&=~(1u<<f[v]); f[v]=-1; }
  int go(int s){ if(s==n-1) return 1; if(++st>cap) return -1; int full=-1; for(size_t i=0;i<ed.size();i++) if(!us[i]&&f[ed[i].first]>=0&&f[ed[i].second]>=0){ int z=f[ed[i].first]+f[ed[i].second]; if(z<s) return 0; if(z==s){ if(full>=0) return 0; full=i; } }
    if(full>=0){ us[full]=1; int r=go(s+1); us[full]=0; return r; }
    for(size_t i=0;i<ed.size();i++) if(!us[i]){ auto [a,b]=ed[i]; bool A=f[a]>=0,B=f[b]>=0; if(A&&B) continue; us[i]=1; int r=0;
      if(A||B){ int o=A?b:a; if(put(o,s-f[A?a:b])){ r=go(s+1); if(r==1) return 1; off(o); } }
      else for(int x=0;x<=s&&r==0;x++) if(put(a,x)){ if(put(b,s-x)){ r=go(s+1); if(r==1) return 1; off(b); } off(a); }
      us[i]=0; if(r) return r; } return 0; }
  int run(int p,int q){ int a=t.sp[0],b=t.sp.back(); if(a==b){ if(p!=q||!put(a,p)) return 0; } else { if(!put(a,p)) return 0; if(!put(b,q)) return 0; } int r=go(0); if(r==1){ set<int> z; for(auto&e:ed) z.insert(f[e.first]+f[e.second]); set<pair<int,int>> y; for(int v=0;v<n;v++) y.insert({t.side[v],f[v]});
      if((int)z.size()!=n-1||(int)y.size()!=n||(n>1&&(*z.begin()!=0||*z.rbegin()!=n-2))||f[a]!=p||f[b]!=q){ puts("BAD LABELLING"); exit(1); } } return r; } };
