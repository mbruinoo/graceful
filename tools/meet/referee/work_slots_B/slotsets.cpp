// Referee B. Exact slot sets of all rooted branches on n nodes, every node with at most D edges (root's upper edge counted).
// Own method: branches are generated as multisets of smaller branches; every line with a gap is generated as one arc per
// sum s = place+place, sums taken alternately from both ends, union-find with undo; each finished line is read from all
// roots by re-rooting hashes.   usage: slotsets n D [dump]
// env SAMPLE=p: only a pseudo-random p percent of the line prefixes; then every branch still short of balance is printed
// for finish.py.  env F=k: only lines with k nodes on the smaller side.  env FAM=3 (or 2): only branches in which every node at odd depth
// has exactly 3 (or 2) edges and the root is at even depth; such lines have the smaller side made of these nodes.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <set>
#include <string>
#include <algorithm>
#include <bitset>
#include <unordered_map>
#include <cstdint>
#include <omp.h>
using namespace std; typedef uint64_t u64;
static inline u64 mix(u64 x){x^=x>>31;x*=0x9E3779B97F4A7C15ull;x^=x>>29;x*=0xD6E8FEB86659FD93ull;x^=x>>32;return x;}
static const u64 K=0x1234567887654321ull;
struct B{vector<int> ch;int n;u64 h;};
vector<B> all; vector<int> start;           // all[start[k]..start[k+1]) has k nodes
int n,D,FAM=0,SM=100;
void gen(int k,int left,int maxid,vector<int>&c,u64 s){
  if(FAM){int r=k%FAM;if(r!=1&&r!=0)return;if(r==0&&!left&&(int)c.size()!=FAM-1)return;}
  if(!left){all.push_back({c,k,mix(s+K)});return;}
  if((int)c.size()==D-1)return;
  for(int i=min(maxid,start[left+1]-1);i>=0;i--) if(all[i].n<=left&&(!FAM||all[i].n%FAM==(k%FAM==1?0:1))){int m=all[i].n;u64 h=all[i].h;c.push_back(i);gen(k,left-m,i,c,s+h);c.pop_back();}
}
string str(int i){string r="(";for(int c:all[i].ch)r+=str(c);return r+")";}
struct Tab{vector<u64>k;vector<int>v;u64 m;void init(size_t N){size_t z=1;while(z<4*N)z*=2;k.assign(z,0);v.assign(z,-1);m=z-1;}
 void put(u64 h,int x){size_t i=h&m;while(v[i]>=0){if(k[i]==h){puts("HASH CLASH");exit(1);}i=(i+1)&m;}k[i]=h;v[i]=x;}
 int get(u64 h)const{size_t i=h&m;while(v[i]>=0){if(k[i]==h)return v[i];i=(i+1)&m;}return -1;}}T;
struct W{int f,g,m;int par[40],sz[40],deg[40];int eu[40],ev[40],ord[40];vector<uint32_t>*mask;u64 cnt;
 int fd(int x){while(par[x]!=x)x=par[x];return x;}
 void done(){cnt++;int hd[40],nx[80],to[80];for(int i=0;i<n;i++)hd[i]=-1;int e=0;
  for(int i=0;i<m;i++){to[e]=ev[i];nx[e]=hd[eu[i]];hd[eu[i]]=e++;to[e]=eu[i];nx[e]=hd[ev[i]];hd[ev[i]]=e++;}
  int q[40],p[40],c=0;q[c++]=0;p[0]=-1;for(int i=0;i<c;i++)for(int a=hd[q[i]];a>=0;a=nx[a])if(to[a]!=p[q[i]]){p[to[a]]=q[i];q[c++]=to[a];}
  u64 s[40]={0},dn[40],up;for(int i=c-1;i>0;i--){dn[q[i]]=mix(s[q[i]]+K);s[p[q[i]]]+=dn[q[i]];}
  for(int i=1;i<c;i++){int v=q[i];up=mix(s[p[v]]-dn[v]+K);s[v]+=up;}
  for(int v=FAM?f:0;v<n;v++)if(deg[v]<=D-1){int id=T.get(mix(s[v]+K));if(id<0){puts("MISSING BRANCH");exit(1);}(*mask)[id]|=1u<<(v<f?v:v-f);}
 }
 void rec(int k){if(k==m){done();return;}int s=ord[k];
  for(int i=max(0,s-g+1);i<f&&i<=s;i++){int a=i,b=f+s-i;if(deg[a]>=(FAM?FAM:D)||deg[b]>=D)continue;int x=fd(a),y=fd(b);if(x==y)continue;
   if(sz[x]<sz[y])swap(x,y);par[y]=x;sz[x]+=sz[y];deg[a]++;deg[b]++;eu[k]=a;ev[k]=b;
   if(!pre||k+1<pre)rec(k+1);else pref.push_back(vector<int>{});
   if(pre&&k+1==pre){auto&v=pref.back();for(int j=0;j<pre;j++){v.push_back(eu[j]);v.push_back(ev[j]);}}
   deg[a]--;deg[b]--;sz[x]-=sz[y];par[y]=y;}}
 int pre=0;vector<vector<int>>pref;
 void init(int F,int G){f=F;g=G;m=n-1;cnt=0;for(int i=0;i<n;i++)par[i]=i,sz[i]=1,deg[i]=0;int lo=0,hi=m-1;for(int k=0;k<m;k++)ord[k]=k%2?hi--:lo++;}
};
// balance: sum over inner nodes of (deg-1)*(2*place-f+1), root fixed at t
typedef bitset<4096> BS;const int Z=2048;
map<vector<int>,BS> memo;
BS side(int f,const vector<int>&fac,int skip){ // fac sorted positive factors, places 0..f-1 except skip
  vector<int>key={f,skip};key.insert(key.end(),fac.begin(),fac.end());auto it=memo.find(key);if(it!=memo.end())return it->second;
  vector<pair<int,int>>c;for(int x:fac){if(c.size()&&c.back().first==x)c.back().second++;else c.push_back({x,1});}
  vector<int>st(c.size()+1,1);for(size_t i=0;i<c.size();i++)st[i+1]=st[i]*(c[i].second+1);
  int N=st.back();vector<BS>d(N);d[0][Z]=1;
  for(int p=0;p<f;p++)if(p!=skip){int w=2*p-f+1;for(int s=N-1;s>0;s--)for(size_t i=0;i<c.size();i++)if(s/st[i]%(c[i].second+1)>0){int q=c[i].first*w;const BS&o=d[s-st[i]];d[s]|=q>=0?o<<q:o>>-q;}}
  return memo[key]=d[N-1];}
