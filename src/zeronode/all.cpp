// For every tree and every node v with no leaf next to it (and v not a leaf): 0 on v, which neighbours y can carry n-1 ?
// g++ -O2 -o top top.cpp ; ./top < trees   (each line: n p1 p2 .. p_{n-1}, parent of node i, 0-based)
// Out, one line per (tree, v): n | branch at v (size:shape:1/0) ...
#include <bits/stdc++.h>
using namespace std; int n; vector<int> a[40]; int ord_[40],par_[40],f[40]; typedef unsigned long long u;
string rc(int v,int p){ vector<string> c; for(int w:a[v]) if(w!=p) c.push_back(rc(w,v)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
int sz(int v,int p){ int s=1; for(int w:a[v]) if(w!=p) s+=sz(w,v); return s; }
bool go(int i,u U,u L){ if(i==n) return true; int v=ord_[i],q=f[par_[v]];
  // every unused length must still be drawable is left out: plain search, exact
  bool tie = i>2 && a[v].size()==1 && a[ord_[i-1]].size()==1 && par_[ord_[i-1]]==par_[v]; int lim = tie? f[ord_[i-1]] : n; // equal leaves in decreasing order
  for(int x=lim-1;x>=0;x--){ if(U>>x&1) continue; int l=abs(x-q); if(L>>l&1) continue; f[v]=x; if(go(i+1,U|1ull<<x,L|1ull<<l)) return true; } return false; }
bool can(int v,int y){ if(n%2==0 && a[v].size()%2==0 && a[y].size()%2==0){ int e=0; for(int i=0;i<n;i++) e+=a[i].size()%2==0; if(e==2) return false; } // parity law, proved
 // order: v, y, then greedily biggest-degree first (children after parents), leaves last by parent
  int k=0; vector<char> in(n,0); ord_[k++]=v; par_[v]=-1; in[v]=1; ord_[k++]=y; par_[y]=v; in[y]=1; f[v]=0; f[y]=n-1;
  for(;;){ int b=-1,bp=-1; for(int i=0;i<k;i++) for(int w:a[ord_[i]]) if(!in[w]&&a[w].size()>1&&(b<0||a[w].size()>a[b].size())) b=w,bp=ord_[i]; if(b<0) break; ord_[k++]=b; par_[b]=bp; in[b]=1; }
  int m=k; vector<int> q(ord_,ord_+m); stable_sort(q.begin(),q.end(),[&](int s,int t){return a[s].size()>a[t].size();}); for(int s:q) for(int w:a[s]) if(!in[w]){ord_[k++]=w;par_[w]=s;in[w]=1;}
  return go(2,1ull|1ull<<(n-1),1ull|1ull<<(n-1)); }
int main(){ string line; while(getline(cin,line)){  stringstream s(line); s>>n; for(int i=0;i<n;i++) a[i].clear(); for(int i=1,p;i<n;i++){ s>>p; a[i].push_back(p); a[p].push_back(i);} 
  set<string> seen; for(int v=0;v<n;v++){  bool ok=true; if(!ok||!seen.insert(rc(v,-1)).second) continue;
   map<string,int> done; static map<string,int> memo;  vector<tuple<int,string,int>> r; for(int y:a[v]){ string c=rc(y,v); if(!done.count(c)) { string k1=rc(v,y),k2=rc(y,v); string k=k1<k2?k1+k2:k2+k1; auto it=memo.find(k); if(it==memo.end()) it=memo.emplace(k,can(v,y)).first; done[c]=it->second; } r.push_back({-sz(y,v),c,done[c]}); } sort(r.begin(),r.end());
   printf("%d",n); for(auto&[z,c,o]:r) printf(" %d:%s:%d",-z,c.c_str(),o); puts(""); } } }
