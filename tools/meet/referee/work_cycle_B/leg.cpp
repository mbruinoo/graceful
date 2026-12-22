// Exact search: graceful lines of the spider with legs L1..Lr, centre v on slot 0, all cycles of pi of length <= k.
// Paths = two legs. usage: leg k mode seconds seed L1 L2 ...   mode 0 = count all (exhaustive), 1 = first found, random restarts
// Unknown: for each slot c its bracket (length d, far end q=c+-d). Branch on the slot or length with fewest options.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef long long ll;
int N,K,R,mode; double lim; vector<int> legs; mt19937 rg; ll found,nodes,nlim; bool stop_,timed; chrono::steady_clock::time_point t0;
struct S{ u64 fc,fd,fq; int z; ll bud; signed char pi[64],p[64],st[64],en[64],ln[64],top[64],bot[64],sz[64]; // chains of pi: st[end],en[start],ln[start]; segments of p: top/bot
  int nleg; signed char att[8]; };
static inline u64 below(int n){return n>=64?~0ull:((1ull<<n)-1);}
static inline u64 rev(u64 x){x=__builtin_bswap64(x);x=((x>>4)&0x0f0f0f0f0f0f0f0full)|((x&0x0f0f0f0f0f0f0f0full)<<4);x=((x>>2)&0x3333333333333333ull)|((x&0x3333333333333333ull)<<2);x=((x>>1)&0x5555555555555555ull)|((x&0x5555555555555555ull)<<1);return x;}
static bool legsok(const S&s,bool fin){ int a[8];for(int i=0;i<s.nleg;i++)a[i]=s.att[i]; sort(a,a+s.nleg,greater<int>()); for(int i=0;i<s.nleg;i++)if(fin?a[i]!=legs[i]:a[i]>legs[i])return false; return true;}
static bool put(S&s,int c,int d,int q){ // c free slot, d free length
  if(!((s.fc>>c)&1)||!((s.fd>>d)&1))return false; if(q==0){if(!s.z)return false;}else if(!((s.fq>>q)&1))return false;
  ll e=c+q-N; s.bud-=e*e; if(s.bud<0)return false;
  int a=s.st[c],b=s.en[d]; bool close=(a==d); if(!close&&s.ln[a]+s.ln[d]>K)return false;
  // segments: c is the top (nearest v) of its segment; q must be the bottom of another one
  int bt=s.bot[c]; 
  if(q){ if(s.bot[c]==q)return false; int tq=s.top[q]; int nz=s.sz[tq]+s.sz[c]; s.bot[tq]=bt;s.top[bt]=tq;s.sz[tq]=nz; if(nz>legs[0])return false;
     s.fq&=~(1ull<<q); if(!((s.fc>>tq)&1)&&s.p[tq]==0){for(int i=0;i<s.nleg;i++)if(s.att[i]==nz-s.sz[c]){s.att[i]=nz;break;} if(!legsok(s,false))return false;} }
  else { s.z--; s.att[s.nleg++]=s.sz[c]; if(!legsok(s,false))return false; }
  s.pi[c]=d;s.p[c]=q;s.fc&=~(1ull<<c);s.fd&=~(1ull<<d);
  if(!close){ int l=s.ln[a]+s.ln[d]; s.ln[a]=l; s.en[a]=b; s.st[b]=a; if(l==K){ // forced closing arc b->a
       S t=s; bool any=false; if(b+a<=N){S u=s; if(put(u,b,a,b+a)){any=true;} } if(!any&&b>=a){S u=s; if(put(u,b,a,b-a))any=true;} if(!any)return false; } }
  return true;}
static void verify(const S&s){ vector<char>u(N+1,0),w(N+1,0); vector<int>ch(N+1,0); for(int c=1;c<=N;c++){int d=abs(c-s.p[c]);if(d!=s.pi[c]||u[d]){puts("BAD");exit(1);}u[d]=1;ch[s.p[c]]++;}
  vector<int>L; for(int c=1;c<=N;c++){if(ch[c]>1){puts("BAD");exit(1);} if(!ch[c]){int x=c,l=0;while(x){x=s.p[x];if(++l>N){puts("BAD");exit(1);}}L.push_back(l);} int x=c,l=0;do{x=s.pi[x];l++;}while(x!=c);if(l>K){puts("BAD");exit(1);}}
  sort(L.rbegin(),L.rend()); if(L!=legs){puts("BAD");exit(1);} }