void walk(int i,int up,int dep,vector<int>*fac,int*cnt){cnt[dep&1]++;int e=all[i].ch.size()+up;if(up&&e>1)fac[dep&1].push_back(e-1);for(int c:all[i].ch)walk(c,1,dep+1,fac,cnt);}
uint32_t bal(int i){vector<int>fac[2];int cnt[2]={0,0};walk(i,0,0,fac,cnt);sort(fac[0].begin(),fac[0].end());sort(fac[1].begin(),fac[1].end());
 int rf=(int)all[i].ch.size()-1;static map<vector<int>,uint32_t>mb;vector<int>key={cnt[0],cnt[1],rf,(int)fac[0].size()};
 for(int k=0;k<2;k++)key.insert(key.end(),fac[k].begin(),fac[k].end());auto it=mb.find(key);if(it!=mb.end())return it->second;
 BS o=side(cnt[1],fac[1],-1);uint32_t r=0;
 for(int t=0;t<cnt[0];t++){BS a=side(cnt[0],fac[0],t);int w=rf*(2*t-cnt[0]+1);bool ok=false;for(int x=0;x<4096&&!ok;x++)if(a[x]){int y=-(x-Z+w)+Z;if(y>=0&&y<4096&&o[y])ok=true;}if(ok)r|=1u<<t;}
 return mb[key]=r;}
int main(int c,char**v){n=atoi(v[1]);D=atoi(v[2]);if(getenv("SAMPLE"))SM=atoi(getenv("SAMPLE"));if(getenv("FAM"))FAM=atoi(getenv("FAM"));bool dump=c>3;start.push_back(0);start.push_back(0);
 for(int k=1;k<=n;k++){vector<int>q;int mx=(int)all.size()-1;gen(k,k-1,mx,q,0);start.push_back(all.size());}
 int s0=start[n],M=all.size()-s0;T.init(M);for(int i=0;i<M;i++)T.put(all[s0+i].h,i);
 vector<uint32_t>S(M,0);u64 lines=0;
 if(n==1)S[0]=1;else
 for(int f=1;f<=n/2;f++){if(FAM&&f!=(n-1)/FAM)continue;if(getenv("F")&&atoi(getenv("F"))!=f)continue;W w;w.init(f,n-f);w.mask=&S;w.pre=min(n-1,SM<100?8:7);w.rec(0);auto&P=w.pref;
  #pragma omp parallel reduction(+:lines)
  {vector<uint32_t>loc(M,0);
   #pragma omp for schedule(dynamic)
   for(size_t i=0;i<P.size();i++){if((int)(mix(i*7919+n)%100)>=SM)continue;W z;z.init(f,n-f);z.mask=&loc;for(int k=0;k<w.pre;k++){int a=P[i][2*k],b=P[i][2*k+1];z.eu[k]=a;z.ev[k]=b;z.deg[a]++;z.deg[b]++;int x=z.fd(a),y=z.fd(b);if(z.sz[x]<z.sz[y])swap(x,y);z.par[y]=x;z.sz[x]+=z.sz[y];}
    z.rec(w.pre);lines+=z.cnt;}
   #pragma omp critical
   for(int i=0;i<M;i++)S[i]|=loc[i];}}
 // child slot-0 needs smaller sizes: report flags, joined in python
 int full=0,none=0,eq=0,viol=0,ends=0,rest=0,noneb=0;
 for(int i=0;i<M;i++){vector<int>fac[2];int cn[2]={0,0};walk(s0+i,0,0,fac,cn);uint32_t b=bal(s0+i),F=(1u<<cn[0])-1,E=1u|(1u<<(cn[0]-1));
  if(S[i]==F)full++;if(!S[i]){none++;if(!b)noneb++;}if(S[i]&~b)viol++;
  bool tail=all[s0+i].ch.size()==1&&S[i]==(b&~E);
  if(S[i]==b)eq++;else if(tail)ends++;else rest++;
  if(dump||(S[i]!=b&&(SM<100||(!tail&&n>=17))))printf("%s %d %x %x\n",str(s0+i).c_str(),cn[0],S[i],b);}
 fprintf(stderr,"n %d D %d branches %d lines %llu full %d none %d (balance-empty %d) S=balance %d tail-ends %d rest %d outside-balance %d\n",n,D,M,(unsigned long long)lines,full,none,noneb,eq,ends,rest,viol);
}
