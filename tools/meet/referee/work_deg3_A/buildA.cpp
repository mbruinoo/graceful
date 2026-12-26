// builds whole labellings by following the argument, and tests each from the definition
// buildA seed words nmin nmax kind perword secs pieces... ; kind 0 random letters, 1 long regular runs between awkward ends, 2 mixtures of runs
#include "base.h"
#include "exact.h"
typedef vector<int> V;
static bool solveG(const G&g,vector<pair<int,int>>req,V&out,mt19937&){Ex E(g,40000000);E.limit=400000;for(auto&r:req){if(r.second<0||r.second>=g.cnt[g.side[r.first]])return false;if(E.S.fix[r.first]>=0&&E.S.fix[r.first]!=r.second)return false;E.S.require(r.first,r.second);}if(!E.rec(0))return false;out=E.S.pl;for(int v=0;v<g.n;v++)if(out[v]<0)out[v]=E.S.fix[v];return true;}
static map<string,V> memo;static mutex mm;
static bool piece(const string&key,const G&g,vector<pair<int,int>>req,V&o,mt19937&rg){{lock_guard<mutex>l(mm);auto it=memo.find(key);if(it!=memo.end()){o=it->second;return true;}}if(!solveG(g,req,o,rg))return false;lock_guard<mutex>l(mm);memo[key]=o;return true;}
static atomic<u64> nb{0},nc{0},nd{0},fail{0};
static set<string> badset;
static bool build0(const W&w,int p,int q,V&o,mt19937&rg);
static bool build(const W&w,int p,int q,V&o,mt19937&rg){string k;if(w.size()<40){k=W2S(w)+"/"+to_string(p)+"/"+to_string(q);lock_guard<mutex>l(mm);if(badset.count(k))return false;}bool r=build0(w,p,q,o,rg);if(!r&&k.size()){lock_guard<mutex>l(mm);badset.insert(k);}return r;}
// random blocks searched on the spot, rest in the tables
static bool seekb(const W&w,int p,int q,V&o,mt19937&rg){int L=w.size(),n=nodes(w);for(int t=0;t<400;t++){int i=1+rg()%(L-2),j=1+rg()%(L-1);if(i+j>=L)continue;W x(w.begin(),w.begin()+i),M(w.begin()+i,w.end()-j),y(w.end()-j,w.end());int m=nodes(M);if(m>TB.N||n-m>30)continue;G h;auto X=h.strand(x,0);auto Y=h.strand(y,(L-j)&1);if(p>=h.cnt[0]||q>=h.cnt[h.side[Y.second]]||X.first==Y.second)continue;Sol S(h);S.rng=&rg;S.limit=2000<<(t/80);S.require(X.first,p);S.require(Y.second,q);int ra=-1,rb=-1;V u;S.leaf=[&]{int a=h.cnt[h.side[X.second]]-1-S.pl[X.second],b=h.cnt[h.side[Y.first]]-1-S.pl[Y.first];for(int v=0;v<2;v++){int c=a-(v==0),d=b-(v==1);if(c>=0&&d>=0&&TB.get(&w[i],L-i-j,m,c,d)){ra=c;rb=d;u=S.pl;return true;}}return false;};S.run();if(ra<0)continue;V z;if(!build(M,ra,rb,z,rg))continue;G g;g.strand(w,0);int nx=nodes(x);o.assign(u.begin(),u.begin()+nx);for(size_t k=0;k<z.size();k++)o.push_back(z[k]+h.cnt[g.side[nx+k]]);o.insert(o.end(),u.begin()+nx,u.end());nb++;return true;}return false;}
static bool build0(const W&w,int p,int q,V&o,mt19937&rg){int L=w.size(),n=nodes(w);G g;auto fl=g.strand(w,0);
 if(p>q||p>4){ // read backwards (only when the last end is the low one)
  if(q<p){W r=rev(w);V z;if(!build(r,q,p,z,rg))return false;G h;h.strand(r,0);/* node order: spine letter blocks reversed */V st;int c=0;for(u8 x:r){st.push_back(c);c+=NN[x];}o.assign(n,0);int v=0;for(int i=0;i<L;i++){int s=st[L-1-i];for(int k=0;k<NN[w[i]];k++)o[v++]=z[s+k];}return true;}return false;}
 if(n<=26){nd++;return solveG(g,{{fl.first,p},{fl.second,q}},o,rg);}
 vector<int>sL(L+1,0),c0(L+1,0),c1(L+1,0);for(int i=0;i<L;i++){sL[i+1]=sL[i]+NN[w[i]];int s=i&1;c0[i+1]=c0[i]+(s?OO[w[i]]:CC[w[i]]);c1[i+1]=c1[i]+(s?CC[w[i]]:OO[w[i]]);}int sg=(L&1)?0:1;
 struct T{int t,i,j,a,b,v,r;};vector<T>cand;
 auto okr=[&](int i,int l,int m,int a,int b){return (m<=TB.N&&TB.get(&w[i],l,m,a,b))||(m>=27&&a<=7&&stmt(&w[i],l,m,a,b));};
 for(int i=1;i<L&&sL[i]<=27;i++){auto it=CT.M.find(W2S(W(w.begin(),w.begin()+i)));if(it==CT.M.end())continue;int G0=sg?c1[i]:c0[i];if(q<G0)continue;for(int d=0;d<8;d++)if(it->second[p]>>d&1)if(okr(i,L-i,n-sL[i],d,q-G0))cand.push_back({1,i,0,d,0,0,(int)(rg()%1000)});}
 for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=sL[i]+n-sL[L-j];if(k>PC.maxk)break;if(n-k<6)break;Rec*e=PC.find(Pieces::K(sL[i],n-sL[L-j],RK.rank(&w[0],i,sL[i]),RK.rank(&w[L-j],j,n-sL[L-j]),sg));if(!e)continue;for(u32 z=0;z<e->n;z++){u16 cd=PC.codes[e->off+z];if((cd&7)!=p||(cd>>3&31)!=q)continue;for(int v=0;v<2;v++){int a=(cd>>8&15)-(v==0),b=(cd>>12)-(v==1);if(a>=0&&b>=0&&okr(i,L-i-j,n-k,a,b))cand.push_back({0,i,j,cd>>8&15,cd>>12,v,(int)(rg()%1000)});}}}
 if(getenv("DBG")&&w.size()<200)fprintf(stderr,"%s %d %d n%d cand %zu\n",W2S(w).c_str(),p,q,n,cand.size());
 sort(cand.begin(),cand.end(),[](const T&a,const T&b){return a.r<b.r;});int tries=0;
 for(auto&c:cand){if(++tries>400)break;if(c.t==1){W x(w.begin(),w.begin()+c.i),y(w.begin()+c.i,w.end());G h;auto f=h.strand(x,0);int P=h.cnt[h.side[f.second]];int G0=sg?c1[c.i]:c0[c.i];V u,z;if(!piece("C"+W2S(x)+to_string(p)+"/"+to_string(c.a),h,{{f.first,p},{f.second,P-1-c.a}},u,rg))continue;nc++;if(!build(y,c.a,q-G0,z,rg))continue;o=u;for(int v:z)o.push_back(v);int off[2]={c0[c.i],c1[c.i]};for(int v=h.n;v<n;v++)o[v]+=off[g.side[v]];return true;}
  W x(w.begin(),w.begin()+c.i),M(w.begin()+c.i,w.end()-c.j),y(w.end()-c.j,w.end());G h;auto X=h.strand(x,0);auto Y=h.strand(y,(L-c.j)&1);V u,z;int SA=h.cnt[h.side[X.second]],SB=h.cnt[h.side[Y.first]];if(!piece("B"+W2S(x)+"/"+W2S(y)+to_string(sg)+"/"+to_string(p)+"/"+to_string(q)+"/"+to_string(c.a)+"/"+to_string(c.b),h,{{X.first,p},{Y.second,q},{X.second,SA-1-c.a},{Y.first,SB-1-c.b}},u,rg))continue;nb++;if(!build(M,c.a-(c.v==0),c.b-(c.v==1),z,rg))continue;
  int nx=sL[c.i],nM=z.size();o.assign(u.begin(),u.begin()+nx);for(int k=0;k<nM;k++)o.push_back(z[k]+h.cnt[g.side[nx+k]]);o.insert(o.end(),u.begin()+nx,u.end());return true;}
 if(n<=48)return seekb(w,p,q,o,rg)||(nd++,solveG(g,{{fl.first,p},{fl.second,q}},o,rg));
 return false;}
