// Referee BA: brute-force existence of a top block at offset m made of a leaves (0-x)
// and b legs 0-f-s, from the definition: labels exactly m+1..m+N, lengths exactly
// m+1..m+N (N=a+2b), lengths strictly decreasing outward (|f-s| < f).
// Search: choose the set S of second labels (subset of size b), then for each s in S
// a difference d in S (bijection, since lengths = labels forces the multiset of
// differences to be S -- re-checked independently on the found block) and f = s+d or s-d.
// To avoid relying on (*) for the nonexistence direction, a second mode (FULL) searches
// over all ways to pick b disjoint (f,s) pairs directly.
#include <bits/stdc++.h>
using namespace std;
int NCAP; int m,a,b,N,lo,hi; vector<int> S; vector<char> isS, used, dused; vector<pair<int,int>> legs;
bool verify(){
  vector<int> lab, len; vector<char> leg(hi+2,0);
  for(auto [f,s]:legs){lab.push_back(f);lab.push_back(s);len.push_back(f);len.push_back(abs(f-s));leg[f]=leg[s]=1; if(!(abs(f-s)<f)) return false;}
  int leaves=0; for(int x=lo;x<=hi;x++) if(!leg[x]){lab.push_back(x);len.push_back(x);leaves++;}
  if(leaves!=a) return false;
  sort(lab.begin(),lab.end()); sort(len.begin(),len.end());
  for(int i=0;i<N;i++) if(lab[i]!=lo+i||len[i]!=lo+i) return false;
  return true;
}
bool dfs(int k){
  if(k==b) return verify();
  int s=S[k];
  for(int t=0;t<b;t++) if(!dused[t]){ int d=S[t];
    for(int sg=0;sg<2;sg++){ int f= sg? s-d : s+d;
      if(f<lo||f>hi||isS[f]||used[f]) continue; if(!(d<f)) continue;
      used[f]=1; dused[t]=1; legs.push_back({f,s});
      if(dfs(k+1)) return true;
      legs.pop_back(); used[f]=0; dused[t]=0; }
  }
  return false;
}
bool subsets(int start,int need){
  if(need==0){ return dfs(0);} 
  for(int x=start; x<=hi-need+1; x++){ S.push_back(x); isS[x]=1; if(subsets(x+1,need-1)) return true; S.pop_back(); isS[x]=0; }
  return false;
}
// FULL mode: no use of (*). Pick legs as unordered disjoint pairs (f,s) of labels with all
// lengths distinct and in range; the leaves are the rest. Prune: lengths distinct.
vector<char> lused, lenused;
bool full(int k,int minx){
  if(k==b) return verify();
  // choose the smallest still-free label >= minx to be in a leg? order legs by min label.
  for(int x=minx;x<=hi;x++) if(!lused[x]){
    lused[x]=1;
    for(int y=lo;y<=hi;y++) if(!lused[y] && y>x){
      // pair {x,y}: either f=x,s=y or f=y,s=x
      for(int o=0;o<2;o++){ int f=o?y:x, s=o?x:y; int d=abs(f-s); if(!(d<f)) continue;
        // lengths f and d must be distinct and unused; f in range; d must be >= lo
        if(d<lo) continue; if(f==d) continue; if(lenused[f]||lenused[d]) continue;
        lenused[f]=lenused[d]=1; lused[y]=1; legs.push_back({f,s});
        if(full(k+1,x+1)) return true;
        legs.pop_back(); lused[y]=0; lenused[f]=lenused[d]=0; }
    }
    lused[x]=0;
  }
  return false;
}
int main(int argc,char**argv){
  int M=atoi(argv[1]); int mode = argc>2? atoi(argv[2]):0; NCAP = argc>3? atoi(argv[3]):18; int dis=0, tot=0;
  for(m=1;m<=M;m++) for(b=1;b<=2*m+3;b++) for(a=0;a<=m+2;a++){
    N=a+2*b; lo=m+1; hi=m+N; if(mode==1 && N>NCAP) continue;
    isS.assign(hi+2,0); used.assign(hi+2,0); dused.assign(b,0); S.clear(); legs.clear();
    lused.assign(hi+2,0); lenused.assign(hi+2,0);
    bool ex = mode? full(0,lo) : subsets(lo,b);
    bool pred = (b%2)? (2*a+b>=2*m+1) : (2*a+b>=2*m+2);
    tot++; if(ex!=pred){dis++; printf("DISAGREE m=%d a=%d b=%d exists=%d\n",m,a,b,ex);} 
  }
  printf("mode %d: cases %d, disagreements %d\n",mode,tot,dis);
}
