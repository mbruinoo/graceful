// One-defect swing walks.  States: shift-closed graphs t with deg(t) = b + e_x - e_y for some x, y (x = y allowed:
// then t realises b).  Moves: one swing (one rod +1, one rod -1, degree change -e_p + e_q).  Start from a
// realisation of c = b + e_i - e_j.  Least number of swings to reach a realisation of b; min and max over the
// starting realisation.   ./rhdefect M [cap] [coveronly]
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V;
map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
int CAP;
bool onedef(const V& g,const V& b){int pos=0,neg=0;for(int k=0;k<M;k++){int x=g[k]-b[k];if(x>0)pos+=x;else neg-=x;}return pos<=1&&neg<=1;}
int walk(const V& t0,const V& b){
  map<V,int> dist; deque<V> q; dist[t0]=0; q.push_back(t0);
  while(!q.empty()){ V t=q.front(); q.pop_front(); int dd=dist[t]; if(dd>=CAP) continue;
    for(int e=1;e<M;e++){ if(t[e]==0) continue; for(int d=1;d<M;d++){ if(d==e||t[d]==M-d) continue;
      V u=t; u[e]--; u[d]++; if(dist.count(u)) continue; V g=deg(u); if(!onedef(g,b)) continue;
      dist[u]=dd+1; if(g==b) return dd+1; q.push_back(u);} } }
  return 99;
}
int main(int argc,char**argv){
  M=atoi(argv[1]); CAP=argc>2?atoi(argv[2]):8; int coveronly=argc>3?atoi(argv[3]):1;
  V t(M,0); rec(t,1);
  map<int,long> hmin,hmax; vector<string> worst;
  for(auto&[c,Tc]:R) for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){
    V b=c; b[i]--; b[j]++; if(b[i]<0||!srt(b)) continue;
    bool cover=(j==i+1)||c[i]==c[j]+2; if(coveronly&&!cover) continue;
    int mn=99,mx=0; for(auto&tt:Tc){int L=walk(tt,b); mn=min(mn,L); mx=max(mx,L);}
    hmin[mn]++; hmax[mx]++;
    if((getenv("HARD")?mn>=3:(mn>=3||mx==99)) && worst.size()<8){ string s="c="; for(int x:c) s+=to_string(x); s+=" i="+to_string(i)+" j="+to_string(j)+" Lmin="+to_string(mn)+" Lmax="+to_string(mx); worst.push_back(s);}
  }
  printf("M=%d %s  Lmin hist:",M,coveronly?"covers":"all transfers"); for(auto&[k,v]:hmin)printf(" %d:%ld",k,v);
  printf("   Lmax hist:"); for(auto&[k,v]:hmax)printf(" %d:%ld",k,v); printf("\n");
  for(auto&s:worst)printf("   %s\n",s.c_str());
}
