// all jump multisets {rho(x)-x} of permutations of [1,D]; prints one per line as sorted values
#include <bits/stdc++.h>
using namespace std;
int D; int cnt[64]; bool used[32]; int OFF;
set<vector<int8_t>> *S;
vector<vector<int8_t>> out;
unordered_set<string> seen;
void dfs(int x){
  if(x>D){ string k; for(int i=0;i<2*D+1;i++) k.push_back((char)cnt[i]); if(seen.insert(k).second){} return; }
  for(int y=1;y<=D;y++) if(!used[y]){ used[y]=1; cnt[y-x+OFF]++; dfs(x+1); cnt[y-x+OFF]--; used[y]=0; }
}
int main(int argc,char**argv){
  D=atoi(argv[1]); OFF=D;
  dfs(1);
  for(auto&k:seen){ bool first=1; for(int i=0;i<2*D+1;i++) for(int c=0;c<k[i];c++){ if(!first) putchar(' '); printf("%d",i-OFF); first=0;} putchar('\n'); }
  fprintf(stderr,"D=%d distinct=%zu\n",D,seen.size());
}
