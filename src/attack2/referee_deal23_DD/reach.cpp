// own exact reach: vector v reached iff exists base (b0, shifts) with b0<=min v and an arrangement of v on the hubs
// such that extras (v_i-b0) copies of shift_i form a jump multiset.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int D; int cnt[200]; const int OFF=100; u64 zob[200][64]; u64 zm[64];
unordered_set<u64> failed; long long nodes; long long CAP=20000000;
bool capped;
bool dfs(int x, u64 used){
  if(x>D) return true;
  if(++nodes>CAP){capped=true;return false;}
  u64 key=0; for(int i=0;i<2*D+1;i++) key^=zob[i][cnt[i]]; key^=zm[0]*used+ (u64)used*0x9E3779B97F4A7C15ULL;
  if(failed.count(key)) return false;
  // try jumps, largest |j| first
  for(int a=D-1;a>=0;a--) for(int sg=0;sg<2;sg++){
    int j= sg? -a: a; if(sg&&a==0) continue;
    int y=x+j; if(y<1||y>D||((used>>y)&1ULL)) continue; if(cnt[j+OFF]==0) continue;
    cnt[j+OFF]--; if(dfs(x+1,used|(1ULL<<y))) {cnt[j+OFF]++; return true;} cnt[j+OFF]++;
    if(capped) return false;
  }
  failed.insert(key); return false;
}
unordered_map<string,int> cache; int unknown=0;
bool isjump(vector<int>&ex_shifts){ // multiset of D shifts
  sort(ex_shifts.begin(),ex_shifts.end());
  string k; for(int s:ex_shifts){k+=to_string(s);k+=',';}
  auto it=cache.find(k); if(it!=cache.end()) return it->second==1;
  D=ex_shifts.size();
  long long sum=0; for(int s:ex_shifts) sum+=s;
  int res=0;
  if(sum==0 && D<=60){
    bool ok=true; for(int s:ex_shifts) if(abs(s)>D-1) ok=false;
    if(ok){
      memset(cnt,0,sizeof cnt); for(int s:ex_shifts) cnt[s+OFF]++;
      failed.clear(); nodes=0; capped=false;
      bool r=dfs(1,0); if(capped){unknown++; res=-1;} else res=r?1:0;
    }
  }
  cache[k]=res; return res==1;
}
int main(){
  mt19937_64 rng(5); for(int i=0;i<200;i++) for(int c=0;c<64;c++) zob[i][c]=rng(); for(int c=0;c<64;c++) zm[c]=rng();
  int B; cin>>B; vector<int> b0(B); vector<vector<int>> sh(B);
  for(int b=0;b<B;b++){int n; cin>>b0[b]>>n; sh[b].resize(n); for(auto&x:sh[b]) cin>>x;}
  int J=sh[0].size(); string line; getline(cin,line);
  while(getline(cin,line)){
    if(line.empty()) continue; istringstream is(line); vector<int> v; int x; while(is>>x) v.push_back(x);
    sort(v.begin(),v.end()); int mn=v[0];
    bool reach=false, sumc=false;
    for(int b=0;b<B&&!reach;b++){
      if(b0[b]>mn) continue;
      vector<int> w=v; // distinct permutations of sizes onto shifts
      do{
        long long s=0; for(int i=0;i<J;i++) s+= (long long)sh[b][i]*(w[i]-b0[b]);
        if(s!=0) continue;
        sumc=true;
        vector<int> ex; for(int i=0;i<J;i++) for(int t=0;t<w[i]-b0[b];t++) ex.push_back(sh[b][i]);
        if(isjump(ex)){reach=true;break;}
      } while(next_permutation(w.begin(),w.end()));
    }
    // sumc may be partially computed if reach found early; recompute fully for sumc
    if(reach) sumc=true;
    for(int i=0;i<J;i++) printf("%d ",v[i]); printf("| reach %d sum %d\n",reach,sumc);
  }
  fprintf(stderr,"unknown(jump decisions capped)=%d\n",unknown);
}
