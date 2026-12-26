// Poor end (b): how many pieces by A' between X and Y? Own chain search. X, Y: N. First piece M1: v is one of its ends; up to 25 nodes by
// exact table, larger by A'. Further pieces (18 nodes or more, by A', parity-free ones only) are added one at a time, left or right, below or above.
// Boxes: in every A' form one end is on two neighbouring places and the other on an interval, so places stay independent intervals.
#include "../base_A/walk.h"
#include "words.h"
#include <atomic>
struct I{int a,b;bool e()const{return a>b;}I operator+(int s)const{return{a+s,b+s};}I operator&(I o)const{return{max(a,o.a),min(b,o.b)};}};
static int MK=320;static int muK(int n){return n>=28?MK*n/1000-3:n>=18?4:1<<20;}
struct St{int a,b;I v,F,E;bool tf,te;};           // steps a..b-1; places of v, first, last inside
// all alpha-labellings of a short word by plain enumeration: set of (first, step at, last)
struct Bx{const string&w;int at,n,S[2];vector<array<int,3>>nd;vector<int>pl;uint32_t us[2]={0,0},sm=0;set<array<int,3>>o;
  Bx(const string&u,int a):w(u),at(a){sides(w,S[0],S[1]);n=S[0]+S[1];int pr=-1,ps=-1;for(size_t i=0;i<w.size();i++){nd.push_back({(int)i&1,pr,0});pr=nd.size()-1;if(ps<0&&(int)i==at)ps=pr;if(w[i]=='1')nd.push_back({1-((int)i&1),pr,1});}atn=ps;lastn=pr;pl.assign(nd.size(),0);rec(0);}
  int atn,lastn;void rec(size_t k){if(k==nd.size()){o.insert({pl[0],pl[atn],pl[lastn]});return;}int sd=nd[k][0];for(int p=0;p<S[sd];p++){if(us[sd]>>p&1)continue;int e=-1;if(nd[k][1]>=0){e=p+pl[nd[k][1]];if(sm>>e&1)continue;sm|=1u<<e;}us[sd]|=1u<<p;pl[k]=p;rec(k+1);us[sd]&=~(1u<<p);if(e>=0)sm&=~(1u<<e);}}};