int main(int c,char**v){sides();int seed=atoi(v[1]),N=atoi(v[2]),lo=atoi(v[3]),hi=atoi(v[4]),kind=atoi(v[5]),per=atoi(v[6]),secs=atoi(v[7]);for(int i=8;i<c;i++){string a=v[i];if(a[0]=='C')CT.load(a.c_str()+2);else if(a[0]=='T'){TB.load(a.c_str()+2);cutsfromtab(23);}else PC.load(a.c_str()+2,28);}
 if(getenv("DBG")){mt19937 rg(1);string z=getenv("DBG");istringstream s(z);string x;int p,q;s>>x>>p>>q;V o;printf("%d\n",(int)build(S2W(x),p,q,o,rg));return 0;}
 atomic<u64>ok{0},ex{0},bad{0},wd{0};mutex mu;auto t0=chrono::steady_clock::now();par(N,4,[&](int,u64 a0,u64){if(chrono::steady_clock::now()-t0>chrono::seconds(secs))return;mt19937 rg(seed*1000003+a0);W w;int tgt=lo+rg()%(hi-lo+1);
  static const char*U[]={"1","3","20","13","001","003","002","1002","30","10","2","31300","0013","3001","2003"};auto add=[&](const string&s){for(char ch:s){int l=ch-'0';if(!l&&w.size()>1&&!w.back()&&!w[w.size()-2])l=1+rg()%3;w.push_back(l);}};
  auto rl=[&](int k){for(int i=0;i<k;i++)add(string(1,char('0'+rg()%4)));};
  if(kind==0)while(nodes(w)<tgt)add(string(1,char('0'+rg()%4)));
  else if(kind==1){rl(rg()%5);string u=U[rg()%15];if(rg()%2){while(nodes(w)<tgt)add(u);}else{int m=rg()%3;int z=rg()%2;while(nodes(w)<tgt)add(m==0?(rg()%2?"1":"3"):m==1?(z^=1,z?"2":"0"):u);}rl(rg()%5);}
  else while(nodes(w)<tgt){string u=U[rg()%15];int k=1+rg()%12;while(k--)add(u);}
  G g;auto fl=g.strand(w,0);int n=g.n,A=g.cnt[0],B=g.cnt[g.side[fl.second]];(void)A;vector<pair<int,int>>P;for(int p=0;p<5;p++)for(int q=0;q<B;q++)if(inD(p,q,w.size()&1))P.push_back({p,q});shuffle(P.begin(),P.end(),rg);wd++;int cnt=0;
  for(auto&pq:P){if(cnt>=per||chrono::steady_clock::now()-t0>chrono::seconds(secs))break;if(exclG(w,pq.first,pq.second)){ex++;continue;}cnt++;V o;bool b=build(w,pq.first,pq.second,o,rg);if(b&&(!good(g,o)||o[fl.first]!=pq.first||o[fl.second]!=pq.second)){lock_guard<mutex>l(mu);printf("WRONG %s\n",W2S(w).c_str());exit(1);}if(b)ok++;else{fail++;lock_guard<mutex>l(mu);printf("NOT BUILT %s %d %d (%d nodes)\n",W2S(w).c_str(),pq.first,pq.second,n);}}},1);
 printf("kind %d words %lu built and tested %lu not built %lu excluded %lu; blocks %lu cuts %lu direct %lu\n",kind,wd.load(),ok.load(),fail.load(),ex.load(),nb.load(),nc.load(),nd.load());}
