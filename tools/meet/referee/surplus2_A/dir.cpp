// J(w,v) for whole words of n >= 31 nodes: every demand through my own joins (every cut, both orders of the pieces; exact places of
// the joining node for pieces up to 30 nodes, the demands themselves for pieces of 31 and more, which must have been settled before);
// what is left goes to search. Lemma 1 and Lemma 2 are not used.
// usage: dir TABLE n          all words of n nodes      |   dir TABLE 0 < words     (one word per line)
#include "core.h"
struct AM{ // allowed demands of a word as masks over t
  const Word*w; int in0=0; AM(const Word&W):w(&W){ for(int i=1;i<W.L-1;i++) in0+=!W.a[i]; }
  u64 get(int v,int k1,int k2)const{ int m=w->m[sideOf(v)],s=v>>1,L=w->L; REQ(m<=62); u64 full=(1ull<<m)-1; int o=in0-((s>0&&s<L-1&&!(v&1)&&!w->a[s])?1:0);
    if(o>0){ if(s>1&&s<L-2) return full; u64 r=full; if(!allowedD(*w,v,0,k1,k2)) r&=~1ull; if(!allowedD(*w,v,m-1,k1,k2)) r&=~(1ull<<(m-1)); return r; }
    u64 r=0; for(int t=0;t<m;t++) if(allowedD(*w,v,t,k1,k2)) r|=1ull<<t; return r; } };
typedef std::vector<u64> SM; // index 16*v+4*k1+k2
static bool impl(int k2,int mp,int sh,int k,int mw){ u64 a=wishMask(k2,mp)<<sh; return a&&!(a&~wishMask(k,mw)); }
struct Piece{ Word w; Table*T=0; AM*am=0; Piece(const Vec&a):w(a){ if(w.n<=TMAX){ T=getTab(a); REQ(T);} else am=new AM(w); } ~Piece(){ delete am; } Piece(const Piece&)=delete; };
// p holds v, q does not; both read from the joining node outwards. mapv: node of p -> node of w; pf: far end of p is the first step of w.
template<class MV> static void join(const Word&w,const Piece&p,const Piece&q,bool pOut,bool pf,MV mapv,SM&S,const SM&A){
  int mp=p.w.m[0],mq=q.w.m[0]; // sides of the two joining nodes; side i of p = side 1-i of q
  int sp[2]={pOut?0:q.w.m[1],pOut?0:q.w.m[0]}, sq[2]={pOut?p.w.m[1]:0,pOut?p.w.m[0]:0};
  int fp=(p.w.L-1)&1,fq=(q.w.L-1)&1; int wp=p.w.m[fp]+q.w.m[1-fp], wq=q.w.m[fq]+p.w.m[1-fq];
  u64 Q[4]; for(int k=0;k<4;k++){ u64 r=0; // places e of q's joining node that q takes together with wish k at its far end; given as places a of p's joining node
    for(int e=0;e<mq;e++){ int a=pOut?mp-1-e:mq-1-e; if(a<0||a>=mp) continue; bool ok=false;
      if(q.w.L==1) ok=wishOK(k,e+sq[0],wq); else for(int j=0;j<4&&!ok;j++) if(impl(j,q.w.m[fq],sq[fq],k,wq)) ok=q.T?(q.T->at(0,e,j)>>e&1):allowedD(q.w,0,e,4,j);
      if(ok) r|=1ull<<a; } Q[k]=r; }
  bool im[4][4]; for(int j=0;j<4;j++) for(int k=0;k<4;k++) im[j][k]=impl(j,p.w.m[fp],sp[fp],k,wp);
  u64 cl[4]; for(int c=0;c<4;c++) cl[c]=wishMask(c,mp);
  for(int v=0;v<2*p.w.L;v++) if(isNode(p.w,v)){ int W=mapv(v); bool need=false; for(int i=0;i<16;i++) if(A[16*W+i]&~S[16*W+i]) need=true; if(!need) continue;
    int sv=sideOf(v),m=p.w.m[sv]; bool last=(v>>1)==p.w.L-1; u64 R[4][4]={}; // [far wish of p][far wish of q]
    if(p.T){ for(int t=0;t<m;t++) for(int j=0;j<(last?1:4);j++){ u64 x=p.T->at(v,t,j); if(!x) continue; for(int kq=0;kq<4;kq++) if(x&Q[kq]) for(int k=0;k<4;k++) if(last||im[j][k]) R[k][kq]|=1ull<<t; } }
    else if(v>>1||!(v&1)){ for(int j=0;j<(last?1:4);j++){ bool any=last; for(int k=0;k<4;k++) any|=im[j][k]; if(!any) continue;
        if(v==0){ u64 a=p.am->get(v,4,last?4:j); for(int kq=0;kq<4;kq++) for(int k=0;k<4;k++) if(last||im[j][k]) R[k][kq]|=a&Q[kq]; }
        else for(int c=0;c<4;c++){ if(!cl[c]) continue; bool g=false; for(int kq=0;kq<4;kq++) if(!(cl[c]&~Q[kq])) g=true; if(!g) continue; u64 a=p.am->get(v,c,last?4:j);
          for(int kq=0;kq<4;kq++) if(!(cl[c]&~Q[kq])) for(int k=0;k<4;k++) if(last||im[j][k]) R[k][kq]|=a; } } }
    for(int k=0;k<4;k++) for(int kq=0;kq<4;kq++) S[16*W+(pf?4*k+kq:4*kq+k)]|=R[k][kq]<<sp[sv]; } }
