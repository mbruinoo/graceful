// Candidates (b),(c),(d),(f) of the near-end tournament on every rooted tree (T,v) to NMAX nodes, and (e) on alpha trees.
// ./cands NMAX     (complete search: each candidate is tried over all graceful labellings with v on 0..3)
#define main near_main
#include "near_end.cpp"
#undef main
static bool some(const Tree&T,function<bool(S&)> ok,bool alpha=false){ // a labelling with v within 3 and ok
 int n=T.n;for(int e=0;e<=min(3,n-1);e++){for(int mir=0;mir<1;mir++){S s;s.init(T);s.twins();bool found=false;s.leaf=[&]{if(ok(s))found=true;return found;};uint64_t nr=0;
   if(n==1){s.lab[0]=0;return ok(s);} s.put(0,e,nr);s.go(n-1);if(found)return true;}}return false;}
static int gapk(const Tree&T){int n=T.n;for(int k=0;;k++){bool d=some(T,[&](S&s){for(int h=0;h<n-1;h++){int miss=0;for(int i=1;i<n;i++){int a=s.lab[i],q=s.lab[T.par[i]];if(!(min(a,q)<=h&&max(a,q)>h))miss++;}if(miss<=k)return true;}return false;});if(d)return k;}}
int main(int argc,char**argv){int N=atoi(argv[1]);
 if(argc>2){for(int k=3;k<=N;k++){vector<signed char>L{1};for(int i=0;i<k;i++){L.push_back(2);L.push_back(3);}Tree T=mk(L.data(),L.size());printf("spider %d legs of 2: least arcs not above the gap %d\n",k,gapk(T));fflush(stdout);}return 0;}const char*nm="bcdf";map<char,string>first;map<char,long>fails;int worstk[40]={0};long efail=0;string efirst;
 for(int n=2;n<=N;n++){Gen g(n);long f[4]={0};int kmax=0;string kwit;long en=0;
  do{Tree T=mk(g.L,n);int S_[40];for(int i=0;i<n;i++)S_[i]=sz(T,i);
   // depth from v
   int dep[40]={0},md=0;for(int i=1;i<n;i++){dep[i]=dep[T.par[i]]+1;md=max(md,dep[i]);}
   int big=-1;for(int c:T.kid[0])if(big<0||S_[c]>S_[big])big=c;
   bool b=some(T,[&](S&s){for(int i=1;i<n;i++)if(abs(s.lab[i]-s.lab[T.par[i]])==n-1){int p=T.par[i];return i==0||p==0||T.par[i]==0||T.par[p]==0;}return false;});
   bool c=some(T,[&](S&s){int v=s.lab[0];for(int u=1;u<n;u++)if(dep[u]==md){if(v<=3&&s.lab[u]>=n-4)return true;if(v>=n-4&&s.lab[u]<=3)return true;}return false;});
   int k=0;for(;;k++){bool d=some(T,[&](S&s){for(int h=0;h<n-1;h++){int miss=0;for(int i=1;i<n;i++){int a=s.lab[i],q=s.lab[T.par[i]];if(!(min(a,q)<=h&&max(a,q)>h))miss++;}if(miss<=k)return true;}return false;});if(d)break;}
   bool ff=some(T,[&](S&s){uint64_t m=0;for(int i=big;i<big+S_[big];i++)m|=1ull<<s.lab[i];return __builtin_popcountll(m&~(m<<1))<=2;});
   bool r[4]={b,c,true,ff};
   for(int j=0;j<4;j++)if(j!=2&&!r[j]){f[j]++;fails[nm[j]]++;if(!first.count(nm[j]))first[nm[j]]=code(T,0,-1,-1)+" n="+to_string(n);}
   if(k>kmax){kmax=k;kwit=code(T,0,-1,-1);}
   // (e)
   if(n<=N){AT.clear();doA(T);M m=AT[code(T,0,0,-1)];if(m.any()){bool ok=false;for(int t=0;t<16;t++)for(int d=0;d<16;d++)if(m[16*t+d]&&(t<=3||d<=3))ok=true;if(!ok){en++;if(efirst.empty())efirst=code(T,0,-1,-1)+" n="+to_string(n);}}}
  }while(n>2&&g.next());
  printf("n=%d fail b=%ld c=%ld f=%ld e=%ld  d: worst k=%d %s\n",n,f[0],f[1],f[3],en,kmax,kwit.c_str());fflush(stdout);}
 for(auto&p:first)printf("first fail %c: %s\n",p.first,p.second.c_str());if(!efirst.empty())printf("first fail e: %s\n",efirst.c_str());}
