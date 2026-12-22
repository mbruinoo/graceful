// Referee A, own code. Random graceful lines on n nodes: random slots for all lengths, then random jumps that never raise the number of pieces
// until one piece is left (tree); star not used. The recipe is run to the star, every step tested from the definition. Usage: big n seconds seed
#include <bits/stdc++.h>
using namespace std;typedef long long ll;int N;typedef vector<int> V;mt19937_64 R;
int pieces(const V&lo){V u(N+1);iota(u.begin(),u.end(),0);auto f=[&](int x){while(u[x]!=x)x=u[x]=u[u[x]];return x;};int c=N+1;for(int k=1;k<=N;k++){int a=f(lo[k]),b=f(lo[k]+k);if(a!=b){u[a]=b;c--;}}return c;}
bool legal(const V&lo){for(int k=1;k<=N;k++)if(lo[k]<0||lo[k]+k>N)return false;return pieces(lo)==1;}
int deg0(const V&lo){int d=0;for(int k=1;k<=N;k++)d+=!lo[k];return d;}
int main(int c,char**v){N=atoi(v[1])-1;double T=atof(v[2]);R.seed(atoi(v[3]));auto t0=chrono::steady_clock::now();ll lines=0,steps=0,two=0,bad=0,sd=0,worst=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){V lo(N+1);for(int k=1;k<=N;k++)lo[k]=R()%(N-k+1);int p=pieces(lo);
  while(p>1){int k=1+R()%N,o=lo[k];lo[k]=R()%(N-k+1);int q=pieces(lo);if(q>p)lo[k]=o;else p=q;}
  lines++;int d=deg0(lo),h=0;sd+=d;int d0=d;
  while(d<N){V par(N+1,-1),pi(N+1),own(N+1),tin(N+1),tout(N+1),st{0};vector<V>A(N+1);for(int k=1;k<=N;k++){A[lo[k]].push_back(lo[k]+k);A[lo[k]+k].push_back(lo[k]);}
    par[0]=0;V ord;while(!st.empty()){int x=st.back();st.pop_back();ord.push_back(x);for(int y:A[x])if(par[y]<0){par[y]=x;pi[y]=abs(x-y);own[pi[y]]=y;st.push_back(y);}}
    int mu=1;while(!par[mu])mu++;int a=own[mu],x=own[a];V in(N+1,0);int m=N+1;for(int y:ord)if(y&&(y==x||in[par[y]])){in[y]=1;m=min(m,y);}
    V r=lo;r[a]=0;int mv=1;if(!in[a]){r[mu]=m-mu;mv=2;two++;}
    int ch=0;for(int k=1;k<=N;k++)ch+=r[k]!=lo[k];int e=deg0(r);if(ch!=mv||e<=d||!legal(r)){bad++;puts("BAD");return 1;}
    lo=r;d=e;h++;steps++;}
  if(h>N-d0)bad++;worst=max(worst,(ll)h);}
 printf("n=%d lines=%lld steps=%lld (two brackets %lld) wrong=%lld mean start degree of v %.2f most steps %lld\n",N+1,lines,steps,two,bad,(double)sd/lines,worst);}
