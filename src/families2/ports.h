// Port test (see WRITEUP.md section 1). line: vertex ids by slot; par: parent id or -1 (tree rooted anywhere);
// a gap g (0..m) is an H-port if its shadow is exactly the k longest brackets and a leaf on H at gap g gets length m-k.
#include <bits/stdc++.h>
using namespace std;
struct Line { vector<int> v; };
static bool gracefulL(const vector<int>& line, const vector<int>& par){
  int m=line.size(); vector<int> pos(par.size(),-1); for(int i=0;i<m;i++) pos[line[i]]=i;
  vector<char> s(m,0); int c=0;
  for(int i=0;i<m;i++){ int v=line[i]; int p=par[v]; if(p<0||pos[p]<0) continue; int d=abs(pos[p]-i); if(d<1||d>=m||s[d]) return false; s[d]=1; c++; }
  return c==m-1; }
// is gap g a port for hub at slot h
static bool isPort(const vector<int>& line, const vector<int>& par, int g, int h){
  int m=line.size(); vector<int> pos(par.size(),-1); for(int i=0;i<m;i++) pos[line[i]]=i;
  int k=0, mn=m; for(int i=0;i<m;i++){ int p=par[line[i]]; if(p<0||pos[p]<0) continue; int lo=min(i,pos[p]), hi=max(i,pos[p]); if(lo<g && g<=hi){ k++; mn=min(mn,hi-lo);} }
  if(k>0 && mn!=m-k) return false; // shadow = k longest iff its minimum is m-k (lengths distinct)
  int e = g<=h ? h+1-g : g-h; return e==m-k; }
