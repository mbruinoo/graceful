// Spine automaton with certificate.   usage: spine OUT N START letter ..      N = most nodes in a ring, START = bits of the slots allowed for x1
// The seeds are fixed; with OMP_NUM_THREADS=1 the table is the same on every run. With more threads the order of the work, and so the table, changes.
// env: TR restarts (default 60), LIM search nodes per restart (3000), T seconds
// A tree of the class: spine x1 .. xk of any length, xi carries the bush of its letter. Letter b: exactly the bush b (a rooted tree, its root is the
// spine node).  Letter +b: b and k >= 1 more leaves on the spine node, for every k (one extra leaf y is listed; it must come off alone by rule T1 and lie
// neither below x_first nor between x_last and the throat, so doubling it in place changes neither s nor t).
// Ring: a run of spine nodes with a throat line, first node on slot s BELOW the throat (else the bracket that joins it to the ring before would miss
// the new throat), last node at depth t (nodes between it and the throat).  Closing line: a graceful line of a run, first node on slot s.
// State: cuts (run of letters since the cut, set of depths there). See WRITEUP.md section 2.  Everything found is written to OUT; check.py replays it.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef unsigned char B;typedef vector<signed char> Ln;int N,TR=60,LIM=3000;double TL=1e9;int DM=7;
struct Let{string s;bool plus;int z;};vector<Let>L;
struct Tree{int n,dg[40],nb[40][40],col[40];vector<int>path,hub;
 Tree(const string&w){int prev=-1,c=0;for(char a:w){const string&s=L[(int)a].s;vector<int>st;for(char ch:s)if(ch=='('){dg[c]=0;if(st.empty()){path.push_back(c);hub.push_back(L[(int)a].plus);if(prev>=0)add(prev,c);prev=c;}else add(st.back(),c);st.push_back(c++);}else st.pop_back();if(L[(int)a].plus){dg[c]=0;add(prev,c);c++;}}n=c;cl(0,-1,0);}
 void add(int a,int b){nb[a][dg[a]++]=b;nb[b][dg[b]++]=a;}void cl(int u,int q,int k){col[u]=k;for(int i=0;i<dg[u];i++)if(nb[u][i]!=q)cl(nb[u][i],u,!k);}};
