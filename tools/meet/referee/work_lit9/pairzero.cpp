// two arms at the root v, given as words (digit = number of leaves on that spine node): search for an alpha line with v on slot 0.
// usage: pairzero SECONDS WORD [WORD ...]; prints YES and the slots (v first, then node by node), NO (exhaustive) or UNDECIDED
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; mt19937 rng(1);
int n; vector<V> adj; V col, lab, at; long nodes, lim; int s0; // low colour gets 0..s0-1
bool rec(int d){ if(d==0) return true; if(++nodes>lim) return false;
  // options: edge of length d between low i and high i+d
  vector<array<int,4>> op;
  for(int i=max(0,s0-d);i<s0&&i+d<n;i++){ int j=i+d; int a=at[i],b=at[j];
    if(a>=0&&b>=0){ if(find(adj[a].begin(),adj[a].end(),b)!=adj[a].end()) op.push_back({i,j,a,b}); }
    else if(a>=0){ set<pair<int,int>> seen; for(int w:adj[a]) if(lab[w]<0&&seen.insert({(int)adj[w].size(),(int)adj[w].size()==1?0:w}).second) op.push_back({i,j,a,w}); }
    else if(b>=0){ set<pair<int,int>> seen; for(int w:adj[b]) if(lab[w]<0&&seen.insert({(int)adj[w].size(),(int)adj[w].size()==1?0:w}).second) op.push_back({i,j,w,b}); }
    else { for(int a2=0;a2<n;a2++) if(col[a2]==0&&lab[a2]<0) for(int w:adj[a2]) if(lab[w]<0) op.push_back({i,j,a2,w}); }
  }
  shuffle(op.begin(),op.end(),rng); stable_sort(op.begin(),op.end(),[&](auto&x,auto&y){ auto f=[&](auto&z){return (at[z[0]]>=0)+(at[z[1]]>=0);}; return f(x)>f(y);});
  for(auto&o:op){ int pa=at[o[0]],pb=at[o[1]]; at[o[0]]=o[2];at[o[1]]=o[3]; int la=lab[o[2]],lb=lab[o[3]]; lab[o[2]]=o[0];lab[o[3]]=o[1];
    if(rec(d-1)) return true; at[o[0]]=pa;at[o[1]]=pb;lab[o[2]]=la;lab[o[3]]=lb; if(nodes>lim) return false; }
  return false; }
int main(int c,char**v){ double T=atof(v[1]); adj.assign(1,{}); auto add=[&](int p){adj.push_back({p});adj[p].push_back(adj.size()-1);return (int)adj.size()-1;};
  for(int k=2;k<c;k++){int p=0; for(char*q=v[k];*q;q++){ p=add(p); for(int l=0;l<*q-'0';l++) add(p);} }
  n=adj.size(); col.assign(n,-1); auto t0=time(0); 
  bool exh=true; long tot=0; lim=20000;
  vector<bool> done(2,false);
  while(time(0)-t0<T){ for(int side=0;side<2;side++){ if(done[side]) continue; fill(col.begin(),col.end(),-1); col[0]=side; V st={0}; while(st.size()){int x=st.back();st.pop_back();for(int w:adj[x])if(col[w]<0){col[w]=1-col[x];st.push_back(w);}}
    s0=count(col.begin(),col.end(),0); lab.assign(n,-1);at.assign(n,-1);nodes=0; if(side==1) {done[1]=true;continue;} lab[0]=0; at[0]=0; bool ok=rec(n-1); tot+=nodes;
    if(ok){ // check
      set<int> D,L; bool lowhigh=true; for(int x=0;x<n;x++){L.insert(lab[x]); if((lab[x]<s0)!=(col[x]==0)) lowhigh=false; for(int w:adj[x]) D.insert(abs(lab[x]-lab[w]));}
      printf("YES n=%d ok=%d :",n,(int)(D.size()==n-1&&L.size()==n&&lowhigh)); for(int x=0;x<n;x++) printf(" %d",lab[x]); puts(""); return 0; }
    if(nodes<=lim) done[side]=true; }
    if(done[0]&&done[1]){printf("NO n=%d (exhaustive)\n",n);return 0;} lim=min(lim*2,2000000000L); }
  printf("UNDECIDED n=%d\n",n); }
