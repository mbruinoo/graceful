// decide whether a multiset of integers is a jump multiset: reads lines "v1 v2 ...", prints YES/NO per line
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> vals; vector<int> cnt; bool used[64];
long long nodes; long long LIM=200000000;
bool dfs(int x,int remaining){
  if(x>n) return true;
  if(++nodes>LIM) return false;
  // choose position x, try each distinct jump
  for(size_t k=0;k<vals.size();k++){
    if(!cnt[k]) continue; int t=x+vals[k];
    if(t<1||t>n||used[t]) continue;
    // simple prune: remaining positive/negative feasibility omitted
    used[t]=1;cnt[k]--;
    if(dfs(x+1,remaining-1)) {used[t]=0;cnt[k]++;return true;}
    used[t]=0;cnt[k]++;
  }
  return false;
}
int main(){
  string line;
  while(getline(cin,line)){
    istringstream is(line); vector<int> v; int a; while(is>>a) v.push_back(a);
    n=v.size(); map<int,int> m; for(int x:v) m[x]++;
    vals.clear();cnt.clear(); for(auto&p:m){vals.push_back(p.first);cnt.push_back(p.second);}
    memset(used,0,sizeof used); nodes=0;
    bool r=dfs(1,n);
    puts(r?"YES":(nodes>LIM?"TIMEOUT":"NO"));
  }
}
