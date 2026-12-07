// Enumerate all top blocks of legs (2^j, b) at offset m; print each block (long leg first) up to a cap.
// Usage: enum m j b [cap]   -> prints blocks "A: x1 x2 ... | (p q) (p q) ..." in RANKS (label - m), then count.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m,N,K,j,b; long long cap=20, cnt=0; vector<int> tgt,cur,tip; vector<vector<int>> lab; vector<char> used;
void go(int L){
  if(L==m){ for(int i=0;i<K;i++) if(cur[i]!=tgt[i]) return; cnt++;
    if(cnt<=cap){ printf("A:"); for(int x:lab[0]) printf(" %d",x-m); printf(" |");
      for(int i=1;i<K;i++) printf(" (%d %d)",lab[i][0]-m,lab[i][1]-m); printf("\n"); } return; }
  if(!used[L]){ // open
    // leg 0 = long; legs 1..j short, interchangeable: open lowest unopened short
    if(cur[0]==0){ used[L]=1;cur[0]=1;tip[0]=L;lab[0].push_back(L); go(L-1); lab[0].pop_back();cur[0]=0;used[L]=0; }
    for(int i=1;i<K;i++) if(cur[i]==0){ used[L]=1;cur[i]=1;tip[i]=L;lab[i].push_back(L); go(L-1); lab[i].pop_back();cur[i]=0;used[L]=0; break; }
  }
  for(int i=0;i<K;i++) if(cur[i]>0&&cur[i]<tgt[i]) for(int s=-1;s<=1;s+=2){
    int y=tip[i]+s*L; if(y<m+1||y>m+N||used[y]) continue;
    int old=tip[i]; used[y]=1;tip[i]=y;cur[i]++;lab[i].push_back(y); go(L-1);
    lab[i].pop_back();cur[i]--;tip[i]=old;used[y]=0; }
}
int main(int c,char**v){ m=atoi(v[1]); j=atoi(v[2]); b=atoi(v[3]); if(c>4) cap=atoll(v[4]);
  tgt.push_back(b); for(int i=0;i<j;i++) tgt.push_back(2); K=j+1; N=b+2*j;
  cur.assign(K,0);tip.assign(K,0);lab.assign(K,{});used.assign(m+N+2,0);
  go(m+N); printf("count %lld (blocks up to permutation of short legs)\n",cnt); }