// places a of p's joining node for which q can answer with wish k at its far end (as in join)
static void goodPlaces(const Piece&p,const Piece&q,bool pOut,u64*Q){ int mp=p.w.m[0],mq=q.w.m[0]; int sq[2]={pOut?p.w.m[1]:0,pOut?p.w.m[0]:0}; int fq=(q.w.L-1)&1,wq=q.w.m[fq]+p.w.m[1-fq];
  for(int k=0;k<4;k++){ u64 r=0; for(int e=0;e<mq;e++){ int a=pOut?mp-1-e:mq-1-e; if(a<0||a>=mp) continue; bool ok=false; if(q.w.L==1) ok=wishOK(k,e+sq[0],wq); else for(int j=0;j<4&&!ok;j++) if(impl(j,q.w.m[fq],sq[fq],k,wq)) ok=q.T?(q.T->at(0,e,j)>>e&1):allowedD(q.w,0,e,4,j); if(ok) r|=1ull<<a; } Q[k]=r; } }
// one demand (x on t, wishes k1,k2) by searching only the piece p that holds x, its joining node on ANY place that q can answer; every node of p is then credited
static bool pieceSearch(const Word&w,int x,int t,int k1,int k2,SM&S,Search&F,long&np){ int L=w.L,s=x>>1; std::vector<std::pair<int,int>> cs; int k=0; for(int c=1;c<L;c++){ k+=1+w.a[c-1]; for(int side=0;side<2;side++){ bool inx=s<c; if(inx!=(side==0)) continue; int pn=side==0?k:w.n-k; if(pn>=16&&pn<=48) cs.push_back({abs(pn-30),c}); } }
  std::sort(cs.begin(),cs.end()); int tries=0; for(auto&cc:cs){ int c=cc.second; bool inx=s<c; Vec xa(w.a.begin(),w.a.begin()+c),ya(w.a.begin()+c,w.a.end()); std::reverse(xa.begin(),xa.end()); Piece P(inx?xa:ya),R(inx?ya:xa); int v=inx?2*(c-1-s)+(x&1):x-2*c; int kf=inx?k1:k2,kr=inx?k2:k1; bool fend=inx?s==0:s==L-1; int sv=sideOf(v);
    auto mapv=[&](int u){ return inx?2*(c-1-(u>>1))+(u&1):u+2*c; };
    for(int o=0;o<2;o++){ int sp[2]={o?0:R.w.m[1],o?0:R.w.m[0]}; int tt=t-sp[sv]; if(tt<0||tt>=P.w.m[sv]) continue; u64 Q[4]; goodPlaces(P,R,o,Q); if(!Q[kr]) continue; if(v==0&&!(Q[kr]>>tt&1)) continue; int E=2*(P.w.L-1),fs=(P.w.L-1)&1; int wf=P.w.m[fs]+R.w.m[1-fs]; u64 fm=0; for(int j=0;j<P.w.m[fs];j++) if(fend||wishOK(kf,j+sp[fs],wf)) fm|=1ull<<j; if(!fm||P.w.L<3) continue;
      if(tries++>=8) return false; F.init(P.w); F.can.assign(F.N,~0ull); F.can[0]&=Q[kr]; F.can[E]&=fm; F.can[v]&=1ull<<tt; bool ok=false; for(int r=0;r<40&&!ok;r++){ F.clear(); F.budget=200; if(!F.put(v,tt)) break; ok=F.rec([]{return true;}); } if(!ok) continue;
      REQ(checkLab(P.w,F.p)&&F.p[v]==tt&&(Q[kr]>>F.p[0]&1)); np++; int a=F.p[0],e=F.p[E]+sp[fs];
      for(int u=0;u<2*P.w.L;u++) if(F.p[u]>=0){ int W=mapv(u),T=F.p[u]+sp[sideOf(u)]; for(int kq=0;kq<4;kq++) if(Q[kq]>>a&1) for(int kp=0;kp<4;kp++) if((u>>1)==P.w.L-1||wishOK(kp,e,wf)) for(int in=0;in<2;in++){ int me=w.m[sideOf(W)],K1=inx?kp:kq,K2=inx?kq:kp; if(in){ K1=flipWish(K1,w.m[0]); K2=flipWish(K2,w.m[(L-1)&1]); } S[16*W+4*K1+K2]|=1ull<<(in?me-1-T:T); } }
      return true; } }
  return false; }
