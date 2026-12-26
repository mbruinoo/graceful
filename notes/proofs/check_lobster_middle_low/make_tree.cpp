// one stack for all endings: M lowest, core (beginning X + end Y) above it, N on top. Reads letters where needed.
// usage: tree H < hstarts.txt | tree G < gstarts.txt     env BUD core budget, DEP max depth. Output tree to stdout, summary to stderr
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef string S;
static int nd(int l,int sp,int sd){return sp==sd?1+(l==2):l>0;}
static array<int,2> cn(const S&w,int s){array<int,2> z{0,0};for(char c:w){z[0]+=nd(c-'0',s,0);z[1]+=nd(c-'0',s,1);s^=1;}return z;}
static bool legal(const S&w){for(const char*r:{"000","111111","202020","020202"})if(w.find(r)!=S::npos)return false;return true;}
static bool low(int p,int q,bool same){int a=min(p,q),b=max(p,q);return a>=0&&a<=4&&(a||b>=5)&&!(same&&p==q);}
static long BUD=200000;static int CMAX=22;
struct Hit{int g,n0,d1,d2,m;vector<int> f;};
struct Co{vector<int> par,side,f;int c[2]={0,0},n,ex,fy,ln,i0,t,v,sg,s;unsigned us=0,u[2]={0,0};long bud=BUD;Hit h;
 void add(const S&w,int s){int last=-1;for(char ch:w){int a=par.size();par.push_back(last);side.push_back(s);c[s]++;last=a;if(ch>'0'){par.push_back(a);side.push_back(1-s);c[1-s]++;}if(ch=='2'){par.push_back(a+1);side.push_back(s);c[s]++;}s^=1;}ln=last;}
 Co(const S&X,const S&Y,int i0,int t,int s):i0(i0),t(t),s(s){add(X,0);ex=ln;sg=side[ex];fy=par.size();int s0=(Y.size()&1)?1:0;v=1-s0;add(Y,s0);n=par.size();f.assign(n,-1);}
 bool test(){int m=0;while(us>>m&1)m++;int hh=f[fy],e=f[ex];auto ok=[&](int g,int n0,int d1,int d2){if(!low(g,n0,(1-sg)==s)||!low(d1,d2,(1-s)==v))return false;h={g,n0,d1,d2,m,f};return true;};
  int g=c[sg]-1-e;for(int n0=0;n0<=9;n0++){if(ok(g,n0,c[s]+n0,hh-m-1)||ok(g,n0,c[s]+n0-1-m,hh))return true;}g=m-c[1-sg]-e;if(g>=0)for(int d1=0;d1<=5;d1++)if(ok(g,c[1-s]+d1,d1,hh))return true;return false;}
 bool go(int i){if(i==n)return test();if(--bud<0)return false;int s=side[i],lo=0,hi=c[s]-1;if(i==0)lo=hi=i0;if(i==ln)lo=hi=t;for(int x=lo;x<=hi;x++){if(u[s]>>x&1||(s==1&&x==t&&i!=ln)||(s==0&&x==i0&&i))continue;int g=-1;if(par[i]>=0){g=f[par[i]]+x;if(g>n-2||us>>g&1)continue;us|=1u<<g;}u[s]|=1u<<x;f[i]=x;if(go(i+1))return true;u[s]&=~(1u<<x);if(g>=0)us&=~(1u<<g);if(bud<0)return false;}return false;}};
static unordered_map<S,shared_ptr<Hit>> memo[64];static mutex mm[64];
static shared_ptr<Hit> core(const S&X,const S&Y,int i0,int t,int s){S k=X+"/"+Y+"/"+to_string(i0)+"/"+to_string(t)+"/"+to_string(s);int z=hash<S>()(k)%64;{lock_guard<mutex> l(mm[z]);auto it=memo[z].find(k);if(it!=memo[z].end())return it->second;}
 Co q(X,Y,i0,t,s);shared_ptr<Hit> r;if(i0>=0&&t>=0&&i0<q.c[0]&&t<q.c[1]&&q.n<=CMAX&&q.go(0))r=make_shared<Hit>(q.h);lock_guard<mutex> l(mm[z]);memo[z][k]=r;return r;}
