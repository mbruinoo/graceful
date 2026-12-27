// my reader. stepB DIR step N0      : every word of n>=N0 nodes, strands may overlap
//            stepB DIR base N OUT   : every word of exactly N nodes, D used at 22..N-1; pairs left are written to OUT
#include "rb.h"
struct B{u64 x,y;unsigned char sg,p,q,a,b,k;};
// ---------- exclusion of a rest: masks over kind(3) x top(2) x sizes mod 4 (16)
// kind 0: inner letters 1/3; kind 1: 0s on side 0 (2s on side 1); kind 2: 0s on side 1. cell = (A&3)|(C&3)<<2
struct M6{unsigned short m[2][3];};           // [top][kind]
int cls(int p){return p?1+(p&3):0;}
static M6 *EX,*EX0,*EV;                               // EX: >=2 inner letters; EX0: any number of inner letters
static atomic<u64> disagree{0};
size_t ix(int p,int q,int s,int F,int L){return ((((size_t)p*5+q)*2+s)*64+F)*64+L;}
bool okF(int F){return F!=0;}
void build(){size_t N=ix(4,4,1,63,63)+1;EX=(M6*)calloc(N,sizeof(M6));EX0=(M6*)calloc(N,sizeof(M6));EV=(M6*)calloc(N,sizeof(M6));vector<thread>th;atomic<int>nx{0};
 for(int i=0;i<4;i++)th.emplace_back([&]{for(;;){int F=nx++;if(F>=64)break;if(!F)continue;Rnd r(F*31+5);for(int L=1;L<64;L++){
   // F: first three letters, first letter in the high bits; L: last three letters, LAST letter in the high bits
   W f={F>>4,F>>2&3,F&3},l={L&3,L>>2&3,L>>4};
   vector<array<unsigned short,2>>sn(4*3*50,{0,0});
   for(int kd=0;kd<3;kd++)for(int m=0;m<=15;m++){if(kd==0&&m>9)break;if(kd==0&&m>3&&m<8)continue;int fr=kd?0:min(m,4);for(int rep=0;rep<(1<<fr);rep++){W w=f;for(int j=0;j<m;j++){int s=(3+j)&1;w.push_back(kd?(s==(kd==1?0:1)?0:2):j<fr?(rep>>j&1?3:1):1);}for(int x:l)w.push_back(x);
      T t(w);int s=t.side[t.sp.back()],A=t.cnt[0],C=t.cnt[1],cell=(A&3)|(C&3)<<2;int S=t.cnt[s];
      for(int p=0;p<5;p++)for(int q=0;q<5;q++)for(int top=0;top<2;top++){int P=p?p-1:0;if(p==1)P=4;int Q;if(top){if(!q||((S-1)&3)!=q-1)continue;Q=S-1;}else{Q=q?q-1:0;if(q==1)Q=4;}
        if(P>=A-1||(!top&&Q>=S-1))continue; // too small to stand for it
        if(!s&&P==Q){if(!top&&Q+4<S-1)Q+=4;else continue;}
        bool e=excl(t,P,Q);size_t z=ix(p,q,s,F,L);auto set=[&](M6&x){auto&h=x.m[top][kd];h|=1<<cell;};
        if(e)__sync_fetch_and_or(&EX0[z].m[top][kd],(unsigned short)(1<<cell));
        if(m>=8){__sync_fetch_and_or(&EV[z].m[top][kd],(unsigned short)(1<<cell));auto&se=sn[((size_t)p*5+q)*2*2*3+0+0+(top*2+s)*3+kd];int g=e?1:0;if(se[1-g]>>cell&1)disagree++;se[g]|=1<<cell;if(e)EX[z].m[top][kd]|=1<<cell;}}}}
 }}});for(auto&t:th)t.join();}
