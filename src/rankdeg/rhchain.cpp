// Swing chains.  For every sorted c, every sorted unit transfer (i,j) (cover or all), every realisation t of c:
// least number L of swings  i -> p1 -> p2 -> ... -> j  (each swing moves one unit of degree from the current
// token vertex p to another vertex q, re-laying one rod up and one rod down) turning t into a realisation of b.
// Intermediate degree sequences c - e_i + e_p need not be sorted.  Prints histograms of
//   Lmin(c,i,j) = min over t,   Lmax(c,i,j) = max over t (from EVERY realisation).
//   ./rhchain M [cap] [coveronly]
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V;
map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
int CAP;
int chainlen(const V& t0,int i,int j){
  // BFS over (t,p)
  map<pair<V,int>,int> dist; deque<pair<V,int>> q;
  dist[{t0,i}]=0; q.push_back({t0,i});
  while(!q.empty()){
    auto [t,p]=q.front(); q.pop_front(); int dd=dist[{t,p}];
    if(p==j && dd>0) return dd;
    if(dd>=CAP) continue;
    for(int w=0;w<M;w++){ if(w==p) continue; int e=abs(p-w); if(t[e]!=min(p,w)+1) continue; // removable {p,w}
      for(int qv=0;qv<M;qv++){ if(qv==p||qv==w) continue; int d=abs(qv-w); if(d==e) continue; if(t[d]!=min(qv,w)) continue;
        V u=t; u[e]--; u[d]++; pair<V,int> s={u,qv}; if(!dist.count(s)){dist[s]=dd+1; if(qv==j) return dd+1; q.push_back(s);} } }
  }
  return 99;
}
int main(int argc,char**argv){
  M=atoi(argv[1]); CAP=argc>2?atoi(argv[2]):6; int coveronly=argc>3?atoi(argv[3]):1;
  V t(M,0); rec(t,1);
  map<int,long> hmin,hmax; vector<string> worst;
  int wmax=0;
  for(auto&[c,Tc]:R) for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){
    V b=c; b[i]--; b[j]++; if(b[i]<0||!srt(b)) continue;
    bool cover=(j==i+1)||c[i]==c[j]+2; if(coveronly&&!cover) continue;
    int mn=99,mx=0; for(auto&tt:Tc){int L=chainlen(tt,i,j); mn=min(mn,L); mx=max(mx,L);}
    hmin[mn]++; hmax[mx]++;
    if(mn>=2 && worst.size()<8){ string s="c="; for(int x:c) s+=to_string(x); s+=" i="+to_string(i)+" j="+to_string(j)+" Lmin="+to_string(mn); worst.push_back(s);}
  }
  printf("M=%d %s  Lmin hist:",M,coveronly?"covers":"all transfers"); for(auto&[k,v]:hmin)printf(" %d:%ld",k,v);
  printf("   Lmax (from every realisation) hist:"); for(auto&[k,v]:hmax)printf(" %d:%ld",k,v); printf("\n");
  for(auto&s:worst)printf("   %s\n",s.c_str());
}