struct St{S X,Fr,Wf,We,R;int sI,sJ,da,db;bool heavy;};
static bool dead(const St&s){return !legal(s.X)||!legal(s.Fr+s.Wf)||!legal(s.We+s.R);}
static bool closes(const St&s,S*o){S Fn=s.Fr+s.Wf,En=s.We+s.R;for(int lx=1;lx<=(int)s.X.size();lx++)for(int c3=0;c3<(int)En.size();c3++)for(int c2=0;c2<=(int)Fn.size();c2++){
  int fr=s.Fr.size(),we=s.We.size(),a=s.da,b=s.db;auto ad=[&](array<int,2> z,int k){a+=k*z[0];b+=k*z[1];};if(c2<fr)ad(cn(Fn.substr(c2,fr-c2),(s.sI+fr-c2)&1),1);else ad(cn(Fn.substr(fr,c2-fr),s.sI),-1);
  if(c3<we)ad(cn(En.substr(c3,we-c3),(s.sJ+we-1-c3)&1),-1);else ad(cn(En.substr(we,c3-we),1-s.sJ),1);
  if(a>0||b>0)continue;int fm=(s.sI+c2+fr)&1;auto h=core(s.X.substr(0,lx),En.substr(c3),-a,-b,1-fm);if(!h)continue;if(o){stringstream t;t<<"L "<<lx<<" "<<c2-fr<<" "<<c3-we<<" "<<h->g<<" "<<h->n0<<" "<<h->d1<<" "<<h->d2<<" ";for(int x:h->f)t<<char(x<10?'0'+x:'a'+x-10);*o=t.str();}return true;}return false;}
static St kid(const St&s,int z,char c){St t=s;if(z==0)t.X+=c;else if(z==1)t.Fr=c+t.Fr;else if(z==2)t.Wf+=c;else t.We=c+t.We;return t;}
static bool solve(const St&s,int d,vector<S>&o){if(dead(s)){o.push_back("X");return true;}S l;if(closes(s,&l)){o.push_back(l);return true;}if(!d)return false;
 for(int z=0;z<4;z++){size_t k=o.size();o.push_back("S"+to_string(z));bool ok=true;for(char c:{'0','2','1'}){St t=kid(s,z,c);if(!dead(t)&&d==1&&!closes(t,0)){ok=false;break;}}for(char c='0';c<'3'&&ok;c++)ok=solve(kid(s,z,c),d-1,o);if(ok)return true;o.resize(k);}return false;}
int main(int c,char**v){if(getenv("CMAX"))CMAX=atoi(getenv("CMAX"));if(getenv("BUD"))BUD=atol(getenv("BUD"));int D=getenv("DEP")?atoi(getenv("DEP")):4;vector<pair<S,St>> J;
 if(v[1][0]=='H'){int a,b,d,e;S L,E,R;while(cin>>a>>b>>d>>e>>L>>E>>R){if(R=="-")R="";St s{"","",L,E,R,a,b,d,e,true};stringstream t;t<<"H "<<a<<" "<<b<<" "<<d<<" "<<e<<" "<<L<<" "<<E<<" "<<(R.size()?R:"-");J.push_back({t.str(),s});}}
 else {S y;int t,sI;while(cin>>y>>t>>sI){int s0=y.size()&1;St s{"","","","",y,sI,1-s0,0,-t,false};stringstream o;o<<"G "<<y<<" "<<t<<" "<<sI;J.push_back({o.str(),s});}}
 vector<vector<S>> O(J.size());vector<int> dep(J.size(),-1);atomic<size_t> nx{0};vector<thread> T;for(int k=0;k<4;k++)T.emplace_back([&]{for(size_t i;(i=nx++)<J.size();)for(int d=0;d<=D;d++){O[i].clear();if(solve(J[i].second,d,O[i])){dep[i]=d;break;}}});for(auto&t:T)t.join();
 map<int,int> H;long L=0,X=0;for(size_t i=0;i<J.size();i++){H[dep[i]]++;printf("%s\n",J[i].first.c_str());if(dep[i]<0){puts("OPEN");static int k=0;if(k++<8)fprintf(stderr,"open %s\n",J[i].first.c_str());}else for(auto&x:O[i]){puts(x.c_str());L+=x[0]=='L';X+=x[0]=='X';}}
 fprintf(stderr,"cases %zu leaves %ld dead %ld; depth:",J.size(),L,X);for(auto&[a,b]:H)fprintf(stderr," %d:%d",a,b);fprintf(stderr,"\n");}
