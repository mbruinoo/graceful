// own final check: edges (low,high) int32; numbers 0..N once, lengths 1..N once, a tree; prints the stretches "u v length"
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int64_t N; if(fread(&N,8,1,f)!=1)return 2;
  vector<int32_t> lo(N),hi(N); if(fread(lo.data(),4,N,f)!=(size_t)N||fread(hi.data(),4,N,f)!=(size_t)N)return 2;
  int64_t ml=-1,mh=-1; for(int64_t i=0;i<N;i++){if(lo[i]<0||hi[i]<0){puts("BAD neg");return 0;} if(lo[i]>ml)ml=lo[i]; if(hi[i]>mh)mh=hi[i];}
  if(ml+1+mh+1!=N+1){puts("BAD numbers");return 0;}
  vector<char> len(N+1,0); vector<int32_t> deg(N+1,0),par(N+1);
  for(int64_t i=0;i<=N;i++)par[i]=i;
  auto F=[&](int32_t x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;};
  for(int64_t i=0;i<N;i++){int64_t a=lo[i],b=N-hi[i],d=b-a; if(d<1||d>N||len[d]){puts("BAD length");return 0;} len[d]=1;
    deg[a]++;deg[b]++; int32_t x=F(a),y=F(b); if(x==y){puts("BAD cycle");return 0;} par[x]=y;}
  for(int64_t v=0;v<=N;v++) if(!deg[v]){puts("BAD unused number");return 0;}
  vector<int64_t> st(N+2,0); for(int64_t v=0;v<=N;v++)st[v+1]=st[v]+deg[v];
  vector<int64_t> at(st.begin(),st.end()); vector<int32_t> adj(2*N);
  for(int64_t i=0;i<N;i++){int32_t a=lo[i],b=N-hi[i];adj[at[a]++]=b;adj[at[b]++]=a;}
  for(int64_t v=0;v<=N;v++) if(deg[v]!=2) for(int64_t e=st[v];e<st[v+1];e++){
      int32_t p=v,c=adj[e];int64_t l=1; while(deg[c]==2){int32_t n=adj[st[c]]; if(n==p)n=adj[st[c]+1]; p=c;c=n;l++;}
      if(v<c)printf("%ld %d %ld\n",(long)v,c,(long)l);}
  return 0;}