static void addLab(const Word&w,const Lab&p,SM&S){ int E=2*(w.L-1),m0=w.m[0],me=w.m[(w.L-1)&1]; for(int in=0;in<2;in++){ int f=in?m0-1-p[0]:p[0],e=in?me-1-p[E]:p[E];
  for(int v=0;v<2*w.L;v++) if(p[v]>=0){ int t=in?w.m[sideOf(v)]-1-p[v]:p[v]; for(int i=0;i<16;i++) if(((v>>1)==0||wishOK(i>>2,f,m0))&&((v>>1)==w.L-1||wishOK(i&3,e,me))) S[16*v+i]|=1ull<<t; } } }
int main(int c,char**v){ setvbuf(stdout,0,_IOLBF,0); loadTabs(v[1]); int n=atoi(v[2]); std::vector<Vec> W; if(n){ std::vector<Vec> all; allWords(n,all); for(auto&a:all){ Vec r(a.rbegin(),a.rend()); if(a<=r) W.push_back(a); } }
  else { char b[256]; while(scanf("%255s",b)==1) W.push_back(Word(b).a); }
  int part=c>3?atoi(v[3]):0,of=c>4?atoi(v[4]):1; double t0=omp_get_wtime(); long nw=0,np=0,nd=0,nl=0,nf=0,no=0,bad=0,lw=0,ex=0,hard=0,ps=0;
  #pragma omp parallel for schedule(dynamic,8) reduction(+:nw,np,nd,nl,nf,no,bad,lw,ex,hard,ps)
  for(size_t i=part;i<W.size();i+=of){ Word w(W[i]); REQ(w.n>=31&&w.m[0]<=62&&w.m[1]<=62&&inClass(w.a)); nw++; int L=w.L; SM S(32*L,0),A(32*L,0); AM am(w);
    for(int x=0;x<2*L;x++) if(isNode(w,x)){ np++; for(int j=0;j<16;j++){ u64 a=am.get(x,j>>2,j&3); A[16*x+j]=a; if(((x>>1)==0&&(j>>2))||((x>>1)==L-1&&(j&3))) continue; /* no wish at v's own step: count once */ nd+=__builtin_popcountll(a); ex+=w.m[sideOf(x)]-__builtin_popcountll(a); } }
    std::vector<std::pair<int,int>> cs; { int k=0; for(int s=0;s<L-1;s++){ k+=1+w.a[s]; cs.push_back({abs(2*k-w.n),s+1}); } std::sort(cs.begin(),cs.end()); }
    auto done=[&]{ for(size_t j=0;j<S.size();j++) if(A[j]&~S[j]) return false; return true; };
    for(auto&q:cs){ int s=q.second; Vec y(w.a.begin()+s,w.a.end()), x(w.a.begin(),w.a.begin()+s); std::reverse(x.begin(),x.end()); Piece X(x),Y(y);
      for(int o=0;o<2;o++){ join(w,Y,X,o,false,[&](int u){return u+2*s;},S,A); join(w,X,Y,o,true,[&](int u){return 2*(s-1-(u>>1))+(u&1);},S,A); }
      if(done()) break; }
    for(size_t j=0;j<S.size();j++) if(S[j]&~A[j]) bad++;
    if(done()) continue; lw++; Search F(i+7); F.init(w); int m0=w.m[0],me=w.m[(L-1)&1];
    for(int x=0;x<2*L;x++) if(isNode(w,x)) for(int j=0;j<16;j++){ if(((x>>1)==0&&(j>>2))||((x>>1)==L-1&&(j&3))) continue; u64 l=A[16*x+j]&~S[16*x+j]; nl+=__builtin_popcountll(l); }
    for(int x=0;x<2*L;x++) if(isNode(w,x)) for(int j=0;j<16;j++) while(u64 l=A[16*x+j]&~S[16*x+j]){ int t=__builtin_ctzll(l); bool ok=false; u64 m1=wishMask(j>>2,m0),m2=wishMask(j&3,me);
        ok=pieceSearch(w,x,t,j>>2,j&3,S,F,ps); if(ok&&(S[16*x+j]>>t&1)) continue; F.init(w); ok=F.find(x,t,m1,m2,10,200); if(!ok){ hard++; ok=F.find(x,t,m1,m2,300,1500)||F.find(x,t,m1,m2,100,30000); }
        if(ok){ REQ(checkLab(w,F.p)&&F.p[x]==t); nf++; addLab(w,F.p,S); REQ(S[16*x+j]>>t&1); }
        else { no++; S[16*x+j]|=1ull<<t; 
          #pragma omp critical
          printf("OPEN %s node %d place %d wishes %d %d\n",w.str().c_str(),x,t,j>>2,j&3); } } for(size_t j=0;j<S.size();j++) if(S[j]&~A[j]) bad++; }
  printf("n=%d words %ld pairs %ld demands %ld excluded %ld (met although excluded: %ld) | left after joins: %ld demands in %ld words, met by searching one piece %ld, whole tree %ld (hard %ld) | OPEN %ld | %.0fs\n",n,nw,np,nd,ex,bad,nl,lw,ps,nf,hard,no,omp_get_wtime()-t0); }