static int BM=11;
static const set<array<int,3>>&bx(const string&w,int at){static thread_local map<pair<string,int>,set<array<int,3>>>M;auto k=make_pair(w,at);auto i=M.find(k);if(i==M.end())i=M.emplace(k,Bx(w,at).o).first;return i->second;}
struct Sv{string w;int L,n,s,R;vector<array<int,2>>c;vector<char>hit;int miss=0;long bud;mt19937 g{1};vector<vector<I>>eX,eY;vector<int>bareIn;
  Sv(const string&u):w(u),L(u.size()),c(L+1){c[0]={0,0};for(int i=0;i<L;i++){c[i+1]=c[i];c[i+1][i&1]++;if(w[i]=='1')c[i+1][1-(i&1)]++;}n=c[L][0]+c[L][1];
    eX.resize(L+1);eY.resize(L+1);for(int i=1;i<=L;i++)eX[i]=ends(0,i,true);for(int i=0;i<L;i++)eY[i]=ends(i,L,false);}
  // places (as intervals) of the end at the cut: exact up to 25 nodes, N above
  vector<I> ends(int i,int j,bool last){vector<I>o;int m=N(i,j),P=C(i,j,(last?j-1:i)&1);if(m>TN){string p=w.substr(i,j-i);if(!last)reverse(p.begin(),p.end());if(!(p[0]=='0'&&p.find('0',1)==string::npos))o.push_back({0,P-1});else for(int r=0;r<P;r+=2)o.push_back({r,r});return o;}
    Pc x=mk(w.substr(i,j-i));for(int r=0;r<P;r++){bool h=false;if(last){for(int p=0;p<x.S[0];p++)h|=(*x.t)[p]>>r&1;}else h=(*x.t)[r]!=0;if(!h)continue;if(!o.empty()&&o.back().b==r-1)o.back().b=r;else o.push_back({r,r});}return o;}
  int C(int i,int j,int sd)const{return c[j][sd]-c[i][sd];}
  int N(int i,int j)const{return C(i,j,0)+C(i,j,1);}
  bool fr(int i,int j){for(int k=i+1;k<j-1;k++)if(w[k]=='0'&&!(k==i+1&&w[i]=='0')&&!(k==j-2&&w[j-1]=='0'))return true;return false;}
  map<pair<int,int>,vector<pair<I,I>>>fc;
  const vector<pair<I,I>>&forms(int i,int j){auto it=fc.find({i,j});if(it!=fc.end())return it->second;auto&o=fc[{i,j}];int m=N(i,j);
    if(m<=TN){Pc p=mk(w.substr(i,j-i));vector<pair<I,I>>op;for(int x=0;x<p.S[0];x++){uint32_t r=(*p.t)[x];vector<pair<I,I>>nx;while(r){int y=__builtin_ctz(r),z=y;while(z<31&&(r>>(z+1)&1))z++;for(int q=y;q<=z;q++)r&=~(1u<<q);bool h=false;for(auto&b:op)if(b.first.b==x-1&&b.second.a==y&&b.second.b==z){b.first.b=x;nx.push_back(b);b.first.b=-5;h=true;break;}if(!h)nx.push_back({{x,x},{y,z}});}for(auto&b:op)if(b.first.b!=-5)o.push_back(b);op=nx;}for(auto&b:op)o.push_back(b);return o;}
    if(!fr(i,j)){if(!full)return o;string p=w.substr(i,j-i);int u=muK(m),A=C(i,j,i&1),B=C(i,j,(j-1)&1);
      for(int x=0;x<A;x++)for(int par=0;par<2;par++)for(int y=par;y<B;y+=2)if(((x<=1&&y>=u)||(y<=1&&x>=u)||(A-1-x<=1&&B-1-y>=u)||(B-1-y<=1&&A-1-x>=u))&&allowed(p,x,y))o.push_back({{x,x},{y,y}});return o;}
    int u=muK(m),A=C(i,j,i&1),B=C(i,j,(j-1)&1);o={{{0,1},{u,B-1}},{{u,A-1},{0,1}},{{A-2,A-1},{0,B-1-u}},{{0,A-1-u},{B-2,B-1}}};return o;}
  void mark(I v){v=v&I{0,R-1};for(int t=v.a;t<=v.b;t++)for(int q:{t,R-1-t})if(!hit[q]){hit[q]=1;miss--;}}
  // add steps i..j-1 on one side; end places seen by the caller
  template<class Fn>void end(St q,bool left,bool low,Fn fn){int i=left?0:q.b,j=left?q.a:L;if(i==j){if(low)fn(q);return;}
    const St q0=q;for(I pr:(left?eX[j]:eY[i])){q=q0;
    int ps=left?(j-1)&1:i&1,es=1-ps,P=C(i,j,ps),Z=C(q.a,q.b,es);I&e=left?q.F:q.E;I ok=low?I{P-1-pr.b,P-1-pr.a}:I{Z-1-pr.b,Z-1-pr.a};e=e&ok;if(e.e())continue;bool&t=left?q.tf:q.te;if(t)q.v=e;if(q.tf&&q.te)q.F=q.E=q.v;
    if(low){q.v=q.v+C(i,j,s&1);if(!left)q.F=q.F+C(i,j,q.a&1);else q.E=q.E+C(i,j,(q.b-1)&1);}if(left)q.a=0;else q.b=L;q.tf=q.te=false;fn(q);}}
  void fin(const St&q){for(int o=0;o<2;o++)for(int x=0;x<2;x++)end(q,o,x,[&](St r){for(int y=0;y<2;y++)end(r,!o,y,[&](St z){{if(rec){I h=z.v&I{0,R-1};bool ok=false;for(int t:{tt,R-1-tt})ok|=h.a<=t&&t<=h.b;if(ok){string k="M1"+m1;for(auto&a:tr)k+=a;(*rec)[k]++;}}else mark(z.v);}});});}
  vector<string> tr;map<string,int>*rec=nullptr;
  void add(const St&q,bool left,int cut,int k){int i=left?cut:q.b,j=left?q.a:cut;const auto&fo=forms(i,j);int m=fo.size();int ps=left?(j-1)&1:i&1,es=1-ps,P=C(i,j,ps),Z=C(q.a,q.b,es);
    for(int h=0;h<m;h++)for(int low=0;low<2;low++){I nr=left?fo[h].second:fo[h].first,fa=left?fo[h].first:fo[h].second;I e=left?q.F:q.E;
      I need=low?I{P-1-nr.b,P-1-nr.a}:I{Z-1-nr.b,Z-1-nr.a};e=e&need;if(e.e())continue;St r=q;if(left?q.tf:q.te)r.v=e;if(q.tf&&q.te)r.F=r.E=r.v;
      if(low){r.v=r.v+C(i,j,s&1);if(!left)r.F=r.F+C(i,j,q.a&1);else r.E=r.E+C(i,j,(q.b-1)&1);}
      if(left){r.a=i;r.F=low?fa:fa+C(q.a,q.b,i&1);r.tf=false;if(r.te)r.E=r.v;}else{r.b=j;r.E=low?fa:fa+C(q.a,q.b,(j-1)&1);r.te=false;if(r.tf)r.F=r.v;}
      if(rec){char z[40];int sz=N(i,j);sprintf(z," %c%s%s",left?'L':'R',low?"below":"above",sz<=12?"(<=12)":sz<=25?"(13-25)":"(big)");tr.push_back(z);}go(r,k-1);if(rec)tr.pop_back();if(!miss)return;}}
  void go(const St&q,int k){if(--bud<0||(stop&&*stop))return;fin(q);if(!k||!miss)return;
    if((k==1&&!rnd)||full){for(int c=q.b+1;c<=L&&miss;c++)add(q,false,c,k);for(int c=q.a-1;c>=0&&miss;c--)add(q,true,c,k);}
    else for(int z=0;z<(k==1?rnd1:rnd)&&miss;z++){int w0=g()%L;if(w0>=q.b)add(q,false,w0+1,k);else if(w0<q.a)add(q,true,w0,k);}}
  int tt=0;string m1;int rnd=0,rnd1=0;bool full=false;
  atomic<bool>*stop=nullptr;int part=0,parts=1,ctr=0;static string szn(int m){return m<=12?"(<=12)":m<=25?"(13-25)":"(big)";}bool mine(){return parts==1||(ctr++%parts)==part;}
  void first(int k,int only){ // all M1, v first or last; then v strictly inside an exact block
    for(int i=max(0,s-BM);i<s&&miss;i++)for(int j=s+2;j<=L&&miss;j++){if(N(i,j)>BM)break;if(only&&(int)(g()%only))continue;if(!mine())continue;const auto&T=bx(w.substr(i,j-i),s-i);array<int,3>p{-9,-9,-9};St q;q.a=i;q.b=j;q.tf=q.te=false;m1="block"+szn(N(i,j));int y0=0;
      auto fl=[&]{if(p[0]<0||!miss)return;q.F={p[0],p[0]};q.v={p[1],p[1]};q.E={y0,p[2]};go(q,k-1);};
      for(auto&t:T){if(t[0]==p[0]&&t[1]==p[1]&&t[2]==p[2]+1){p=t;continue;}fl();p=t;y0=t[2];}fl();}
    for(int d=0;d<2&&miss;d++)for(int len=1;len<=L&&miss;len++){if(only&&(int)(g()%only))continue;int i=d?s-len+1:s,j=d?s+1:s+len;if(i<0||j>L)break;if(len==1&&d)continue;if(!mine())continue;St q;q.a=i;q.b=j;q.tf=!d||len==1;q.te=d||len==1;int m=N(i,j);m1=szn(m);
      if(m<=TN){Pc p=mk(w.substr(i,len));for(int x=0;x<p.S[0]&&miss;x++){uint32_t r=(*p.t)[x];while(r){int y=__builtin_ctz(r);int z=y;while(z+1<32&&(r>>(z+1)&1))z++;r&=z==31?0:~((1u<<(z+1))-1);if(len==1&&(x||y))continue;if(d)for(int zz=y;zz<=z;zz++){q.F={x,x};q.E={zz,zz};q.v=q.E;go(q,k-1);}else{q.F={x,x};q.v=q.F;q.E={y,z};go(q,k-1);}}}}
      else{auto fo=forms(i,j);for(auto&h:fo){if(!miss)break;q.F=h.first;q.E=h.second;q.v=d?q.E:q.F;go(q,k-1);}}}}
};
static bool prep(Sv&S,int s){int L=S.L,n=S.n;S.s=s;int sd=s&1,R=S.R=S.c[L][sd],K=max(R,n-R),fs=(K==R)?1-sd:sd;int yc=L,xc=0;for(int k=1;k<L;k++)if((k&1)==fs&&S.N(k,L)<=K){yc=k;break;}for(int k=L-1;k>=1;k--)if(((k-1)&1)==fs&&S.N(0,k)<=K){xc=k;break;}
      S.hit.assign(R,1);S.miss=0;if(getenv("ALL")){S.hit.assign(R,0);S.miss=R;return true;}bool iy=s>=yc,ix=s<xc;if(!ix&&!iy)return false;int XN=S.N(0,s),YN=S.N(s+1,L),rx=S.C(0,xc,sd),ry=S.C(yc,L,sd);int xr=S.C(0,s,sd),xo=XN-xr,zr=S.C(s+1,L,sd),zo=YN-zr;
      for(int t=0;t<R;t++){int lo=min(t,R-1-t);if(ix&&lo<rx)continue;if(iy&&lo<ry)continue;bool h=false;for(int q:{t,R-1-t}){if(XN>=18&&q>=xr&&q-xr<min(xo,R-xr))h=true;if(YN>=18&&q>=zr&&q-zr<min(zo,R-zr))h=true;}if(h)continue;S.hit[t]=0;S.miss++;}
  return S.miss>0;}