// looks for lines with x_first on slot s; al: with a throat. calls hit(d,line) for new depths d; stops when hit says so. returns true if the search was exhaustive
struct Srch{Tree&t;int s;bool al;function<bool(int,const Ln&)>hit;mt19937_64 g;int n,p,lc;int lab[40],at[40];bool ul[40];long nod,lim;bool cut,stop,exact=false;int got=0;
 Srch(Tree&T,int S,bool A,u_int64_t seed):t(T),s(S),al(A),g(seed){n=t.n;}
 bool freeleaf(int*ps,size_t i){int h=t.path[i],w=t.path.back(),x=lab[w];for(int a=0;a<t.dg[h];a++){int y=t.nb[h][a];if(t.dg[y]!=1||(i&&y==t.path[i-1])||(i+1<t.path.size()&&y==t.path[i+1]))continue;int Y=lab[y],D=abs(Y-lab[h]);if(Y<s)continue;if(al&&(x<p?(Y>x&&Y<p):(Y<x&&Y>=p)))continue;bool k=true;for(int m=1;m<n&&k;m++)if(m!=D)k=(m>D)==(ps[m]<Y&&Y<ps[m]+m);if(k)return true;}return false;}
 void rec(int l){while(l>0&&ul[l])l--;if(++nod>lim){cut=stop=true;return;}if(!l){for(int i=0;i<n;i++)if(lab[i]<0)return;int x=lab[t.path.back()],d=!al?0:x<p?p-1-x:x-p;if(d>DM||got>>d&1)return;int ps[40];for(int u=0;u<n;u++)for(int i=0;i<t.dg[u];i++){int q=t.nb[u][i];if(lab[q]>lab[u])ps[lab[q]-lab[u]]=lab[u];}
   for(size_t i=0;i<t.path.size();i++)if(t.hub[i]&&!freeleaf(ps,i))return;got|=1<<d;if(hit(d,Ln(lab,lab+n)))stop=true,cut=false;return;}
  struct Mv{int a,i,b,j;};Mv mv[800];int M=0,M1=0;for(int i=al?max(0,p-l):0;(i<p||!al)&&i+l<n;i++){int j=i+l,a=at[i],b=at[j];if((a>=0)==(b>=0))continue;int k=a>=0?a:b,e=a>=0?j:i;bool lf=false;for(int q=0;q<t.dg[k];q++){int u=t.nb[k][q];if(lab[u]>=0)continue;if(t.dg[u]==1&&u!=t.path.back()){if(lf)continue;lf=true;}mv[M++]={u,e,-1,0};}}M1=M;
  for(int i=al?max(0,p-l):0;(i<p||!al)&&i+l<n;i++){int j=i+l;if(at[i]>=0||at[j]>=0)continue;for(int u=0;u<n;u++)if(lab[u]<0&&(!al||t.col[u]==lc))for(int q=0;q<t.dg[u];q++){int w=t.nb[u][q];if(lab[w]<0&&M<800)mv[M++]={u,i,w,j};}}
  shuffle(mv,mv+M1,g);shuffle(mv+M1,mv+M,g);
  for(int z=0;z<M&&!stop;z++){auto&m=mv[z];int us[40],k=0;bool ok=true;auto put=[&](int u,int x){lab[u]=x;at[x]=u;for(int q=0;q<t.dg[u]&&ok;q++){int w=t.nb[u][q];if(lab[w]>=0){int d=abs(lab[w]-x);if(ul[d]||d>l||(al&&(min(x,lab[w])>=p||max(x,lab[w])<p))){ok=false;break;}ul[d]=true;us[k++]=d;}}};put(m.a,m.i);if(ok&&m.b>=0)put(m.b,m.j);if(ok)rec(l);while(k)ul[us[--k]]=false;lab[m.a]=-1;at[m.i]=-1;if(m.b>=0)lab[m.b]=-1,at[m.j]=-1;}}
 bool run(){if(s>=n){exact=true;return true;}int c1=0;for(int i=0;i<n;i++)c1+=t.col[i];int r=t.path[0];bool ex[2]={false,false};
  for(int z=0;z<TR+2;z++){lc=al?t.col[r]:z&1;p=lc?c1:n-c1;if(al)ex[!lc]=true;if(al&&s>=p)ex[lc]=true;if(!al)ex[1]=true;if(ex[0]&&ex[1]){exact=true;return true;}if(ex[lc])continue;fill(lab,lab+40,-1);fill(at,at+40,-1);fill(ul,ul+40,false);lab[r]=s;at[s]=r;nod=0;lim=z<2?5*LIM:LIM;cut=stop=false;rec(n-1);if(stop&&!cut)return false;if(!cut)ex[lc]=true;}return true;}};
struct W{string w;int z;B e[8]={},done=0,cl=0,cdone=0,xd=0,xc=0;int att[8]={};map<int,Ln>R,C;vector<int>ch;omp_lock_t k;};static W*TP[20000000];static atomic<int>nT{0};struct{W&operator[](int i){return *TP[i];}}Tr;omp_lock_t CL;
static int neww(const string&w,int z){W*p=new W;p->w=w;p->z=z;p->ch.assign(L.size(),-2);omp_init_lock(&p->k);int i=nT;TP[i]=p;nT=i+1;return i;}
int child(int u,int a){int z=Tr[u].z+L[a].z;if(z>N)return -1;omp_set_lock(&CL);int c=Tr[u].ch[a];if(c==-2)c=Tr[u].ch[a]=neww(Tr[u].w+char(a),z);omp_unset_lock(&CL);return c;}
int RT=1; // a landing needs at least RT more letters; tails of fewer letters are closed from the older cuts
set<int>bad,seen;vector<int>todo;int start;set<string>exc;long srch=0;double t0;
static string nm(const string&w){string s;for(char x:w)s+=(L[(int)x].plus?"+":"")+L[(int)x].s+" ";return s;}
static string st(int M){string s="{";for(int i=0;i<8;i++)if(M>>i&1)s+=char('0'+i);return s+"}";}
bool isbad(int M){if(!M)return true;for(int b:bad)if((M&b)==M)return true;return false;}
int ringset(int u,int bits,int M){W&w=Tr[u];omp_set_lock(&w.k);for(int i=0;i<8;i++)if(bits>>i&1)M|=w.e[i];for(int i=0;i<8&&isbad(M);i++)if((bits>>i&1)&&!(w.done>>i&1)){Tree t(w.w);Srch q(t,i,true,u*64ull+i+1000003ull*w.att[i]++);q.got=w.e[i];
  #pragma omp atomic
  srch++;
  q.hit=[&](int d,const Ln&l){w.e[i]|=1<<d;w.R[i*8+d]=l;M|=1<<d;return !isbad(M);};if(q.run())w.done|=1<<i;if(q.exact)w.xd|=1<<i;}omp_unset_lock(&w.k);return M;}
