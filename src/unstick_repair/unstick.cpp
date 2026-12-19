// unstick.cpp: peel + extra moves M. usage: ./unstick NMAX MOVES   MOVES subset of letters: m mirror, s swap, f flip, h shift, b blockmove, (none = '-')
// A line = set of brackets (a_d,a_d+d), d=1..m-1, distinct lengths, tree. Key = 4 bits per length (left endpoint).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int NM; string MV;
vector<u64> keys[16]; vector<char> R0[16], R[16];
static inline int fnd(int*p,int x){while(p[x]!=x)x=p[x];return x;}
void enumr(int m,int d,int*p,int*L,vector<u64>&out){
  if(d==0){u64 k=0;for(int i=1;i<m;i++)k|=(u64)L[i]<<(4*(i-1));out.push_back(k);return;}
  for(int a=0;a+d<m;a++){int q[16];memcpy(q,p,sizeof(int)*m);int x=fnd(q,a),y=fnd(q,a+d);if(x==y)continue;q[x]=y;L[d]=a;enumr(m,d-1,q,L,out);}
}
static inline void dec(u64 k,int m,int*L){for(int i=1;i<m;i++)L[i]=(k>>(4*(i-1)))&15;}
// apply slot permutation p to line L (size m) -> key or 0-valid flag
static inline bool applyperm(const int*L,int m,const int8_t*p,u64&key){
  int nl[16];unsigned seen=0;
  for(int d=1;d<m;d++){int a=p[L[d]],b=p[L[d]+d];int l=abs(a-b);if(seen>>l&1)return false;seen|=1u<<l;nl[l]=min(a,b);}
  u64 k=0;for(int i=1;i<m;i++)k|=(u64)nl[i]<<(4*(i-1));key=k;return true;}
vector<vector<int8_t>> perms[16];
void genperms(int m,const string&mv){
  auto&P=perms[m];P.clear();
  auto add=[&](vector<int>&q){vector<int8_t>v(q.begin(),q.end());P.push_back(v);};
  for(char c:mv){
    if(c=='m'){vector<int>q(m);for(int x=0;x<m;x++)q[x]=m-1-x;add(q);}
    if(c=='s')for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){vector<int>q(m);iota(q.begin(),q.end(),0);swap(q[i],q[j]);add(q);}
    if(c=='f')for(int i=0;i<m;i++)for(int j=i+2;j<m;j++){vector<int>q(m);iota(q.begin(),q.end(),0);for(int x=i;x<=j;x++)q[x]=i+j-x;add(q);} // j=i+1 equals adjacent swap (in s); include anyway if s absent
    if(c=='F')for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){vector<int>q(m);iota(q.begin(),q.end(),0);for(int x=i;x<=j;x++)q[x]=i+j-x;add(q);}
    if(c=='h')for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(i!=j){ // dot at i goes to slot j
        vector<int>q(m);vector<int>ord;for(int x=0;x<m;x++)if(x!=i)ord.push_back(x);ord.insert(ord.begin()+j,i);
        for(int s=0;s<m;s++)q[ord[s]]=s;add(q);}
    if(c=='b')for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<=m;k++){ // block [i,j) and [j,k) exchange
        vector<int>q(m);iota(q.begin(),q.end(),0);int A=j-i,B=k-j;
        for(int x=i;x<j;x++)q[x]=x+B; for(int x=j;x<k;x++)q[x]=x-A; add(q);}
  }
}
// peel neighbours: for each leaf slot, resulting key at m-1 if graceful
void peels(const int*L,int m,vector<u64>&out){
  out.clear();int deg[16]={0};
  for(int d=1;d<m;d++){deg[L[d]]++;deg[L[d]+d]++;}
  for(int x=0;x<m;x++)if(deg[x]==1){
    int nl[16];unsigned seen=0;bool ok=true;
    for(int d=1;d<m&&ok;d++){int a=L[d],b=L[d]+d;if(a==x||b==x)continue;if(a>x)a--;if(b>x)b--;int l=b-a;if(seen>>l&1){ok=false;break;}seen|=1u<<l;nl[l]=a;}
    if(!ok)continue;u64 k=0;for(int i=1;i<m-1;i++)k|=(u64)nl[i]<<(4*(i-1));out.push_back(k);}
}
// removal of slot set (bitmask rm): result key at size m-popcount, or false
static inline bool removeset(const int*L,int m,unsigned rm,u64&key){
  int k=__builtin_popcount(rm);int nm[16];int c=0;for(int x=0;x<m;x++){nm[x]=c;if(!(rm>>x&1))c++;}
  int nl[16];unsigned seen=0;
  for(int d=1;d<m;d++){int a=L[d],b=L[d]+d;if((rm>>a&1)||(rm>>b&1))continue;int l=nm[b]-nm[a];if(seen>>l&1)return false;seen|=1u<<l;nl[l]=nm[a];}
  u64 kk=0;for(int i=1;i<m-k;i++)kk|=(u64)nl[i]<<(4*(i-1));key=kk;return true;}
