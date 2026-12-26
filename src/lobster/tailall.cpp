// tailall.cpp: labellings with a repeatable middle for every tail word  a + (body 2 0 2 0 .., at least 4 steps) + e,  a and e up to 3 steps, letters 0,1,2, no 000,
// with N1 <= n <= N2 nodes, and every pair of places (p, q) of its two ends with one of them <= 2 and the other from 4 to QM, unless the parity rule excludes it.
//
// A labelling is built from sum 0 upwards. Both ends of the word are at the low end: two strands run up and meet at the top.
// State = what the rest of the building can see: next sum, empty places, places of nodes with unplaced neighbours, sums already taken ahead, all relative to
// the first empty places, and which nodes of the first unfinished steps of each strand are placed. If a building passes twice through one state, both strands having
// moved on by 4 body steps (8 nodes) in all, the part between can be repeated: lengths n, n+8, n+16, ...
// Library: states from which such a building is known, with the number of unfinished body steps (gap). A new bottom only has to reach a library state with
// the same gap mod 4 and gap at least as large. Every composed labelling is written out for n, n+8, n+16 and tested from the definition.
// n = 0 in the output is the last round: what is left of all sizes, with wider bands (W .. W+4) and growing budgets.
// LIKE=word: only words with the same first or last 4 steps; LAST: passes of the last round.
// usage: [LAST=k] [LIKE=word] [PRE=n] [SP=8] tailall N1 N2 W passes budget QM [threads]
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
#include <shared_mutex>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static int nodesw(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
struct Mark{int s;string k;int fl,fr,ma,mb,cnt;};
struct Sol{string w;vector<int> pl,ord;vector<Mark> path;int i,j;};
struct Ent{int sol,at,gap;};
static vector<shared_ptr<Sol>> sols;static unordered_map<string,Ent> lib;static shared_mutex lm;
struct Pump{const string&w;Tree t;int L,A,B,n,W;vector<vector<int>> st;vector<int> step,pl,ord;vector<vector<int>> at;vector<char> res;unordered_set<string> dead;long left;U seed;int la,lb;vector<Mark> path;shared_ptr<Sol> hs;Ent he;
 Pump(const string&w_,int W_,U sd,int la_,int lb_):w(w_),t(w_),L(w_.size()),A(t.sz[0]),B(t.sz[1]),n(t.n),W(W_),st(L),step(n),pl(n,-1),at(2),res(2*n+2,0),seed(sd),la(la_),lb(lb_){at[0].assign(A,-1);at[1].assign(B,-1);int x=0;for(int i=0;i<L;i++)for(int j=0;j<1+w[i]-'0';j++){st[i].push_back(x);step[x]=i;x++;}}
 bool full(int i){for(int x:st[i])if(pl[x]<0)return false;return true;}bool none(int i){for(int x:st[i])if(pl[x]>=0)return false;return true;}
 int mn(int s){int a=0;while(a<(int)at[s].size()&&at[s][a]>=0)a++;return a;}
 string key(int s,int&fl,int&fr,int ma,int mb,bool&meet){fl=0;while(fl<L&&full(fl))fl++;fr=L-1;while(fr>=0&&full(fr))fr--;string k;auto put=[&](int v){if(v<-120)v=-120;if(v>120)v=120;k+=char(v);};put(s-ma-mb);meet=fl>=fr;if(meet)return k;
  auto scan=[&](int f,int dir){put(w[f]);put(t.side[t.sp[f]]);int run=0;int i=f-dir;for(;run<4;i+=dir){if(i<0||i>=L){if(i==f-dir)continue;meet=true;break;}if(i!=f-dir)run=none(i)?run+1:0;for(int x:st[i]){if(i==f-dir&&x!=t.sp[i])continue;if(pl[x]<0){put(-120);continue;}bool pend=false;for(int y:t.ad[x])if(pl[y]<0)pend=true;put(pend?pl[x]-(t.side[x]?mb:ma):-119);}}return i;};
  int e1=scan(fl,1);put(-118);int e2=scan(fr,-1);if(e1>e2)meet=true;put(-118);if(meet)return k;
  for(int side=0;side<2;side++){int m=side?mb:ma;for(int a=m;a<(int)at[side].size();a++)if(at[side][a]>=0){put(a-m);if(a-m>115)meet=true;}put(-117);}for(int q=s;q<=n-2;q++)if(res[q]){put(q-s);if(q-s>115)meet=true;}return k;}
 bool place(int x,int p,int s,vector<int>&un){int sd=t.side[x];if(p<0||p>=(int)at[sd].size()||at[sd][p]>=0||pl[x]>=0)return false;at[sd][p]=x;pl[x]=p;ord.push_back(x);un.push_back(~x);for(int y:t.ad[x])if(pl[y]>=0){int q=p+pl[y];if(q<s||q>n-2||res[q])return false;res[q]=1;un.push_back(q);}return true;}
 void undo(vector<int>&un){while(!un.empty()){int e=un.back();un.pop_back();if(e<0){int x=~e;at[t.side[x]][pl[x]]=-1;pl[x]=-1;ord.pop_back();}else res[e]=0;}}
 // 1 finished, 2 library state reached (last mark), 0 no, -1 budget
 int rec(int s){while(s<=n-2&&res[s])s++;if(s>n-2)return 1;if(--left<0)return -1;int ma=mn(0),mb=mn(1);if(ma<A&&s-ma>min(B-1,mb+W))return 0;if(mb<B&&s-mb>min(A-1,ma+W))return 0;
  int fl,fr;bool meet;string k=key(s,fl,fr,ma,mb,meet);bool in=!meet&&fl>=la&&fr<L-lb;if(meet&&fl>=fr){k="M";for(int x=0;x<n;x++)k+=char(pl[x]+1);}string ab=k+"|"+char(s)+char(fl)+char(fr)+char(ma);if(dead.count(ab))return 0;
  path.push_back({s,in?k:string(),fl,fr,ma,mb,(int)ord.size()});
  if(in){shared_lock<shared_mutex> l(lm);auto it=lib.find(k+char('0'+((fr-fl+1)&3)));if(it!=lib.end()&&it->second.gap<=fr-fl+1){he=it->second;hs=sols[he.sol];return 2;}}
  vector<pair<U,array<int,3>>> o;U hk=seed*0x9E3779B97F4A7C15ull;auto add=[&](int x,int a,int y){int i=step[x];bool lf=abs(i-fl)<=abs(i-fr);int r=lf?i-fl:fr-i;U h=hk^((U)(r+50)*1000003u+(x-st[i][0])*7919u+(lf?1:0)*104729u+(U)(a-(t.side[x]?mb:ma)+50)*15485863u+(y<0?0:(U)(y-st[step[y]][0]+5)*32452843u+(U)(lf?step[y]-i+3:i-step[y]+3)*49979687u));h^=h>>29;h*=0xBF58476D1CE4E5B9ull;h^=h>>32;o.push_back({h,{x,a,y}});};
  int hiA=min(A-1,ma+W),hiB=min(B-1,mb+W);
  for(int a=max(0,s-B+1);a<A&&a<=s;a++){int b=s-a;int u=at[0][a],v=at[1][b];if(u>=0&&v>=0)continue;if(u>=0){if(b<=hiB)for(int y:t.ad[u])if(pl[y]<0)add(y,b,-1);}else if(v>=0){if(a<=hiA)for(int y:t.ad[v])if(pl[y]<0)add(y,a,-1);}
    else if(a<=hiA&&b<=hiB){for(int d=0;d<2;d++){int f=d?fr:fl,dir=d?-1:1;for(int j=0;j<3;j++){int i=f+j*dir;if(i<0||i>=L)continue;if(d&&i<=fl+2)continue;for(int x:st[i])if(pl[x]<0)for(int y:t.ad[x])if(pl[y]<0){bool own=step[y]==i;if(own?(y>x):((step[y]-i)*dir>0)){int e0=t.side[x]?y:x,e1=t.side[x]?x:y;add(e0,a,e1);}}}}}}
  sort(o.begin(),o.end());vector<int> un;for(auto&z:o){auto e=z.second;bool ok=e[2]<0?place(e[0],e[1],s,un):place(e[0],e[1],s,un)&&place(e[2],s-e[1],s,un);if(ok&&res[s]){int r=rec(s+1);if(r)return r;}undo(un);}path.pop_back();if(dead.size()<1000000)dead.insert(ab);return 0;}
 bool period(int&i1,int&i2){for(int i=(int)path.size()-1;i>=0;i--)if(!path[i].k.empty())for(size_t j=i+1;j<path.size();j++)if(path[j].k==path[i].k){int da=path[j].fl-path[i].fl,db=path[i].fr-path[j].fr;if((da&1)||(db&1)||da+db!=4||path[j].fr-path[j].fl<12)break;i1=i;i2=j;return true;}return false;}
};
// write out: bottom P (state = its last mark, or its first when it is itself a solution) followed by the library building with m extra repeats
static bool compose(const Pump&P,int upto,const Sol&S,int at,int m,int la,int lb,const Demand&d0,Sol*out=0){const Mark&K=P.path[upto];int gap=K.fr-K.fl+1,g0=S.path[at].fr-S.path[at].fl+1;int rep=(gap-g0)/4;if(rep<0||(gap-g0)%4)return false;rep+=m;int nl=P.L+4*m;
 // new word: insert 4m steps of the body in the gap
 string w=P.w.substr(0,K.fl);for(int i=0;i<gap+4*m;i++)w+=(i&1)?(P.w[K.fl]=='2'?'0':'2'):P.w[K.fl];w+=P.w.substr(K.fr+1);if((int)w.size()!=nl)return false;Tree t(w);vector<vector<int>> st(nl);{int x=0;for(int i=0;i<nl;i++)for(int j=0;j<1+w[i]-'0';j++)st[i].push_back(x++);}
 vector<int> pl(t.n,-1),oo;auto put=[&](int stp,int kind,int p)->bool{if(stp<0||stp>=nl||kind>=(int)st[stp].size()||pl[st[stp][kind]]>=0)return false;pl[st[stp][kind]]=p;oo.push_back(st[stp][kind]);return true;};if(out){out->path.clear();for(int k=0;k<upto;k++){Mark z=P.path[k];z.k.clear();if(z.fr>(K.fl+K.fr)/2)z.fr+=4*m;out->path.push_back(z);}out->i=out->j=-1;}
 for(int k=0;k<K.cnt;k++){int x=P.ord[k],i=P.step[x];int ns=i<=(K.fl+K.fr)/2?i:i+4*m;if(!put(ns,x-P.st[i][0],P.pl[x]))return false;}
 Tree ts(S.w);vector<int> sp(ts.n),kd(ts.n);{int x=0;for(size_t i=0;i<S.w.size();i++)for(int j=0;j<1+S.w[i]-'0';j++){sp[x]=i;kd[x++]=j;}}
 int fl=K.fl,fr=K.fr+4*m,ma=K.ma,mb=K.mb;auto seg=[&](int a,int b)->bool{const Mark&X=S.path[a];int c1=b<0?(int)S.ord.size():S.path[b].cnt;if(out){int o0=out->path.size();int e=b<0?(int)S.path.size():b;for(int k=a;k<e;k++){const Mark&M=S.path[k];Mark z;z.s=M.s-X.ma-X.mb+ma+mb;z.fl=fl+M.fl-X.fl;z.fr=fr-(X.fr-M.fr);z.ma=M.ma-X.ma+ma;z.mb=M.mb-X.mb+mb;z.cnt=M.cnt-X.cnt+(int)oo.size();out->path.push_back(z);}if(b==S.j&&a<=S.i){out->i=o0+S.i-a;out->j=o0+b-a;}}
   bool sw=ts.side[ts.sp[X.fl]]!=t.side[t.sp[fl]];if(sw)return false;for(int k=X.cnt;k<c1;k++){int x=S.ord[k],i=sp[x];const Mark&Z=b<0?X:S.path[b];bool left=i<=(Z.fl+Z.fr)/2;int ns=left?fl+i-X.fl:fr-(X.fr-i);if(!put(ns,kd[x],S.pl[x]-(ts.side[x]?X.mb:X.ma)+(ts.side[x]?mb:ma)))return false;}
   if(b>=0){const Mark&Y=S.path[b];fl+=Y.fl-X.fl;fr-=X.fr-Y.fr;ma+=Y.ma-X.ma;mb+=Y.mb-X.mb;}return true;};
 if(!seg(at,S.j))return false;for(int r=0;r<rep;r++)if(!seg(S.i,S.j))return false;if(!seg(S.j,-1))return false;
 Demand d;d.add(t.sp[0],d0.p[0]);d.add(t.sp.back(),d0.p[1]);if(out){out->w=w;out->pl=pl;out->ord=oo;if(out->i<0)return false;}return verify(t,pl,d);}