bool closes(int u,int bits){W&w=Tr[u];bool r=false;omp_set_lock(&w.k);for(int i=0;i<8&&!r;i++)if(bits>>i&1){if(w.e[i]||w.cl>>i&1)r=true;else if(!(w.cdone>>i&1)){Tree t(w.w);Srch q(t,i,false,u*64ull+i);
  #pragma omp atomic
  srch++;
  q.hit=[&](int d,const Ln&l){w.cl|=1<<i;w.C[i]=l;r=true;return true;};q.run();w.cdone|=1<<i;if(q.exact)w.xc|=1<<i;}}omp_unset_lock(&w.k);return r;}
typedef vector<pair<int,int>>St;
bool tails(const St&s,int k){if(!k)return true;for(size_t a=0;a<L.size();a++){St t;for(auto&c:s){int u=child(c.first,a);if(u>=0)t.push_back({u,c.second});}bool c=false;for(auto it=t.rbegin();it!=t.rend()&&!c;++it){W&w=Tr[it->first];for(int i=0;i<8;i++)if(it->second>>i&1)c|=w.e[i]||(w.cl>>i&1);}for(auto it=t.rbegin();it!=t.rend()&&!c;++it)c=closes(it->first,it->second);if(!c||!tails(t,k-1))return false;}return true;}
struct Nd{St s;string w;};size_t maxst=0,totst=0;
// breadth first from one set; "" if fine, else the shortest word that fails
string go(int M0,bool isstart){set<St>vis;vector<Nd>F{{{{0,M0}},""}};size_t cnt=0;while(!F.empty()){int A=L.size();cnt+=F.size();if(cnt>3000000||omp_get_wtime()-t0>TL){fprintf(stderr,"at %s frontier %zu e.g. %s\n",st(M0).c_str(),F.size(),nm(F[0].w).c_str());return "(gave up)";}if(getenv("P"))fprintf(stderr,"[%s len %zu frontier %zu, %.0fs] %s | %s\n",st(M0).c_str(),F[0].w.size(),F.size(),omp_get_wtime()-t0,nm(F[0].w).c_str(),nm(F[F.size()/2].w).c_str());vector<Nd>G(F.size()*A);vector<int>res(G.size()),MM(G.size()),la(G.size());
  for(size_t f=0;f<F.size();f++)for(int a=0;a<A;a++){Nd&g=G[f*A+a];g.w=F[f].w+char(a);for(auto&c:F[f].s){int u=child(c.first,a);if(u>=0)g.s.push_back({u,c.second});}}
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<G.size();i++){auto&g=G[i];int M=0;for(auto it=g.s.rbegin();it!=g.s.rend()&&isbad(M);++it)M=ringset(it->first,it->second,M);bool c=M;for(auto it=g.s.rbegin();it!=g.s.rend()&&!c;++it)c=closes(it->first,it->second);MM[i]=M;res[i]=g.s.empty()?2:!c;if(res[i]==1&&!isstart&&(int)g.w.size()<RT)res[i]=0;if(M&&!isbad(M)&&!res[i]){St x=g.s;x.push_back({0,M});la[i]=tails(x,RT-1);}}
  F.clear();for(size_t i=0;i<G.size();i++){auto&g=G[i];if(res[i]==1&&isstart){exc.insert(nm(g.w));res[i]=0;}if(res[i])return nm(g.w)+(res[i]==2?"(no run left)":"(no closing line)");int M=MM[i];if(la[i]){bool sup=false;for(int h:seen)sup|=(h&M)==h;if(!sup){seen.insert(M);todo.push_back(M);}continue;}if(M)g.s.push_back({0,M});if(vis.insert(g.s).second)F.push_back(move(g));}}
 maxst=max(maxst,cnt);totst+=cnt;return "";}