int idx(int m,u64 k);
// all removal results (size m-k) for enabled removal types in MV: 2 = two leaves, 3 = three leaves, p = pendant 2-path
void removals(const int*L,int m,vector<pair<int,u64>>&out){
  out.clear();int deg[16]={0};
  for(int d=1;d<m;d++){deg[L[d]]++;deg[L[d]+d]++;}
  vector<int>lv;for(int x=0;x<m;x++)if(deg[x]==1)lv.push_back(x);
  u64 k;
  for(int x:lv)if(removeset(L,m,1u<<x,k))out.push_back({m-1,k});
  bool b2=MV.find('2')!=string::npos,b3=MV.find('3')!=string::npos,bp=MV.find('p')!=string::npos;
  if(b2&&m>=4)for(size_t i=0;i<lv.size();i++)for(size_t j=i+1;j<lv.size();j++)if(removeset(L,m,(1u<<lv[i])|(1u<<lv[j]),k))out.push_back({m-2,k});
  if(b3&&m>=5)for(size_t i=0;i<lv.size();i++)for(size_t j=i+1;j<lv.size();j++)for(size_t l=j+1;l<lv.size();l++)if(removeset(L,m,(1u<<lv[i])|(1u<<lv[j])|(1u<<lv[l]),k))out.push_back({m-3,k});
  if(bp&&m>=4)for(int x:lv){ // neighbour of x
    int p=-1;for(int d=1;d<m;d++){if(L[d]==x)p=L[d]+d;if(L[d]+d==x)p=L[d];}
    if(deg[p]==2&&removeset(L,m,(1u<<x)|(1u<<p),k))out.push_back({m-2,k});}
}
int idx(int m,u64 k){auto it=lower_bound(keys[m].begin(),keys[m].end(),k);return (it!=keys[m].end()&&*it==k)?it-keys[m].begin():-1;}
// tree canonical hash
static u64 mix(u64 x){x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;x*=0xc4ceb9fe1a85ec53ULL;x^=x>>33;return x;}
vector<int> adjl[16];
u64 ah(int v,int p){vector<u64>c;for(int w:adjl[v])if(w!=p)c.push_back(ah(w,v));sort(c.begin(),c.end());u64 h=0x9e3779b97f4a7c15ULL;for(u64 x:c)h=mix(h*0x100000001b3ULL+x+1);return mix(h+c.size());}
u64 treehash(const int*L,int m){
  for(int i=0;i<m;i++)adjl[i].clear();
  for(int d=1;d<m;d++){adjl[L[d]].push_back(L[d]+d);adjl[L[d]+d].push_back(L[d]);}
  // centers
  vector<int>dg(m),lv;for(int i=0;i<m;i++){dg[i]=adjl[i].size();if(dg[i]<=1)lv.push_back(i);}
  int rem=m;vector<char>rm(m,0);
  while(rem>2){vector<int>nx;for(int v:lv){rm[v]=1;rem--;for(int w:adjl[v])if(!rm[w]&&--dg[w]==1)nx.push_back(w);}lv=nx;}
  vector<int>cs;for(int i=0;i<m;i++)if(!rm[i])cs.push_back(i);
  if(cs.size()==1)return ah(cs[0],-1);
  u64 a=ah(cs[0],cs[1]),b=ah(cs[1],cs[0]);if(a>b)swap(a,b);return mix(a*31+b);
}
int main(int argc,char**argv){
  NM=atoi(argv[1]);MV=argv[2];if(MV=="-")MV="";
  bool verbose=argc>3;
  for(int m=2;m<=NM;m++){
    keys[m].clear();int p[16],L[16];for(int i=0;i<m;i++)p[i]=i;enumr(m,m-1,p,L,keys[m]);sort(keys[m].begin(),keys[m].end());
    size_t N=keys[m].size();R0[m].assign(N,0);R[m].assign(N,0);
    genperms(m,MV);
    if(m==2){R0[m][0]=R[m][0]=1;}
    else{
      #pragma omp parallel
      {vector<pair<int,u64>>pk;int L2[16];
      #pragma omp for schedule(static,4096)
      for(size_t i=0;i<(size_t)N;i++){dec(keys[m][i],m,L2);removals(L2,m,pk);for(auto&q:pk){int j=idx(q.first,q.second);if(j>=0&&R[q.first][j]){R0[m][i]=1;break;}}}}
      // union find closure
      if(m==NM){for(size_t i=0;i<N;i++)R[m][i]=R0[m][i];} else {
      vector<int>uf(N);iota(uf.begin(),uf.end(),0);
      function<int(int)>F=[&](int x){while(uf[x]!=x){uf[x]=uf[uf[x]];x=uf[x];}return x;};
      if(!perms[m].empty())for(size_t i=0;i<N;i++){dec(keys[m][i],m,L);for(auto&pp:perms[m]){u64 k;if(!applyperm(L,m,pp.data(),k))continue;int j=idx(m,k);if(j<0){fprintf(stderr,"BUG\n");exit(1);}int a=F(i),b=F(j);if(a!=b)uf[a]=b;}}
      vector<char>good(N,0);for(size_t i=0;i<N;i++)if(R0[m][i])good[F(i)]=1;
      for(size_t i=0;i<N;i++)R[m][i]=good[F(i)];
    }}
    // tree-level stats
    unordered_map<u64,array<long long,3>> T;size_t r0=0,r=0;
    for(size_t i=0;i<N;i++){dec(keys[m][i],m,L);auto&t=T[treehash(L,m)];t[0]++;t[1]+=R0[m][i];t[2]+=R[m][i];r0+=R0[m][i];r+=R[m][i];}
    long long tf0=0,tf=0,allstuck0=0;for(auto&kv:T){if(kv.second[1]==0)tf0++;if(kv.second[2]==0)tf++;}
    printf("M=%s m=%d lines=%zu unstuck_direct=%zu reducible_closure=%zu trees=%zu trees_with_no_direct_unstuck_line=%lld true_failures_under_M=%lld\n",MV.empty()?"-":MV.c_str(),m,N,r0,r,T.size(),tf0,tf);
    fflush(stdout);
    if(verbose&&m>=5&&(tf0>0||tf>0)){
      // print one smallest failing line per failing tree (by key order) , tree stuck/unstuck line counts
      set<u64>done;for(size_t i=0;i<N;i++){dec(keys[m][i],m,L);u64 h=treehash(L,m);auto&t=T[h];if(t[2]==0||t[1]==0){if(done.count(h))continue;done.insert(h);
        printf("  tree[%s] lines=%lld direct_unstuck=%lld closure_unstuck=%lld  e.g. brackets:",t[2]==0?"TRUEFAIL":"rescued",t[0],t[1],t[2]);
        for(int d=1;d<m;d++)printf(" %d-%d",L[d],L[d]+d);printf("\n");}}
    }
  }
}
