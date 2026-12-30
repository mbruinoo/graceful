// all.cpp with random order and restarts: a 1 is a labelling found, a 0 means only NOT FOUND (or parity law)
// For every tree and every node v with no leaf next to it (and v not a leaf): 0 on v, which neighbours y can carry n-1 ?
// g++ -O2 -o top top.cpp ; ./top < trees   (each line: n p1 p2 .. p_{n-1}, parent of node i, 0-based)
// Out, one line per (tree, v): n | branch at v (size:shape:1/0) ...
#include <bits/stdc++.h>
using namespace std; int n; vector<int> a[40]; int ord_[40],par_[40],f[40]; typedef unsigned long long u;
string rc(int v,int p){ vector<string> c; for(int w:a[v]) if(w!=p) c.push_back(rc(w,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
int sz(int v,int p){ int s=1; for(int w:a[v]) if(w!=p) s+=sz(w,v); return s; }
mt19937 R(7); long B; bool go(int i,u U,u L){ if(--B<0) return false;  if(i==n) return true; int v=ord_[i],q=f[par_[v]];
  // every unused length must still be drawable is left out: plain search, exact
  bool tie = i>2 && a[v].size()==1 && a[ord_[i-1]].size()==1 && par_[ord_[i-1]]==par_[v]; int lim = tie? f[ord_[i-1]] : n; // equal leaves in decreasing order
  int r0=R()%n; bool rv=R()&1; for(int t=0;t<n;t++){ int x=(rv? r0+n-t : r0+t)%n; if(x>=lim||U>>x&1) continue; int l=abs(x-q); if(L>>l&1) continue; f[v]=x; if(go(i+1,U|1ull<<x,L|1ull<<l)) return true; } return false; }
// longest length first, always one connected tree; random order, restarts
int par2[40]; bool grow(int L,u U,vector<int>&open){ if(L==0) return true; if(--B<0) return false; vector<pair<int,int>> m; // (child, number)
  for(int c:open){ int q=f[par2[c]]; for(int x:{q-L,q+L}) if(x>=0&&x<n&&!(U>>x&1)) m.push_back({c,x}); }
  shuffle(m.begin(),m.end(),R); stable_sort(m.begin(),m.end(),[&](auto&p,auto&q){return (a[p.first].size()>1)>(a[q.first].size()>1);}); if(R()%3==0) shuffle(m.begin(),m.end(),R);
  for(auto [c,x]:m){ f[c]=x; vector<int> o; for(int d:open) if(d!=c) o.push_back(d); for(int w:a[c]) if(w!=par2[c]){ par2[w]=c; o.push_back(w);} if(grow(L-1,U|1ull<<x,o)) return true; } return false; }
bool ok(int v,int y){ set<int> A,D; for(int i=0;i<n;i++){ A.insert(f[i]); for(int w:a[i]) D.insert(abs(f[i]-f[w])); } return (int)A.size()==n&&(int)D.size()==n-1&&*A.begin()==0&&*A.rbegin()==n-1&&f[v]==0&&f[y]==n-1; }
bool can(int v,int y){ if(n%2==0 && a[v].size()%2==0 && a[y].size()%2==0){ int e=0; for(int i=0;i<n;i++) e+=a[i].size()%2==0; if(e==2) return false; }
  for(int t=0;t<3000;t++){ B=300+t*3; f[v]=0; f[y]=n-1; vector<int> o; for(int w:a[v]) if(w!=y){par2[w]=v;o.push_back(w);} for(int w:a[y]) if(w!=v){par2[w]=y;o.push_back(w);} if(grow(n-2,1ull|1ull<<(n-1),o)){ if(!ok(v,y)) abort(); return true; } } return false; }
int main(){ string line; while(getline(cin,line)){  stringstream s(line); s>>n; for(int i=0;i<n;i++) a[i].clear(); for(int i=1,p;i<n;i++){ s>>p; a[i].push_back(p); a[p].push_back(i);} 
  set<string> seen; for(int v=0;v<n;v++){  bool ok=true; if(!ok||!seen.insert(rc(v,-1)).second) continue;
   map<string,int> done; static map<string,int> memo;  vector<tuple<int,string,int>> r; if(a[v].size()<2) continue; for(int y:a[v]){ if(a[y].size()<2) continue; string c=rc(y,v); if(!done.count(c)) { string k1=rc(v,y),k2=rc(y,v); string k=k1<k2?k1+k2:k2+k1; auto it=memo.find(k); if(it==memo.end()) it=memo.emplace(k,can(v,y)).first, printf("%s %s %d\n",k1.c_str(),k2.c_str(),it->second), fflush(stdout); done[c]=it->second; } r.push_back({-sz(y,v),c,done[c]}); } sort(r.begin(),r.end());
    } } }
