// chain.cpp: exact search for a build chain following a FIXED vertex order.
// stdin lines: m p1 .. p_{m-1}  (vertex i>=1 has parent p_i < i in the order; p_1 = 0)
// argv: mode (1 = L only, 2 = L and D on consecutive pairs), node cap, optional "p" to print chain
// out per line: 0 exhausted no chain, 1 chain found, 2 node cap hit; with p, the line after each step follows.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int m, mode; long long cap, nodes; int par[64]; bool printc;
vector<vector<int>> path_;
unordered_set<string> dead;
bool graceful(const vector<int>& line){
  int k=line.size(); int pos[64];
  for(int i=0;i<k;i++) pos[line[i]]=i;
  u64 seen=0;
  for(int v=1;v<k;v++){ int d=abs(pos[v]-pos[par[v]]); if(seen>>d&1) return false; seen|=1ULL<<d; }
  return true;
}
int dfs(int k, vector<int>& line){
  if(k==m) return 1;
  if(++nodes>cap) return 2;
  string key(line.begin(),line.end()); for(auto&c:key) c+=1;
  if(dead.count(key)) return 0;
  bool capped=false;
  int sz=line.size();
  for(int g=0; g<=sz; g++){
    vector<int> nl=line; nl.insert(nl.begin()+g,k);
    if(!graceful(nl)) continue;
    path_.push_back(nl);
    int r=dfs(k+1,nl);
    if(r==1) return 1;
    path_.pop_back();
    if(r==2) capped=true;
  }
  if(mode==2 && k+1<m && par[k+1]<k){
    for(int g1=0; g1<=sz; g1++) for(int g2=g1; g2<=sz; g2++){
      for(int o=0;o<2;o++){
        if(g1!=g2 && o==1) break;
        vector<int> nl; 
        for(int i=0;i<=sz;i++){
          if(i==g1 && i==g2){ if(o==0){nl.push_back(k);nl.push_back(k+1);} else {nl.push_back(k+1);nl.push_back(k);} }
          else if(i==g1) nl.push_back(k); else if(i==g2) nl.push_back(k+1);
          if(i<sz) nl.push_back(line[i]);
        }
        if(!graceful(nl)) continue;
        path_.push_back(nl);
        int r=dfs(k+2,nl);
        if(r==1) return 1;
        path_.pop_back();
        if(r==2) capped=true;
      }
    }
  }
  if(!capped) dead.insert(key);
  return capped?2:0;
}
int main(int argc,char**argv){
  mode=atoi(argv[1]); cap=atoll(argv[2]); printc=argc>3;
  while(scanf("%d",&m)==1){
    par[0]=-1; for(int i=1;i<m;i++) scanf("%d",&par[i]);
    dead.clear(); nodes=0; path_.clear();
    vector<int> line={0,1};
    int r=dfs(2,line);
    printf("%d\n",r);
    if(printc && r==1){ for(auto&l:path_){ for(int x:l) printf("%d ",x); printf("\n"); } printf("END\n"); }
    fflush(stdout);
  }
}