static unsigned short PM[2][16][65536];        // bit c of rest-mask read at cells of w : PM[swap][r0+4*r1][mask]
void bperm(){for(int s=0;s<2;s++)for(int r=0;r<16;r++){int to[16];for(int c=0;c<16;c++){int a=((c&3)-(r&3))&3,b=((c>>2)-(r>>2))&3;to[c]=s?b|a<<2:a|b<<2;}
   for(int m=0;m<65536;m++){unsigned short o=0;for(int c=0;c<16;c++)if(m>>to[c]&1)o|=1<<c;PM[s][r][m]=o;}}}
// ---------- tables
struct HS{vector<atomic<u64>> v;u64 mask;atomic<u64> sz{0};HS(int lg=27):v(1ull<<lg),mask((1ull<<lg)-1){}static u64 h(u64 k){k*=0x9E3779B97F4A7C15ull;return k^k>>29;}
  int count(u64 k)const{for(u64 i=h(k)&mask;;i=(i+1)&mask){u64 x=v[i].load(memory_order_relaxed);if(x==k)return 1;if(!x)return 0;}}
  void insert(u64 k){for(u64 i=h(k)&mask;;i=(i+1)&mask){u64 x=v[i].load();if(x==k)return;if(!x){u64 e=0;if(v[i].compare_exchange_strong(e,k)){sz++;return;}if(e==k)return;}}} };
