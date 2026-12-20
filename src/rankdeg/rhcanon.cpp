// Canonical-realisation tournament, two-swing version.  For a rule canon(c) picking one realisation of each sorted c,
// test: every non-threshold sorted b has an up-neighbour c (b = c - e_i + e_j, i<j, c sorted and realised; covers
// only if coveronly) such that canon(c) reaches SOME realisation of b by a one-defect swing walk of length <= K.
// This is non-circular: induction down from the threshold sequences needs only that c is realised.
//   ./rhcanon M K [coveronly]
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
typedef function<double(const V&)> Key;  // canon = argmin key, ties by lex min
int main(int argc,char**argv){
  M=atoi(argv[1]); CAP=atoi(argv[2]); int coveronly=argc>3?atoi(argv[3]):0;
  V t(M,0); rec(t,1);
  vector<pair<string,Key>> rules={
    {"lexmin",[](const V&t){return 0.0;}},
    {"lexmax",[](const V&t){double s=0;for(int d=1;d<M;d++)s=s*16-t[d];return s;}},
    {"revlexmin",[](const V&t){double s=0;for(int d=M-1;d>=1;d--)s=s*16+t[d];return s;}},
    {"revlexmax",[](const V&t){double s=0;for(int d=M-1;d>=1;d--)s=s*16-t[d];return s;}},
    {"min_sum_dt",[](const V&t){double s=0;for(int d=1;d<M;d++)s+=d*t[d];return s;}},
    {"max_sum_dt",[](const V&t){double s=0;for(int d=1;d<M;d++)s-=d*t[d];return s;}},
    {"min_sum_t2",[](const V&t){double s=0;for(int d=1;d<M;d++)s+=t[d]*t[d];return s;}},
    {"max_sum_t2",[](const V&t){double s=0;for(int d=1;d<M;d++)s-=t[d]*t[d];return s;}},
    {"min_rods",[](const V&t){double s=0;for(int d=1;d<M;d++)s+=t[d]>0;return s;}},
    {"max_rods",[](const V&t){double s=0;for(int d=1;d<M;d++)s-=t[d]>0;return s;}},
    {"min_full_gap",[](const V&t){double s=0;for(int d=1;d<M;d++)s+=min(t[d],M-d-t[d]);return s;}},  // closest to Toeplitz
  };
  map<V,V> canon;
  for(auto&[name,key]:rules){
    for(auto&[c,T]:R){V best=T[0];for(auto&x:T){double a=key(x),b2=key(best); if(a<b2||(a==b2&&x<best))best=x;} canon[c]=best;}
    long bad=0; string ex;
    for(auto&[b,Tb]:R){ bool hasup=false, ok=false;
      for(int i=0;i<M&&!ok;i++) for(int j=i+1;j<M&&!ok;j++){ V c=b; c[i]++; c[j]--; if(c[j]<0||!srt(c)||!R.count(c)) continue;
        if(coveronly && !(j==i+1||c[i]==c[j]+2)) continue; hasup=true; if(walk(canon[c],b)<99) ok=true; }
      if(hasup&&!ok){bad++; if(ex.empty()){for(int x:b)ex+=to_string(x);}}
    }
    printf("%s:%ld%s%s  ",name.c_str(),bad,ex.empty()?"":" first b=",ex.c_str()); fflush(stdout);
  }
  printf(" [M=%d K=%d %s]\n",M,CAP,coveronly?"covers":"all ups");
}