void rec(const S&s){ if(stop_)return; nodes++; if((nodes&1023)==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>lim){stop_=timed=true;return;} if(mode&&nodes>nlim){stop_=true;return;}
  if(!s.fc){ if(!legsok(s,true))return; verify(s); found++; if(mode){stop_=true;printf("p:");for(int c=1;c<=N;c++)printf(" %d",s.p[c]);puts("");} return;}
  u64 Q=s.fq|(s.z?1ull:0); u64 lm[65]; for(int l=0;l<=K;l++)lm[l]=0; for(u64 m=s.fd;m;m&=m-1){int d=__builtin_ctzll(m);for(int l=s.ln[d];l<=K;l++)lm[l]|=1ull<<d;}
  u64 rq=rev(Q); // bit 63-q
  int cntd[64]={0}; int best=1<<30,bi=-1,bt=0; ll lb=0;
  for(u64 m=s.fc;m;m&=m-1){int c=__builtin_ctzll(m); int a=s.st[c]; u64 al=lm[K-s.ln[a]]; if((s.fd>>a)&1)al|=1ull<<a;
    u64 q1=Q; if(s.bot[c]!=c||1) q1&=~(1ull<<s.bot[c]); u64 r1=rq&~(1ull<<(63-s.bot[c]));
    u64 plus=al&(q1>>c), minus=al&((c==63)?r1:(r1>>(63-c))&below(c+1)); plus&=~1ull;minus&=~1ull;
    int n=__builtin_popcountll(plus)+__builtin_popcountll(minus); if(!n)return; if(n<best){best=n;bi=c;bt=0;}
    for(u64 t=plus;t;t&=t-1)cntd[__builtin_ctzll(t)]++; for(u64 t=minus;t;t&=t-1)cntd[__builtin_ctzll(t)]++;
    int tq=N-c; u64 lo=q1&below(tq+1),hi=q1>>tq; int e=99; if(lo)e=tq-(63-__builtin_clzll(lo)); if(hi)e=min(e,__builtin_ctzll(hi)); lb+=(ll)e*e; }
  if(lb>s.bud)return;
  for(u64 m=s.fd;m;m&=m-1){int d=__builtin_ctzll(m); if(!cntd[d])return; if(cntd[d]<best){best=cntd[d];bi=d;bt=1;}}
  vector<array<int,3>> o; if(!bt){int c=bi;for(u64 m=s.fd;m;m&=m-1){int d=__builtin_ctzll(m);if(c+d<=N)o.push_back({c,d,c+d});if(c>=d)o.push_back({c,d,c-d});}}
  else {int d=bi;for(u64 m=s.fc;m;m&=m-1){int c=__builtin_ctzll(m);if(c+d<=N)o.push_back({c,d,c+d});if(c>=d)o.push_back({c,d,c-d});}}
  if(mode){shuffle(o.begin(),o.end(),rg);} 
  for(auto&x:o){S t=s; if(put(t,x[0],x[1],x[2]))rec(t); if(stop_)return;} }
int main(int c,char**v){K=atoi(v[1]);mode=atoi(v[2]);lim=atof(v[3]);rg.seed(atoi(v[4]));for(int i=5;i<c;i++)legs.push_back(atoi(v[i])),N+=legs.back(); sort(legs.rbegin(),legs.rend());R=legs.size();
  S s;memset(&s,0,sizeof s); s.fc=s.fd=s.fq=below(N+1)&~1ull; s.z=R; s.bud=(ll)N*(N+1)/2+(R>2?(ll)(R-2)*N*N/2:0); if(R==1)s.bud=(ll)N*(N+1)/2; for(int i=0;i<=N;i++)s.st[i]=s.en[i]=s.top[i]=s.bot[i]=i,s.ln[i]=s.sz[i]=1;
  t0=chrono::steady_clock::now(); if(!mode){nlim=1ll<<62;rec(s);} else {nlim=3000;while(!found&&!timed){nodes=0;stop_=false;rec(s);if(!found&&!timed&&nodes<nlim){break;}nlim=nlim*1.05;}}
  printf("n %d legs",N+1);for(int l:legs)printf(" %d",l); printf(" k %d : %s %lld  nodes %lld  %.1fs\n",K,timed?(found?"AT LEAST":"TIMEOUT"):(mode?(found?"FOUND":"NONE"):"exactly"),found,nodes,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}