int main(int ac,char**v){load();if(getenv("MK"))MK=atoi(getenv("MK"));
  if(string(v[1])=="need3"){int n0=atoi(v[2]),n1=atoi(v[3]),N=atoi(v[4]),kd=atoi(v[5]);for(int it=0;it<N;it++){mt19937 g(it*31+kd);string u;do u=gen(n0+g()%(n1-n0+1),kd,g);while(thmU(u));Sv S(u);for(int s=0;s<S.L;s++)if(prep(S,s)){S.bud=1L<<40;S.first(1,0);if(S.miss)S.first(2,0);for(int t=0;2*t<S.R;t++)if(!S.hit[t])printf("%s %d %d\n",u.c_str(),s+1,t);}}return 0;}
  if(string(v[1])=="how"){char b[2000];int st,t;map<string,int>T;int pr=0;vector<tuple<string,int,int>>Q;while(scanf("%1999s %d %d",b,&st,&t)==3)Q.push_back({b,st,t});
      #pragma omp parallel for schedule(dynamic,1)
      for(size_t i=0;i<Q.size();i++){auto[w,a,t]=Q[i];map<string,int>m;Sv S(w);S.s=a-1;S.R=S.c[S.L][S.s&1];S.hit.assign(S.R,0);S.miss=1;S.tt=t;S.rec=&m;S.bud=300000000;S.full=false;S.rnd=25;S.rnd1=60;S.first(3,0);
        #pragma omp critical
        {pr++;for(auto&k:m)T[k.first]++;}}
      vector<pair<int,string>>o;for(auto&k:T)o.push_back({k.second,k.first});sort(o.rbegin(),o.rend());printf("%d pairs\n",pr);for(size_t i=0;i<o.size()&&i<14;i++)printf("%5d %s\n",o[i].first,o[i].second.c_str());return 0;}
  if(string(v[1])=="one"){char b[2000];int st,t,kk=atoi(v[2]);while(scanf("%1999s %d %d",b,&st,&t)==3){atomic<bool>ok{false};
      #pragma omp parallel for schedule(dynamic,1)
      for(int p=0;p<240;p++){if(ok)continue;Sv S(b);S.s=st-1;S.R=S.c[S.L][S.s&1];S.hit.assign(S.R,1);S.hit[t]=0;S.miss=1;S.bud=1L<<50;S.full=true;S.part=p;S.parts=240;S.stop=&ok;S.first(kk,0);if(!S.miss)ok=true;}
      printf("n %d step %d place %d: %d pieces, all cuts: %s\n",Sv(b).n,st,t,kk,ok?"reached":"NOT reached");fflush(stdout);}return 0;}
int n0=atoi(v[1]),n1=atoi(v[2]);int N=atoi(v[3]),kind=atoi(v[4]),reps=atoi(v[5]);ll pairs=0,poor=0,l1=0,l2=0,l3=0,l4=0;string e3,e2;map<int,ll>hist,ht;
  // climb: start words by kind 5, 1 or 4 and flip letters, keeping words with more pairs that two pieces miss
  auto climb=[&](string u,mt19937&g,int steps){auto val=[&](const string&x){Sv S(x);ll m=0;for(int s=0;s<S.L;s++)if(prep(S,s)){S.bud=1L<<40;S.first(1,0);if(S.miss)S.first(2,0);m+=S.miss;}return m;};ll b=val(u);
    for(int z=0;z<steps;z++){string x=u;int q=1+g()%3;while(q--){int i=g()%x.size();if(g()%2)x[i]^=1;else swap(x[i],x[(i+1)%x.size()]);}if(!no000(x)||thmU(x))continue;int A,B;sides(x,A,B);if(A+B<n0||A+B>n1)continue;ll m=val(x);if(m>=b){b=m;u=x;}}return u;};int CL=getenv("CLIMB")?atoi(getenv("CLIMB")):0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,poor,l1,l2,l3,l4)
  for(int it=0;it<N;it++){mt19937 g(it*29+kind);string u=gen(n0+g()%(n1-n0+1),kind,g);while(thmU(u))u=gen(n0+g()%(n1-n0+1),kind,g);Sv S(u);int L=S.L,n=S.n;
    if(CL){u=climb(u,g,CL);S=Sv(u);L=S.L;n=S.n;}
    for(int s=0;s<L;s++){bool in=prep(S,s);int R=S.R;pairs+=R;if(!in)continue;int XN=S.N(0,s),YN=S.N(s+1,L);
      poor+=S.miss;if(!S.miss)continue;S.rnd=0;S.bud=1L<<40;S.first(1,0);l1+=S.miss;if(!S.miss)continue;S.first(2,0);l2+=S.miss;if(!S.miss)continue;
      #pragma omp critical
      if(e2.empty()){int t=find(S.hit.begin(),S.hit.end(),0)-S.hit.begin();e2=u+" step "+to_string(s+1)+" place "+to_string(t);}
      for(int r=0;r<reps&&S.miss;r++){S.rnd=12;S.rnd1=30;S.first(3,3);}l3+=S.miss;if(!S.miss)continue;
      #pragma omp critical
      {hist[min({XN,YN})/4]+=S.miss;for(int t=0;t<R;t++)if(!S.hit[t])ht[min(9,min(t,R-1-t)*20/R)]++;int t=find(S.hit.begin(),S.hit.end(),0)-S.hit.begin();string z=u+" step "+to_string(s+1)+" place "+to_string(t)+" of "+to_string(R);if(e3.empty())e3=z;for(int t=0;2*t<R;t++)if(!S.hit[t])fprintf(stderr,"%s %d %d\n",u.c_str(),s+1,t);}
      for(int r=0;r<reps&&S.miss;r++){S.rnd=8;S.rnd1=15;S.first(4,3);}l4+=S.miss;}}
  printf("kind %d, %d..%d nodes, words %d, pairs %lld, poor end %lld; not reached with 1 piece %lld, 2: %lld, 3: %lld, 4: %lld\n   needs 3: %s\n   not by 3: %s\n",kind,n0,n1,N,pairs,poor,l1,l2,l3,l4,e2.c_str(),e3.c_str());  printf("   not by 3, by nodes before v (in fours):");for(auto&h:hist)printf(" %d:%lld",h.first*4,h.second);printf(" ; by t in twentieths of R:");for(auto&h:ht)printf(" %d:%lld",h.first,h.second);puts("");}
