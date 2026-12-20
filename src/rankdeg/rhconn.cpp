// Connectivity of the realisation set of each sorted b.
//  (a) L1 graph: realisations adjacent when sum_d |t_d - t'_d| <= K (K = 4, 6, 8).  No two-rod move keeps all
//      degrees (ROBINHOOD.md 1), so 4 is the least possible step.
//  (b) one-defect swing walks: realisations joined when a walk of swings through states with degree b + e_x - e_y
//      connects them (no length bound).
//   ./rhconn M
#include <bits/stdc++.h>
using namespace std;
int M; typedef vector<int> V;
map<V, vector<V>> R;
V deg(const V& t){V b(M,0);for(int d=1;d<M;d++)for(int k=0;k<t[d];k++){b[k]++;b[k+d]++;}return b;}
bool srt(const V& b){for(int k=0;k+1<M;k++)if(b[k]<b[k+1])return false;return true;}
void rec(V& t,int d){if(d==M){V b=deg(t);if(srt(b))R[b].push_back(t);return;}for(int x=0;x<=M-d;x++){t[d]=x;rec(t,d+1);}}
bool onedef(const V& g,const V& b){int pos=0,neg=0;for(int k=0;k<M;k++){int x=g[k]-b[k];if(x>0)pos+=x;else neg-=x;}return pos<=1&&neg<=1;}
int comps(const vector<V>& T,int K){int n=T.size();vector<int>p(n);iota(p.begin(),p.end(),0);
  function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){int s=0;for(int d=1;d<M;d++)s+=abs(T[a][d]-T[b][d]);if(s<=K)p[f(a)]=f(b);}
  int c=0;for(int a=0;a<n;a++)if(f(a)==a)c++;return c;}
int defcomps(const V& b,const vector<V>& T){ // flood fill one-defect states
  set<V> seen; int c=0;
  for(auto&t0:T){ if(seen.count(t0)) continue; c++; deque<V> q; q.push_back(t0); seen.insert(t0);
    while(!q.empty()){V t=q.front();q.pop_front();
      for(int e=1;e<M;e++){if(!t[e])continue;for(int d=1;d<M;d++){if(d==e||t[d]==M-d)continue;V u=t;u[e]--;u[d]++;
        if(seen.count(u))continue; if(!onedef(deg(u),b))continue; seen.insert(u); q.push_back(u);}}}}
  return c;}
int main(int argc,char**argv){M=atoi(argv[1]);V t(M,0);rec(t,1);
  long n=0,multi=0,c4=0,c6=0,c8=0,cd=0; vector<string> ex4,exd;
  for(auto&[b,T]:R){ n++; if(T.size()<2) continue; multi++;
    int a=comps(T,4),bb=comps(T,6),cc=comps(T,8),dd=defcomps(b,T);
    if(a>1){c4++; if(ex4.size()<3){string s;for(int x:b)s+=to_string(x)+",";ex4.push_back(s+" #"+to_string(T.size())+" comps "+to_string(a));}}
    if(bb>1)c6++; if(cc>1)c8++;
    if(dd>1){cd++; if(exd.size()<4){string s;for(int x:b)s+=to_string(x)+",";exd.push_back(s+" #"+to_string(T.size())+" comps "+to_string(dd));}}
  }
  printf("M=%d sorted b %ld, with >=2 realisations %ld; disconnected under L1<=4: %ld, L1<=6: %ld, L1<=8: %ld, one-defect walks: %ld\n",M,n,multi,c4,c6,c8,cd);
  for(auto&s:ex4)printf("   L1<=4 disconnected: %s\n",s.c_str());
  for(auto&s:exd)printf("   one-defect disconnected: %s\n",s.c_str());
}
