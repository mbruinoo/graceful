// Enumerate all top blocks at offset m for legs (b, l1, l2, ...): leg 0 is the long leg A.
// Usage: enum2 m cap b l1 l2 ...   prints "A: ranks | (ranks) (ranks) ..." (rank = label - m), then the count.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m,N,K; long long cap,cnt=0; vector<int> tgt,cur,tip; vector<vector<int>> lab; vector<char> used;
void go(int L){
  if(L==m){ for(int i=0;i<K;i++) if(cur[i]!=tgt[i]) return; cnt++;
    if(cnt<=cap){ printf("A:"); for(int x:lab[0]) printf(" %d",x-m); printf(" |");
      for(int i=1;i<K;i++){ printf(" ("); for(size_t t=0;t<lab[i].size();t++) printf(t?" %d":"%d",lab[i][t]-m); printf(")"); } printf("\n"); } return; }
  if(!used[L]){ int lastT=-1;
    for(int i=0;i<K;i++) if(cur[i]==0 && (i==0 || tgt[i]!=lastT)){ if(i>0) lastT=tgt[i];
      used[L]=1;cur[i]=1;tip[i]=L;lab[i].push_back(L); go(L-1); lab[i].pop_back();cur[i]=0;used[L]=0; } }
  for(int i=0;i<K;i++) if(cur[i]>0&&cur[i]<tgt[i]) for(int s=-1;s<=1;s+=2){
    int y=tip[i]+s*L; if(y<m+1||y>m+N||used[y]) continue;
    int old=tip[i]; used[y]=1;tip[i]=y;cur[i]++;lab[i].push_back(y); go(L-1);
    lab[i].pop_back();cur[i]--;tip[i]=old;used[y]=0; }
}
int main(int c,char**v){ m=atoi(v[1]); cap=atoll(v[2]); for(int i=3;i<c;i++){tgt.push_back(atoi(v[i])); N+=tgt.back();}
  K=tgt.size(); cur.assign(K,0);tip.assign(K,0);lab.assign(K,{});used.assign(m+N+2,0);
  go(m+N); printf("count %lld\n",cnt); }