static HS SM;                         // (word,p,q) known possible
struct Tool{short P,Q;};
static int MS[200];                            // MS[m]: smallest side with a spine end on it over words with >= m nodes
int STEP,N0,THR=4;long LIMIT=0;
struct Job{int p,q,sg;bool top1,top0;};        // top0: q may be not the top; top1: may be the top
typedef unordered_map<u64,vector<Tool>> BM;    // key code(x)<<32|code(y) -> asked pairs
template<class V,class F>void thin(V&v,F f){V o;set<int>z;for(auto&x:v){auto t=f(x);if(z.insert((t.first?1+(t.first&1):0)*3+(t.second?1+(t.second&1):0)).second)o.push_back(x);}v=o;}
struct HK{size_t operator()(u64 k)const{return k*0x9E3779B97F4A7C15ull>>7;}};
static map<array<int,3>,unordered_map<u64,vector<Tool>,HK>> BW;   // for whole words: every pair the block allows, also outside D (rests to 21 nodes come from tables)
struct R{ Job J;unordered_map<u64,vector<Tool>,HK>&bm;const HS&tab;unsigned bx;  // x y codes
  int X[80],Y[80],nx=0,ny=0,NX[80],NY[80],CX[80][2],CY[80][2];u64 cx[80],cy[80];u64 reads=0,whole=0,wex=0;int deep=0,one=0;vector<string>left;FILE*o=0;
  vector<pair<short,short>>ct[80],cb[80];   // cuts: after i front letters: asked pairs of the rest; cb: back cut (rest read from the front end)
  struct BT{int i,j;const vector<Tool>*t;};vector<BT>bt;u64 budget=0;bool aborted=false;int pol=0;
  R(Job j,unordered_map<u64,vector<Tool>,HK>&b,const HS&t):J(j),bm(b),tab(t){NX[0]=NY[0]=0;memset(CX,0,sizeof CX);memset(CY,0,sizeof CY);cx[0]=cy[0]=1;}
  struct St{unsigned short ok[2][3],all[2];};
  bool rem_ok(int removed){return N0-removed>=22;}
  void addX(int c){int i=nx;X[i]=c;NX[i+1]=NX[i]+NN[c];int s=i&1;CX[i+1][s]=CX[i][s]+OWN[c];CX[i+1][!s]=CX[i][!s]+OTH[c];cx[i+1]=cx[i]<<2|c;nx++;
    auto&v=ct[nx];v.clear();if(rem_ok(NX[nx])){int ls=(nx-1)&1,z=CX[nx][ls],g=CX[nx][J.sg];if(NX[nx]<=(STEP?32:N0-22)&&J.q>=g){W w(X,X+nx);bool h=NX[nx]>=22;unique_ptr<T>t;if(h)t.reset(new T(w));
      int rs=nx&1;bool same=rs==J.sg;int DM=min(14,MS[N0-NX[nx]]-2);for(int d=0;d<=DM;d++){int Q=J.q-g;if(!pairD(d,Q,same))continue;int pl=z-1-d;if(pl<0)continue;if(nx>1&&ls==0&&pl==J.p)continue;if(nx==1&&pl!=J.p)continue;
        bool k;if(nx==1)k=J.p<OWN[c];else k=h?promised(w,*t,J.p,pl):(pl<32&&SM.count(key(cx[nx],J.p,pl)));if(k){if(J.q>=30&&Q<5)abort();v.push_back({(short)d,(short)Q});}}thin(v,[](pair<short,short>x){return x;});}}
    if(nx==1&&NX[1]<=4&&J.q>=CX[1][J.sg]&&!STEP){} }
  void addY(int c){int i=ny;Y[i]=c;NY[i+1]=NY[i]+NN[c];int s=(J.sg+i)&1;CY[i+1][s]=CY[i][s]+OWN[c];CY[i+1][!s]=CY[i][!s]+OTH[c];cy[i+1]=cy[i]<<2|c;ny++;
    auto&v=cb[ny];v.clear();if(rem_ok(NY[ny])&&NY[ny]<=(STEP?32:N0-22)){int ls=(J.sg+ny-1)&1,z=CY[ny][ls],g=CY[ny][0];if(J.p>=g&&J.q<CY[ny][J.sg]){W w(Y,Y+ny);bool h=NY[ny]>=22;unique_ptr<T>t;if(h)t.reset(new T(w));
      int rs=(J.sg+ny)&1;int DM=min(14,MS[N0-NY[ny]]-2);for(int d=0;d<=DM;d++){int P=J.p-g;if(!pairD(P,d,rs==0))continue;int pl=z-1-d;if(pl<0)continue;if(ny==1?pl!=J.q:(ls==J.sg&&pl==J.q))continue;bool k=ny==1?J.q<OWN[c]:h?promised(w,*t,J.q,pl):(pl<32&&J.q<32&&SM.count(key(cy[ny],J.q,pl)));if(k)v.push_back({(short)P,(short)d});}}}}
  // allowed kinds of the inner letters of the rest that starts after i front letters and ends before j back letters (bits)
  int kinds(int i,int j){int nr=N0-NX[i]-NY[j];int l3=ny-j>=3?NY[j+3]-NY[j]:12,f3=nx-i>=3?NX[i+3]-NX[i]:12,k=7;
    for(int t=i+3;t<nx;t++){if(NX[t+1]-NX[i]>nr-l3)break;int c=X[t],s=t&1;k&=(c&1)?1:(c==0?(s?4:2):(s?2:4));if(!k)return 0;}
    for(int t=j+3;t<ny;t++){if(NY[t+1]-NY[j]>nr-f3)break;int c=Y[t],s=(J.sg+t)&1;k&=(c&1)?1:(c==0?(s?4:2):(s?2:4));if(!k)return 0;}return k;}
  // (P,Q) of rest (i,j): where is it surely not excluded
  void apply(St&st,int i,int j,int K,int P,int Q,bool wt){if(mayLone(i,j,P,Q))return; // K kinds in w's sides; wt: Q is the top place exactly if q is
    if(!K){for(int t=0;t<2;t++){for(int k=0;k<3;k++)st.ok[t][k]=0xFFFF;st.all[t]=0xFFFF;}return;}
    if(nx-i<3||ny-j<3)return;int F=X[i]<<4|X[i+1]<<2|X[i+2],L=Y[j]<<4|Y[j+1]<<2|Y[j+2];if(!F||!L)return;int s0=i&1,s1=(J.sg+j)&1,sw=s0;
    bool small=N0-NX[i]-NY[j]<=26;const M6&e=(small?EX0:EX)[ix(cls(P),cls(Q),s0!=s1,F,L)];int r0=(CX[i][0]+CY[j][0])&3,r1=(CX[i][1]+CY[j][1])&3;
    for(int t=0;t<2;t++){unsigned short g[3];unsigned short al=0xFFFF,every=0xFFFF;for(int k=0;k<3;k++){int rk=k&&sw?3-k:k;unsigned short x=~PM[sw][r0|r1<<2][e.m[wt?t:0][rk]];g[k]=x;every&=x;if((K&~Kr)>>k&1)al&=x;}
      if(small)al=every;st.all[t]|=al;for(int k=0;k<3;k++)st.ok[t][k]|=small?every:((K>>k&1)?g[k]:0xFFFF);}
    // if w has kind k and k is not allowed for the rest, that case cannot occur
  }
  // Kr: kinds that agree with every letter read at position >= 3 from its end.  If w has no kind but the rest has kind k, then k is not in Kr
  // (the letters not read all lie inside the rest), so for such w only the kinds outside Kr have to be feared
  int Kr=7;void setKr(){Kr=7;for(int t=3;t<nx;t++){int c=X[t],s=t&1;Kr&=(c&1)?1:(c==0?(s?4:2):(s?2:4));}for(int t=3;t<ny;t++){int c=Y[t],s=(J.sg+t)&1;Kr&=(c&1)?1:(c==0?(s?4:2):(s?2:4));}}
  unsigned short live[2];                       // sizes mod 4 that can occur
  void setlive(){for(int t=0;t<2;t++){live[t]=0;if(!(t?J.top1:J.top0))continue;for(int c=0;c<16;c++){int A=c&3,C=c>>2;if(!STEP&&((A+C-N0)&3))continue;if(t&&(((J.sg?C:A)-J.q-1)&3))continue;live[t]|=1<<c;}}}
  bool closed(St&st){int K=kinds(0,0);int F=nx>=3?X[0]<<4|X[1]<<2|X[2]:0,L=ny>=3?Y[0]<<4|Y[1]<<2|Y[2]:0;const M6*e=F&&L?&EX[ix(cls(J.p),cls(J.q),J.sg,F,L)]:0;
    for(int t=0;t<2;t++){if(live[t]&~st.all[t])return false;for(int k=0;k<3;k++)if(K>>k&1){unsigned short z=st.ok[t][k];if(e)z|=e->m[t][k]|~EV[e-EX].m[t][k];if(live[t]&~z)return false;}}return true;}
  // could the rest (i,j) with places (P,Q) be one of the exceptions of D?  yes unless its size or a letter read says no
  bool mayLone(int i,int j,int P,int Q){int m=N0-NX[i]-NY[j];if(m>25)return false;int a=min(P,Q),b=max(P,Q);static const W e1=sw("3131313"),e2=sw("313101313");const W*e=0;if((a==2&&b==4)||(a==3&&b==5))e=&e1;if(a==2&&b==3)e=&e2;if(!e)return false;int z=nodes(*e);if(STEP?m>z:m!=z)return false;
    for(int t=i;t<nx&&t-i<(int)e->size();t++)if(X[t]!=(*e)[t-i])return false;for(int t=j;t<ny&&t-j<(int)e->size();t++)if(Y[t]!=(*e)[t-j])return false;return true;}
  bool evid(){for(int i=1;i<=nx;i++)if(ct[i].size()&&!kinds(i,0))for(auto&x:ct[i])if(!mayLone(i,0,x.first,x.second))return true;for(int j=1;j<=ny;j++)if(cb[j].size()&&!kinds(0,j))for(auto&x:cb[j])if(!mayLone(0,j,x.first,x.second))return true;for(auto&b:bt)if(!kinds(b.i,b.j))for(auto&x:*b.t)if(!mayLone(b.i,b.j,x.P,x.Q))return true;return false;}
  bool eval(St&st){if(evid())return true;setKr();for(int i=nx;i>=1;i--)if(ct[i].size()){int K=kinds(i,0);for(auto&x:ct[i])apply(st,i,0,K,x.first,x.second,true);}
    for(int j=ny;j>=1;j--)if(cb[j].size()){int K=kinds(0,j);for(auto&x:cb[j])apply(st,0,j,K,x.first,x.second,false);}
    if(closed(st))return true;
    for(int z=bt.size()-1;z>=0;z--){auto&b=bt[z];int K=kinds(b.i,b.j);if(K&&(nx-b.i<3||ny-b.j<3))continue;for(auto&x:*b.t)apply(st,b.i,b.j,K,x.P,x.Q,false);if(!(z&3)&&closed(st))return true;}
    return closed(st);}
  void addblocks(bool front){if(front){for(int j=1;j<=ny;j++){if(NX[nx]+NY[j]>min(28,N0-22))break;auto it=bm.find(cx[nx]<<32|cy[j]);if(it!=bm.end())bt.push_back({nx,j,&it->second});}}
    else for(int i=1;i<=nx;i++){if(NX[i]+NY[ny]>min(28,N0-22))break;auto it=bm.find(cx[i]<<32|cy[ny]);if(it!=bm.end())bt.push_back({i,ny,&it->second});}}
  bool z2(int*A,int n){return n>=2&&!A[n-1]&&!A[n-2];}
  int WN=0; void wholeword(W w){if(!no000(w))return;T t(w);if(t.side[t.sp.back()]!=J.sg)return;if(J.q>=t.cnt[J.sg]||J.p>=t.cnt[0])return;if(!J.sg&&J.p==J.q)return;whole++;
    if(excl(t,J.p,J.q)){wex++;return;}if(lone(w,J.p,J.q))return;int m=w.size();if(m>=40)abort();
    auto have=[&](const W&r,int P,int Q){int n=nodes(r);if(P<0||Q<0)return false;if(r.size()==1)return P==Q&&P<OWN[r[0]];T u(r);int C=u.cnt[u.side[u.sp.back()]];if(P>=u.cnt[0]||Q>=C)return false;if(n>=22)return promised(r,u,P,Q);return SM.count(key(code(r),P,Q))>0;};
    for(int rev=0;rev<2;rev++){W v=rev?rv(w):w;int P=rev?J.q:J.p,Q=rev?J.p:J.q;int c[2]={0,0};for(int i=1;i<m;i++){int s=(i-1)&1;c[s]+=OWN[v[i-1]];c[!s]+=OTH[v[i-1]];W a(v.begin(),v.begin()+i),b(v.begin()+i,v.end());int z=c[s],g=c[J.sg];if(Q<g)continue;
        for(int d=0;d<z;d++)if(have(b,d,Q-g)&&have(a,P,z-1-d))return;}}
    auto bw=BW.find({J.p,J.q,J.sg});if(bw!=BW.end())for(int i=1;i<m;i++){W a(w.begin(),w.begin()+i);int na=nodes(a);if(na>27)break;for(int j=1;i+j<m;j++){W b(w.end()-j,w.end());reverse(b.begin(),b.end());if(na+nodes(b)>28)break;auto it=bw->second.find(code(a)<<32|code(b));if(it==bw->second.end())continue;W r(w.begin()+i,w.end()-j);for(auto&x:it->second)if(have(r,x.P,x.Q))return;}}
    left.push_back(ws(w)+" "+to_string(J.p)+" "+to_string(J.q));}
  void go(St st){reads++;if(budget&&reads>budget){aborted=true;return;}deep=max(deep,NX[nx]+NY[ny]);one=max(one,max(NX[nx],NY[ny]));
    int remn=N0-NX[nx]-NY[ny];
    if(!STEP&&remn==0){W w(X,X+nx);for(int j=ny-1;j>=0;j--)w.push_back(Y[j]);wholeword(w);return;}
    if(eval(st))return;
    if(STEP&&(NX[nx]>N0-4||NY[ny]>N0-4)){if(left.size()<1&&getenv("DBG")){printf("K %d Kr %d bt %zu live %x %x\n",kinds(0,0),Kr,bt.size(),live[0],live[1]);int F=X[0]<<4|X[1]<<2|X[2],L=Y[0]<<4|Y[1]<<2|Y[2];auto&e=EX[ix(cls(J.p),cls(J.q),J.sg,F,L)];for(int t=0;t<2;t++)printf("t%d all %x ok %x %x %x ex %x %x %x\n",t,st.all[t],st.ok[t][0],st.ok[t][1],st.ok[t][2],e.m[t][0],e.m[t][1],e.m[t][2]);for(auto&b:bt)for(auto&x:*b.t)printf(" i%d j%d K%d asks %d %d\n",b.i,b.j,kinds(b.i,b.j),x.P,x.Q);}if(left.size()<20)left.push_back(ws(W(X,X+nx))+" .. "+ws(rv(W(Y,Y+ny)))+" p"+to_string(J.p)+" q"+to_string(J.q)+" s"+to_string(J.sg));else aborted=true;return;}
    bool fr;{int I=-1,Jj=0;for(int i=1;i<=nx&&I<0;i++)if(ct[i].size())I=i;if(I<0)for(int j=1;j<=ny&&I<0;j++)if(cb[j].size())I=0,Jj=j;if(I<0&&bt.size())I=bt[0].i,Jj=bt[0].j;
      if(I<0)fr=(J.q>=12&&NX[nx]<=28)||NX[nx]<=NY[ny]+(pol==1?6:pol==2?-4:0);
      else{int m=nx-I,k=ny-Jj;if(m<3||k<3)fr=m<3&&(k>=3||m<=k+(pol==1?2:0));else fr=NX[nx]<=NY[ny]||(J.q>=12&&NX[nx]<=40);}}
    size_t sv=bt.size();for(int c=3;c>=0;c--){if(aborted)return;if(!STEP&&NN[c]>remn)continue;if(fr){if(!c&&z2(X,nx))continue;addX(c);addblocks(true);go(st);nx--;}else{if(!c&&z2(Y,ny))continue;addY(c);addblocks(false);go(st);ny--;}bt.resize(sv);}}
};
int main(int c,char**v){string dir=v[1];STEP=string(v[2])=="step";N0=atoi(v[3]);int only=getenv("ONLY")?atoi(getenv("ONLY")):-1;setvbuf(stdout,0,_IOLBF,0);
 bool CL=string(v[2])=="close",FI=string(v[2])=="filter";if(!CL&&!FI){build();bperm();}printf("representatives that disagree within a class: %llu\n",(u64)disagree);
 vector<B>bl;{ifstream f(dir+"/blocks.bin",ios::binary);B b;while(f.read((char*)&b,sizeof b))bl.push_back(b);}for(string s:{"/small.bin","/tiny.bin","/closed.bin"}){ifstream f(dir+s,ios::binary);u64 k;while(f.read((char*)&k,8))SM.insert(k);}
 int DROP=getenv("DROP")?atoi(getenv("DROP")):0;
 map<array<int,3>,unordered_map<u64,vector<Tool>,HK>>bm;size_t z=0,used=0;for(auto&b:bl){if(DROP&&++z%DROP==0)continue;
   if(b.x>>31||b.y>>31)abort();auto put=[&](u64 x,u64 y,int p,int q,int a,int bb){int nl=(63-__builtin_clzll(x))/2,ml=(63-__builtin_clzll(y))/2;bool same=(nl&1)==((b.sg+ml)&1);auto&w=bm[{p,q,b.sg}][x<<32|y];if(pairD(a-1,bb,same)&&a-1<=5)w.push_back({(short)(a-1),(short)bb});if(pairD(a,bb-1,same)&&a<=5)w.push_back({(short)a,(short)(bb-1)});used++;if(!STEP){auto&v=BW[{p,q,b.sg}][x<<32|y];if(a)v.push_back({(short)(a-1),(short)bb});if(bb)v.push_back({(short)a,(short)(bb-1)});}};
   if(b.p<=4)put(b.x,b.y,b.p,b.q,b.a,b.b);if(b.q<=4)put(b.y,b.x,b.q,b.p,b.b,b.a);}
 for(auto&m:bm)for(auto&k:m.second){auto&w=k.second;sort(w.begin(),w.end(),[](Tool a,Tool b){return a.P*64+a.Q<b.P*64+b.Q;});w.erase(unique(w.begin(),w.end(),[](Tool a,Tool b){return a.P==b.P&&a.Q==b.Q;}),w.end());if(STEP)thin(w,[](Tool x){return make_pair(x.P,x.Q);});}
 {for(int i=0;i<200;i++)MS[i]=99;set<array<int,3>>cur{{0,0,0}},all;for(int st=0;cur.size();st++){set<array<int,3>>nw;for(auto s:cur)for(int x=0;x<4;x++){array<int,3>t={s[1]+OWN[x],s[0]+OTH[x],x?0:s[2]+1};if(t[2]>2||t[0]+t[1]>N0+4)continue;if(all.insert(t).second)nw.insert(t);}cur=nw;}
   for(auto&s:all)MS[s[0]+s[1]]=min(MS[s[0]+s[1]],s[0]);for(int i=N0+3;i>=0;i--)MS[i]=min(MS[i],MS[i+1]);printf("smallest side: 22 nodes and more %d, 26 %d, 46 %d\n",MS[22],MS[26],N0>46?MS[46]:-1);}
 // close DIR .. 17 .. 21 nodes: pairs reached by joining two shorter words or by a block around a shorter word
 if(CL){unordered_map<u64,vector<Tool>,HK>none;ofstream o(dir+"/closed.bin",ios::binary);for(int n=17;n<=21;n++){vector<W>ws_;function<void(W&,int)>g=[&](W&w,int m){if(m==n){ws_.push_back(w);return;}for(int x=0;x<4;x++)if(m+NN[x]<=n){w.push_back(x);if(no000(w))g(w,m+NN[x]);w.pop_back();}};W w;g(w,0);atomic<size_t>nx{0};atomic<u64>nw{0},no{0};mutex mu;vector<thread>th;
    for(int i=0;i<4;i++)th.emplace_back([&]{vector<u64>out;for(;;){size_t j=nx++;if(j>=ws_.size())break;W&w=ws_[j];W r=rv(w);if(code(r)<code(w))continue;T t(w);int s=t.side[t.sp.back()],A=t.cnt[0],C=t.cnt[s];
        for(int p=0;p<A;p++)for(int q=0;q<C;q++){if((!s&&p==q)||SM.count(key(code(w),p,q))||excl(t,p,q))continue;bool ok=false;for(int z=0;z<4&&!ok;z++){int P=z&2?A-1-p:p,Q=z&2?C-1-q:q;W u=w;if(z&1){u=r;swap(P,Q);}if(P>4&&z>1&&0)continue;auto it=bm.find({P,Q,s});R x({P,Q,s,true,true},it==bm.end()?none:it->second,SM);x.wholeword(u);ok=x.whole&&x.left.empty();}
           if(ok){nw++;for(u64 k:{key(code(w),p,q),key(code(r),q,p),key(code(w),A-1-p,C-1-q),key(code(r),C-1-q,A-1-p)}){SM.insert(k);out.push_back(k);}}else no++;}}
        lock_guard<mutex>l(mu);o.write((char*)out.data(),out.size()*8);});for(auto&t:th)t.join();printf("close %d: %zu words, new %llu, not shown %llu, table %llu\n",n,ws_.size(),(u64)nw,(u64)no,(u64)SM.sz);}return 0;}
 if(FI){unordered_map<u64,vector<Tool>,HK>none;string x;int p,q;long a=0,b=0;while(cin>>x>>p>>q){W w=sw(x);int s=(w.size()-1)&1;auto it=bm.find({p,q,s});N0=nodes(w);R r({p,q,s,true,true},it==bm.end()?none:it->second,SM);r.wholeword(w);a++;if(r.left.size()){b++;cout<<"not built "<<x<<" "<<p<<" "<<q<<"\n";}}fprintf(stderr,"filter: %ld pairs, %ld left\n",a,b);return 0;}
 // smallest size of the last end's side for words of >= N0 (step) or = N0 (base) nodes; and largest
 int mn=99,mx=0;{ set<array<int,4>>cur;cur.insert({0,0,0,0});set<array<int,4>>all=cur;while(cur.size()){set<array<int,4>>nw;for(auto s:cur)for(int x=0;x<4;x++){int a=s[1]+OWN[x],b=s[0]+OTH[x];array<int,4>t={a,b,x?0:s[2]+1,0};if(t[2]>2||a+b>(STEP?N0+3:N0))continue;if(s[0]+s[1]+0==0&&s[2]==0){t={OWN[x],OTH[x],x?0:1,0};}if(all.insert(t).second)nw.insert(t);}cur=nw;}
   for(auto&s:all){int n=s[0]+s[1];if(STEP?n>=N0:n==N0)mn=min(mn,s[0]),mx=max(mx,s[0]);}}
 printf("side of a spine end: at least %d%s\n",mn,STEP?"":(", at most "+to_string(mx)).c_str());
 vector<Job>js;int qm=STEP?33:mx-1;for(int q=1;q<=qm;q++)for(int p=0;p<=min(4,q);p++)for(int sg=0;sg<2;sg++){if(!pairD(p,q,!sg))continue;js.push_back({p,q,sg,q+1>=mn,STEP||q+1<mx});}
 stable_sort(js.begin(),js.end(),[](Job a,Job b){return a.q<b.q;});
 atomic<int>nx{0};mutex mu;u64 R0=0,W0=0,E0=0,open=0;int dp=0,on=0;vector<string>lf;vector<thread>th;unordered_map<u64,vector<Tool>,HK>none;
 for(int i=0;i<4;i++)th.emplace_back([&]{for(;;){int j=nx++;if(j>=(int)js.size())break;if(only>=0&&j%only)continue;Job J=js[j];auto it=bm.find({J.p,J.q,J.sg});R*r=0;auto t0=chrono::steady_clock::now();
    if(getenv("JP")&&(J.p!=atoi(getenv("JP"))||J.q!=atoi(getenv("JQ"))||J.sg!=atoi(getenv("JS"))))continue;
    for(int a=0;a<(STEP?6:1);a++){delete r;r=new R(J,it==bm.end()?none:it->second,SM);r->pol=a%3;if(STEP)r->budget=a<3?3000000:400000000;r->setlive();r->go(R::St{});if(!r->aborted&&r->left.empty())break;}
    lock_guard<mutex>l(mu);R0+=r->reads;W0+=r->whole;E0+=r->wex;dp=max(dp,r->deep);on=max(on,r->one);double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    if(r->left.size()||r->aborted){open++;if(STEP)printf("OPEN p%d q%d s%d%s: %s\n",J.p,J.q,J.sg,r->aborted?" (budget)":"",r->left.size()?r->left[0].c_str():"");}
    if(s>10)printf("  p%d q%d s%d: %llu readings, policy %d, %.0f s\n",J.p,J.q,J.sg,r->reads,r->pol,s);for(auto&x:r->left)lf.push_back(x);delete r;}});
 for(auto&t:th)t.join();printf("%s %d: jobs %zu readings %llu whole words %llu excluded %llu deepest %d one end %d; %s %zu\n",v[2],N0,js.size(),R0,W0,E0,dp,on,STEP?"jobs open":"left",STEP?(size_t)open:lf.size());
 if(!STEP&&c>4){ofstream o(v[4]);for(auto&x:lf)o<<x<<"\n";}}
