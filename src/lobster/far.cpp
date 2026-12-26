// far.cpp: one step of the induction, size by size. For n in N1..N2 it checks
//   S(n): first step on p <= 2, last step on q >= mu(n): met by every word with n nodes, unless parity excludes it,   mu(n) = floor(num*n/den) - C,
// assuming only the dump of induct (sizes <= B) and S(m) for B < m < n. Long pieces are used through S and its reversal and inside-out form only.
// The adversary is the same as in induct.cpp (paths of size counts; words of T followed exactly). Any cut that works is enough.
// TAIL=1: words of T with the body 2 0 2 0 .. (TAIL=2: all words of T) longer than B are taken to meet every allowed pair outside the corner (a hypothesis).
// usage: far DUMP B num den C N1 N2
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static int FT=getenv("FULLT")?atoi(getenv("FULLT")):0;static int TAIL=getenv("TAIL")?atoi(getenv("TAIL")):0;static int B,num_,den_,C_;static int MU[400];static int mu(int n){return MU[n]>=0?MU[n]:num_*n/den_-C_;}
struct Node{string w;int n,gl,go;bool same;int to[3]={-1,-1,-1};vector<vector<char>> ok;}; // ok[p][a]: small: available; big: not parity-excluded
static vector<Node> T;static map<string,int> tid;static vector<vector<int>> Tn;static vector<vector<U>> R[2][70];static bool ex[2][70][70];
static vector<vector<char>> partab(const string&w){Tree g(w);int L=w.size(),A=g.sz[0],Z=g.sz[(L-1)&1];vector<vector<char>> m(A,vector<char>(Z,1));for(int p=0;p<A;p++)for(int q=0;q<Z;q++){if((L&1)&&p==q){m[p][q]=0;continue;}Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(g.reason(d)==1)m[p][q]=0;}return m;}
static int nodes(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
// long piece: near end on a of A places, far end on b of Z places
static bool big(int n,int a,int A,int b,int Z){int m=mu(n);int a2=A-1-a,b2=Z-1-b;return (a<=2&&b>=m)||(b<=2&&a>=m)||(a2<=2&&b2>=m)||(b2<=2&&a2>=m);}
int main(int c,char**v){memset(MU,-1,sizeof MU);bool best=getenv("BEST");B=atoi(v[2]);num_=atoi(v[3]);den_=atoi(v[4]);C_=atoi(v[5]);int N1=atoi(v[6]),NM=atoi(v[7]);
 for(int s=0;s<2;s++)for(auto&x:R[s])x.resize(70);
 map<string,vector<U>> tr0;{ifstream in(v[1]);string line;while(getline(in,line)){istringstream is(line);string k;is>>k;if(k=="C"){int s,G,H;is>>s>>G>>H>>hex;U x;if(G+H>B)continue;ex[s][G][H]=1;while(is>>x)R[s][G][H].push_back(x);}else{string w;is>>w>>hex;U x;while(is>>x)tr0[w].push_back(x);}}}
 set<string> F,full;vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 vector<string> cand;{set<string> cs;for(int body=0;body<3;body++)for(auto&a:en)for(auto&b:en)for(int k=1;;k++){string m;for(int i=0;i<k;i++)m+=body==0?'1':((i+body)&1?'2':'0');string w=a+m+b;int n=nodes(w);if(n>NM)break;if(w.find("000")!=string::npos||n<5)continue;cs.insert(w);if(FT&&body&&k>=4)full.insert(w);}cand.assign(cs.begin(),cs.end());}
 // the family: some demand with the first step within 3 of an extreme place is parity-excluded (enough: by D the other places repeat with period 2)
 {vector<char> f(cand.size(),0);atomic<int> nx(0);vector<thread> h;for(int k=0;k<4;k++)h.emplace_back([&]{for(;;){int i=nx++;if(i>=(int)cand.size())return;const string&w=cand[i];Tree g(w);int L=w.size(),A=g.sz[0],Z=g.sz[(L-1)&1];set<int> P,Q;for(int j=0;j<4;j++){P.insert(min(j,A-1));P.insert(max(0,A-1-j));Q.insert(min(j,Z-1));Q.insert(max(0,Z-1-j));}for(int p:P)for(int q:Q){if((L&1)&&p==q)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(g.reason(d)==1){f[i]=1;break;}}}});for(auto&x:h)x.join();for(size_t i=0;i<cand.size();i++)if(f[i])F.insert(cand[i]);for(auto&w:full)F.insert(w);}
 Tn.resize(NM+1);{set<string> P;for(auto&w:F)for(size_t k=1;k<=w.size();k++)P.insert(w.substr(0,k));for(char l='0';l<'3';l++)P.insert(string(1,l));for(auto&w:P){Node x;x.w=w;Tree g(w);x.n=g.n;x.gl=g.sz[(w.size()-1)&1];x.go=g.n-x.gl;x.same=w.size()&1;tid[w]=T.size();Tn[x.n].push_back(T.size());T.push_back(x);}for(auto&x:T)for(int l=0;l<3;l++){auto it=tid.find(x.w+char('0'+l));if(it!=tid.end())x.to[l]=it->second;}}
 {atomic<int> nx(0);vector<thread> h;for(int k=0;k<4;k++)h.emplace_back([&]{for(;;){int i=nx++;if(i>=(int)T.size())return;Node&x=T[i];if(x.n>B){x.ok=partab(x.w);continue;}auto it=tr0.find(x.w);int A=x.same?x.gl:x.go;x.ok.assign(A,vector<char>(x.gl,0));if(it==tr0.end()){if(!FT)abort();auto pm=partab(x.w);bool tl=TAIL&&x.n>25&&(x.w.find("2020")!=string::npos||x.w.find("0202")!=string::npos);for(int p=0;p<A;p++)for(int q=0;q<x.gl;q++){bool cor=(p<4&&q<4)||(A-1-p<4&&x.gl-1-q<4)||(min(p,q)>2&&min(A-1-p,x.gl-1-q)>2);x.ok[p][q]=pm[p][q]&&((tl&&!cor)||(ex[x.same][x.gl][x.go]&&(R[x.same][x.gl][x.go][p]>>q&1)));if(x.same&&p==q)x.ok[p][q]=0;}continue;}for(int p=0;p<A;p++)for(int q=0;q<x.gl;q++)x.ok[p][q]=it->second[p]>>q&1;}});for(auto&x:h)x.join();}
 printf("family %zu, prefixes %zu, mu = floor(%d n/%d) - %d\n",F.size(),T.size(),num_,den_,C_);fflush(stdout);
 // available: piece of m nodes given by class (or word xn of T), first on p, last on a
 auto av=[&](int xn,bool same,int G,int H,int p,int a)->bool{int m=G+H,A=same?G:H;if(p<0||p>=A||a<0||a>=G)return false;if(m<=B){if(xn>=0)return T[xn].ok[p][a];return ex[same][G][H]&&(R[same][G][H][p]>>a&1);}if(same&&p==a)return false;if(TAIL&&xn>=0&&(TAIL==2||T[xn].w.find("2020")!=string::npos||T[xn].w.find("0202")!=string::npos)){int r=4;bool cor=(p<r&&a<r)||(A-1-p<r&&G-1-a<r);if(!cor&&T[xn].ok[p][a]&&(min(p,a)<=2||min(A-1-p,G-1-a)<=2))return true;}return big(m,p,A,a,G)&&(xn<0||T[xn].ok[p][a]);};
 for(int n0=best?N1:NM;n0<=NM;n0++){int lo_=best?n0:N1;atomic<int> need(0);vector<array<int,3>> jobs;for(int n=lo_;n<=n0;n++)for(int sm=0;sm<2;sm++)for(int G=(n-1)/3;G<=(2*n+1)/3+1&&G<n;G++)jobs.push_back({n,sm,G});vector<long> asked(NM+1,0),failed(NM+1,0);vector<string> exa(NM+1);atomic<int> nx(0);mutex mu_;
 auto work=[&]{typedef array<array<unsigned char,3>,2> C6;vector<vector<C6>> rc(NM+2,vector<C6>(NM+2));vector<char> tr(T.size());for(;;){int id=nx++;if(id>=(int)jobs.size())return;int n=jobs[id][0],sm=jobs[id][1],G=jobs[id][2],H=n-G,A=sm?G:H;long as=0,fa=0;string e;
   auto clr=[&]{for(int a=0;a<=G;a++)for(int b=0;b<=H;b++)rc[a][b]=C6{};};
   auto step=[&](int g,int h,int s,int z){for(int l=0;l<3;l++){int nz=l?0:z+1;if(nz>2)continue;int g2=g+(s==0?1+(l==2):l>=1),h2=h+(s==1?1+(l==2):l>=1);if(g2>G||h2>H)continue;rc[g2][h2][s][nz]=1;}};
   clr();step(0,0,sm?0:1,0);for(int t=1;t<n;t++)for(int g=max(0,t-H);g<=min(t,G);g++)for(int s=0;s<2;s++)for(int k=0;k<3;k++)if(rc[g][t-g][s][k])step(g,t-g,1-s,k);{auto&z=rc[G][H][0];if(!(z[0]|z[1]|z[2]))continue;}
   for(int p=0;p<=2&&p<A;p++)for(int q=G-1;q>=(best?(int)need:max(0,mu(n)));q--){if(sm&&p==q)continue;as++;
     // cut with x = (g,h), last step of x on side s (0 = G); y read backwards starts on G, ends on side 1-s
     auto good=[&](int xn,int yn,int g,int h,int s){int c=q-g;if(c<0||c>=G-g)return false;int P=s?h:g,Po=s?g:h,Y=s?G-g:H-h,Yo=s?H-h:G-g;bool xs=s==(sm?0:1),ys=s==1;for(int d=0;d<P&&d<Y;d++)if(av(yn,ys,Y,Yo,c,d)&&av(xn,xs,P,Po,p,P-1-d))return true;return false;};
     auto rest=[&](int xn,int g,int h,int s,int yn)->bool{const string&yy=T[yn].w;int k=yy.size();int x=xn;bool st=g+h==0;while(k>0){if(!st&&good(x,tid.at(yy.substr(0,k)),g,h,s))return true;int l=yy[k-1]-'0';s=st?(sm?0:1):1-s;g+=s==0?1+(l==2):l>=1;h+=s==1?1+(l==2):l>=1;if(st)x=tid.at(string(1,char('0'+l)));else if(x>=0)x=T[x].to[l];st=false;k--;}
       if(x>=0){Demand d;Tree t(T[x].w);d.add(t.sp[0],p);d.add(t.sp.back(),q);if(t.reason(d)==1)return true;}return false;};
     bool win=true;string why;
     for(int yn:Tn[n]){const Node&Y=T[yn];if(Y.same!=(bool)sm)continue;Tree t(Y.w);if(t.sz[0]!=G)continue;if(!rest(-1,0,0,0,yn)){win=false;why="word "+string(Y.w.rbegin(),Y.w.rend());break;}}
     if(win){clr();fill(tr.begin(),tr.end(),0);auto tstep=[&](int xn,int g,int h,int s,int z){for(int l=0;l<3;l++){if(!l&&z>=2)continue;int to=xn<0?-1:T[xn].to[l];int g2=g+(s==0?1+(l==2):l>=1),h2=h+(s==1?1+(l==2):l>=1);if(g2>G||h2>H)continue;if(to>=0)tr[to]=1;else rc[g2][h2][s][l?0:z+1]=1;}};
      for(char l='0';l<'3';l++){int x=tid.at(string(1,l));int s=sm?0:1;int a=1+(l=='2'),b=l>='1';if((s?b:a)<=G&&(s?a:b)<=H)tr[x]=1;}
      for(int t=1;t<n&&win;t++){auto handle=[&](int xn,int g,int h,int s,int zm){int us=1-s,uu=us?H-h:G-g;for(int yn:Tn[n-t]){const Node&Y=T[yn];if(Y.gl!=uu||Y.same!=(us==0))continue;if(!rest(xn,g,h,s,yn)){win=false;why="x "+(xn>=0?T[xn].w:"("+to_string(g)+","+to_string(h)+")")+" y "+string(Y.w.rbegin(),Y.w.rend());return;}}if(good(xn,-1,g,h,s))return;for(int k=0;k<3;k++)if(zm>>k&1)tstep(xn,g,h,1-s,k);};
        for(int xn:Tn[t])if(tr[xn]){const Node&X=T[xn];int s=((X.w.size()-1)&1)?(sm?1:0):(sm?0:1);int g=s?X.go:X.gl;int z=0;for(int i=X.w.size()-1;i>=0&&X.w[i]=='0';i--)z++;handle(xn,g,t-g,s,1<<min(z,2));if(!win)break;}
        for(int g=max(0,t-H);g<=min(t,G)&&win;g++)for(int s=0;s<2&&win;s++){auto&z=rc[g][t-g][s];int m=z[0]|z[1]<<1|z[2]<<2;if(m)handle(-1,g,t-g,s,m);}}}
     if(!win&&best){int o=need;while(o<q+1&&!need.compare_exchange_weak(o,q+1));lock_guard<mutex> l(mu_);if(q+1>=need)exa[n]="sm"+to_string(sm)+" G"+to_string(G)+" p"+to_string(p)+" q"+to_string(q)+" "+why;break;}
     if(!win){fa++;if(e.empty())e="sm"+to_string(sm)+" G"+to_string(G)+" p"+to_string(p)+" q"+to_string(q)+" "+why;}}
   lock_guard<mutex> l(mu_);asked[n]+=as;failed[n]+=fa;if(exa[n].empty())exa[n]=e;}};
 vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work);for(auto&x:h)x.join();if(best){MU[n0]=need;printf("n=%d first good place %d (%.3f n)  stuck: %s\n",n0,MU[n0],MU[n0]/(double)n0,exa[n0].c_str());fflush(stdout);continue;}
 for(int n=N1;n<=NM;n++)printf("n=%d mu=%d asked %ld failed %ld %s\n",n,mu(n),asked[n],failed[n],exa[n].c_str());}}