int main(int c,char**v){t0=omp_get_wtime();N=atoi(v[2]);start=atoi(v[3]);if(getenv("TR"))TR=atoi(getenv("TR"));if(getenv("LIM"))LIM=atoi(getenv("LIM"));if(getenv("DM"))DM=atoi(getenv("DM"));if(getenv("T"))TL=atof(getenv("T"));
 for(int i=4;i<c;i++){Let l;l.s=v[i];l.plus=l.s[0]=='+';if(l.plus)l.s=l.s.substr(1);l.z=count(l.s.begin(),l.s.end(),'(')+l.plus;L.push_back(l);}
 omp_init_lock(&CL);neww("",0);if(getenv("RT"))RT=atoi(getenv("RT"));if(RT==1)bad.insert(254); // a tail of one single node needs slot 0
 if(getenv("MIN")){int q=atoi(getenv("MIN"));for(int M=1;M<256;M++)if(__builtin_popcount(M)<q&&(q>2||M!=1))bad.insert(M);} // homes of at least MIN depths (only a choice of strategy)
 bool V=getenv("V");string r;
 int TR0=TR,TX=getenv("TX")?atoi(getenv("TX")):16; // a word that fails is tried again with 4 times the restarts, up to TX times TR
 auto GO=[&](int M,bool b){string x=go(M,b);while(!x.empty()&&x!="(gave up)"&&TR<TX*TR0){TR*=4;for(int i=0;i<nT;i++)Tr[i].done=Tr[i].xd,Tr[i].cdone=Tr[i].xc;x=go(M,b);}TR=TR0;return x;};
 while(true){seen.clear();todo.clear();exc.clear();maxst=totst=0;bool ch=false;r=GO(start,true);if(!r.empty())break;while(!todo.empty()){int M=todo.back();todo.pop_back();if(isbad(M)){ch=true;continue;}string x=GO(M,false);if(x=="(gave up)"){r=x;break;}if(!x.empty()){bad.insert(M);ch=true;if(V)printf("  bad %s: %s\n",st(M).c_str(),x.c_str()),fflush(stdout);}}if(!r.empty()||!ch)break;}
 double T=omp_get_wtime()-t0;if(!r.empty()){printf("%zu letters, rings to %d, start %s: FAILS at %s | %zu bad sets, %zu words, %ld searches, %.0fs\n",L.size(),N,st(start).c_str(),r.c_str(),bad.size(),(size_t)nT,srch,T);return 1;}
 int lg=0;size_t nr=0;ofstream o(v[1]);o<<"letters";for(auto&l:L)o<<" "<<(l.plus?"+":"")<<l.s;o<<"\nleft "<<RT<<"\nstart "<<start<<"\nhome";for(int M:seen)o<<" "<<M;o<<"\n";for(int i=0;i<nT;i++)for(int k=0;k<2;k++)for(auto&e:k?Tr[i].C:Tr[i].R){auto&w=Tr[i];nr++;if(!k)lg=max(lg,w.z);o<<(k?"C ":"R ");for(size_t i=0;i<w.w.size();i++)o<<(i?",":"")<<int(w.w[i]);if(k)o<<" "<<e.first;else o<<" "<<e.first/8<<" "<<e.first%8;for(int x:e.second)o<<" "<<x;o<<"\n";}
 printf("%zu letters, rings to %d, start %s: HOLDS | %zu home sets, %zu bad sets, longest ring found %d, %zu lines, %zu states, %ld searches, %.0fs\n  home:",L.size(),N,st(start).c_str(),seen.size(),bad.size(),lg,nr,totst,srch,T);for(int M:seen)printf(" %s",st(M).c_str());printf("\n  exceptions %zu:",exc.size());int q=0;for(auto&x:exc)if(q++<16)printf(" %s;",x.c_str());puts("");}