int main(int c,char**v){int N1=atoi(v[1]),N2=atoi(v[2]),W=atoi(v[3]),S=atoi(v[4]);long bud=atol(v[5]);int QM=atoi(v[6]);int TH=c>7?atoi(v[7]):4;
 vector<string> en{""};for(size_t i=0;i<en.size();i++)if(en[i].size()<3)for(char l='0';l<'3';l++)en.push_back(en[i]+l);
 struct J{string w;int la,lb,p,q;};const int SP=getenv("SP")?atoi(getenv("SP")):8;
 vector<int> Ns;if(getenv("PRE"))for(int i=0;i<8;i++)Ns.push_back(-(atoi(getenv("PRE"))+i));for(int n=N1;n<=N2;n++)Ns.push_back(n);Ns.push_back(0);vector<J> over;const int S0=S,W0=W;const long bud0=bud;
 for(int n:Ns){bool pre=n<0;n=abs(n);bool lastn=n==0;if(lastn){S=getenv("LAST")?atoi(getenv("LAST")):120;}else S=S0;map<string,pair<int,int>> Ws;if(!lastn)for(int b=0;b<2;b++)for(auto&a:en)for(auto&e:en)for(int k=4;;k++){string m;for(int i=0;i<k;i++)m+=((i+b)&1)?'2':'0';string w=a+m+e;int s=nodesw(w);if(s>n)break;if(s<n||w.find("000")!=string::npos)continue;string r(w.rbegin(),w.rend());pair<int,int> z(a.size(),e.size());if(r<w){w=r;swap(z.first,z.second);}auto it=Ws.find(w);if(it==Ws.end()||it->second.first+it->second.second>z.first+z.second)Ws[w]=z;}
  vector<J> js;long ex=0;for(auto&x:Ws){if(pre&&x.second.first+x.second.second)continue;if(getenv("ONLY")&&x.first!=getenv("ONLY"))continue;if(getenv("LIKE")&&!pre){string k=getenv("LIKE");const string&f=x.first;if(f.substr(0,4)!=k.substr(0,4)&&f.substr(f.size()-4)!=k.substr(k.size()-4))continue;}Tree g(x.first);int L=x.first.size();for(int p=0;p<=QM;p++)for(int q=0;q<=QM;q++){if(min(p,q)>2||max(p,q)<4)continue;if((L&1)&&p==q)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(!g.allowed(d)){ex++;continue;}js.push_back({x.first,x.second.first,x.second.second,p,q});}}
  if(lastn)js=over;
  mt19937 rs(5);shuffle(js.begin(),js.end(),rs);
  atomic<long> viaLib(0),own(0),fail(0),solv(0),bad(0);size_t total=js.size();auto all_=js;for(int ps=0;ps<S&&js.size();ps++){bool lastp=ps==S-1&&lastn;W=lastn?W0+ps%5:W0;bud=lastn?bud0<<min(8,ps/10):bud0;fail=0;solv=0;vector<J> rest_;atomic<int> nx(0);mutex m;vector<thread> h;for(int k=0;k<TH;k++)h.emplace_back([&]{for(;;){int i=nx++;if(i>=(int)js.size())return;auto&j=js[i];bool done=false,any=false;for(int sd=(lastn?1000:0)+ps*SP+1;sd<=(lastn?1000:0)+(ps+1)*SP&&!done;sd++){Pump P(j.w,W,sd,j.la,j.lb);P.left=bud;vector<int> un;if(!P.place(P.t.sp[0],j.p,0,un)||!P.place(P.t.sp.back(),j.q,0,un))break;int r=P.rec(0);if(r<=0)continue;Demand d;d.add(0,j.p);d.add(0,j.q);
      if(r==2){bool ok=true;for(int e=0;e<3;e++)ok&=compose(P,P.path.size()-1,*P.hs,P.he.at,e,j.la,j.lb,d);if(!ok){bad++;continue;}viaLib++;done=true;auto s=make_shared<Sol>();const Sol&S0=*P.hs;int g0=S0.path[P.he.at].fr-S0.path[P.he.at].fl+1;int u=P.path.size()-1;int mm=(P.path[u].fr-P.path[u].fl+1==g0&&P.he.at>S0.i)?1:0;if(compose(P,u,S0,P.he.at,mm,j.la,j.lb,d,s.get())){bool any2=false;unique_lock<shared_mutex> l(lm);int id=sols.size();for(int a=0;a<u;a++){auto&M=P.path[a];if(M.k.empty())continue;int g=M.fr-M.fl+1;string kk=M.k+char('0'+(g&3));g+=4*mm;auto it=lib.find(kk);if(it==lib.end()||it->second.gap>g){lib[kk]={id,a,g};any2=true;}}if(any2)sols.push_back(s);}break;}
      any=true;auto s=make_shared<Sol>();if(!P.period(s->i,s->j))continue;s->w=j.w;s->pl=P.pl;s->ord=P.ord;s->path=P.path;bool ok=true;for(int e=0;e<3;e++)ok&=compose(P,s->i,*s,s->i,e,j.la,j.lb,d);if(!ok){bad++;continue;}
      if(getenv("SHOW"))for(int e=0;e<3;e++){Sol o;compose(P,s->i,*s,s->i,e,j.la,j.lb,d,&o);lock_guard<mutex> l(m);printf("SHOW %s %d %d rep %d s %d %d fl %d %d fr %d %d pl",o.w.c_str(),j.p,j.q,e,s->path[s->i].s,s->path[s->j].s,s->path[s->i].fl,s->path[s->j].fl,s->path[s->i].fr,s->path[s->j].fr);for(int x:o.pl)printf(" %d",x);puts("");}unique_lock<shared_mutex> l(lm);int id=sols.size();sols.push_back(s);for(int a=0;a<=s->j;a++){auto&M=s->path[a];if(M.k.empty())continue;int g=M.fr-M.fl+1;string kk=M.k+char('0'+(g&3));auto it=lib.find(kk);if(it==lib.end()||it->second.gap>g)lib[kk]={id,a,g};}for(auto&M:s->path)M.k.clear();own++;done=true;}
    if(!done){fail++;if(any)solv++;lock_guard<mutex> l(m);rest_.push_back(j);if(lastp)printf("NOT %d %s %d %d%s\n",n,j.w.c_str(),j.p,j.q,any?" (a labelling, no repeat)":"");fflush(stdout);}}});for(auto&x:h)x.join();js=rest_;fprintf(stderr,"n=%d pass %d left %zu library %zu\n",n,ps,js.size(),lib.size());}
  if(!pre&&!lastn)for(auto&j:js)over.push_back(j);
  printf("n=%d words %zu pairs %zu (excluded %ld): via library %ld, own %ld, not settled %ld (labelled without repeat %ld), rejected compositions %ld, library states %zu\n",n,Ws.size(),total,ex,(long)viaLib,(long)own,(long)fail,(long)solv,(long)bad,lib.size());fflush(stdout);}}
