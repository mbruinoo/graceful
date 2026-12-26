// the reading, for n >= 75 (n = 0) or one size n. All pairs (p,q) together, one choice of sides at a time.
#pragma once
#include "dfs.h"
static int MINS[90],MAXS[90];
static void sides(){static int mn[90][3][2],mx[90][3][2];for(int m=0;m<80;m++)for(int z=0;z<3;z++)for(int A=0;A<2;A++){if(!m){mn[m][z][A]=mx[m][z][A]=0;continue;}int a=999,b=-999;for(int l=0;l<4;l++)if(NN[l]<=m&&(l||z<2)){int v=A?OO[l]:CC[l],y=l?0:z+1;a=min(a,v+mn[m-NN[l]][y][1-A]);b=max(b,v+mx[m-NN[l]][y][1-A]);}mn[m][z][A]=a;mx[m][z][A]=b;}for(int m=1;m<80;m++){MINS[m]=min(mn[m][0][0],mn[m][0][1]);MAXS[m]=max(mx[m][0][0],mx[m][0][1]);}}
typedef array<u64,5> M5;
static Pieces PC; static Cuts CT;
struct Reader{int n;int nlo=0,nhi=0;/* range mode: every size nlo..nhi at once; tools leave at least 27 nodes; unread-to-the-end words go to whole() */int sg;/*0 ends on the same side*/ u8 L[90],R[90];int l=0,r=0,nl=0,nr=0;int cL[90][2],cR[90][2];u64 rkL[90],rkRr[90];int nL[90],nR[90];
 const array<u8,5>*cutp[90];string sL;
 u64 states=0,open=0;int deepest=0;int dbgcap=0;string dbgs;function<void(Reader&,const M5&)>whole;M5 need;
 static const int NC=11; struct St{M5 m[NC];};
 // classes: 0 no class; 1,2 = O (top no, yes); 3.. = E(s,t,top): s in {0,2}, two t of the right parity, top
 Reader(int n_,int sg_):n(n_),sg(sg_){cL[0][0]=cL[0][1]=cR[0][0]=cR[0][1]=0;nL[0]=nR[0]=0;need.fill(0);int mq=n?MAXS[n]-1:63;for(int p=0;p<=4;p++)for(int q=p;q<=mq;q++)if(inD(p,q,sg==0))need[p]|=1ull<<q;}
 static constexpr int GR[12]={1,5,6,7,8,9,10,11,12,13,14,64}; static constexpr int NG=55; // pairs are treated in 55 groups: one p, one range of q
 void group(int g){int p=g/11,k=g%11;gq=GR[k];gq2=GR[k+1]-1;op=p;one=true;u64 m=(k==10?~0ull:(1ull<<GR[k+1])-1)&~((1ull<<GR[k])-1);for(int x=0;x<5;x++)need[x]=x==p?need[x]&m:0;}
 // coarser groups for finite n: all p, four ranges of q
 void group4(int g){static const int B4[5]={1,5,8,11,64};u64 m=(g==3?~0ull:(1ull<<B4[g+1])-1)&~((1ull<<B4[g])-1);for(auto&x:need)x&=m;gq=B4[g];}
 bool none()const{for(auto z:need)if(z)return false;return true;}
 int par()const{return (l+r+1+sg)&1;}
 int tof(int c)const{return ((c-3)>>1&1)*2+par();} // t mod 4
 static int sof(int c){return c-3>=4?2:0;} static int topof(int c){return c==0?0:c<3?c==2:((c-3)&1);}
 int cid(int s,int t,int top)const{return 3+(s?4:0)+((t>>1)&1)*2+top;}
 void push(bool left,int x){if(left){int s=l&1;L[l]=x;cL[l+1][s]=cL[l][s]+CC[x];cL[l+1][1-s]=cL[l][1-s]+OO[x];nL[l+1]=nL[l]+NN[x];l++;rkL[l]=RK.rank(L,l,nL[l]);if(nL[l]<=28){sL.push_back('0'+x);auto it=CT.M.find(sL);cutp[l]=it==CT.M.end()?nullptr:&it->second;}else {sL.push_back('0'+x);cutp[l]=nullptr;}}
  else{int s=sg^(r&1);R[r]=x;cR[r+1][s]=cR[r][s]+CC[x];cR[r+1][1-s]=cR[r][1-s]+OO[x];nR[r+1]=nR[r]+NN[x];r++;if(nR[r]<=28){u8 y[90];for(int i=0;i<r;i++)y[i]=R[r-1-i];rkRr[r]=RK.rank(y,r,nR[r]);}}}
 void pop(bool left){if(left){l--;sL.pop_back();}else r--;}
 int rem()const{return n?n-nL[l]-nR[r]:1000;}
 // is the class possible for the unread middle?
 bool feas(int c)const{if(!c)return true;if(topof(c)&&R[0]!=0)return false;int re=rem();if(c<3)return !n||(re%2==0&&re>=2*(par()?1:2));
   int s=sof(c),t=tof(c);if(n){int nd;if(t%2==0)nd=(t/2)*4;else nd=(t/2)*4+NN[s];if(re%8!=nd%8||(re<nd))return false;}return true;}
 // inner data for the rest that starts after i letters on the left and j on the right
 bool compat(int c,int i,int j,Inner&in)const{if(c<3){for(int a=i+3;a<l;a++)if(!(L[a]&1))return false;for(int a=j+3;a<r;a++)if(!(R[a]&1))return false;in={0,0};return true;}
   int s=sof(c),t=tof(c),e=(t&1)?s:2-s;int x=s;for(int a=l-1;a>=i+3;a--){if((L[a]&1)||L[a]==x)return false;x=L[a];}x=e;for(int a=r-1;a>=j+3;a--){if((R[a]&1)||R[a]==x)return false;x=R[a];}
   int fs=l&1;in={1,s==2?1-fs:fs};return true;}
 void totals(int c,int i,int j,int T[2])const{for(int s=0;s<2;s++)T[s]=cL[l][s]-cL[i][s]+cR[r][s]-cR[j][s];int t=c<3?par():tof(c),s=c<3?1:sof(c);for(int k=0;k<t;k++){int sd=(l+k)&1;T[sd]+=CC[s];T[1-sd]+=OO[s];if(c>=3)s=2-s;}}
 // letters 1 and 3 add the same mod 2, so filler 1 is enough for O
 bool ex(int c,int i,int j,Inner in,int p,int q)const{int T[2];totals(c,i,j,T);int fs=i&1,ls=sg^(j&1);return exclF(L+i,R+j,fs^ls,Inner{in.kind,in.us^fs},T[fs],T[1-fs],p,q,topof(c));}
 bool badrest(int m,int a,int b)const{int x=min(a,b),y=max(a,b);if(m==22)return (x==2&&y==4)||(x==3&&y==5);if(m==25)return x==2&&y==3;return false;}
 void useblock(St&S,int i,int j){int k=nL[i]+nR[j];if(k>PC.maxk)return;int m=n?n-k:nlo?nlo-k:1000;if(m<(nlo?27:22))return;Rec*e=PC.find(Pieces::K(nL[i],nR[j],rkL[i],rkRr[j],sg));if(!e)return;bool same=(i&1)==(sg^(j&1));
   bool spec=(m==22||m==25);M5 f;f.fill(0);
   auto slow=[&](int c,Inner in,M5&o){int T[2];totals(c,i,j,T);int fs=i&1,ls=sg^(j&1);signed char memo[8][8];memset(memo,-1,64);const u16*cd=&PC.codes[e->off];u32 z0=0,z1=e->n;if(one){auto lo=[&](int v){return lower_bound(cd,cd+e->n,v,[](u16 a,int b){return (a&255)<b;})-cd;};int p1=op,qa=gq,qb=min(31,gq2);if(qa==qb){z0=lo(p1|qa<<3);z1=lo((p1|qa<<3)+1);}}for(u32 z=z0;z<z1;z++){int P=cd[z]&7,q=cd[z]>>3&31,A=cd[z]>>8&15,B=cd[z]>>12;if((o[P]>>q&1)||!(need[P]>>q&1))continue;for(int v=0;v<2;v++){int a=A-(v==0),b=B-(v==1);if(a>5||b>5||!inD(a,b,same))continue;if(spec&&badrest(m,a,b))continue;if(c){auto&mm=memo[a][b];if(mm<0)mm=exclF(L+i,R+j,fs^ls,Inner{in.kind,in.us^fs},T[fs],T[1-fs],a,b,false);if(mm)continue;}o[P]|=1ull<<q;break;}}};
   if(spec)slow(0,Inner{0,0},f);else for(int p=0;p<5;p++)f[p]=e->fm[p];
   bool any=0;for(int p=0;p<5;p++){f[p]&=need[p];if(f[p])any=1;}if(!any)return;
   for(int c=0;c<NC;c++){Inner in;if(!live[c])continue;M5 g=f;if(c&&compat(c,i,j,in)){bool w=0;for(int p=0;p<5;p++)if(f[p]&~S.m[c][p])w=1;if(!w)continue;g=S.m[c];for(auto&z:g)z=0;M5 h=S.m[c];slow(c,in,h);g=h;}for(int p=0;p<5;p++)S.m[c][p]|=g[p];}}
 void usecut(St&S,int i){if(!cutp[i])return;int m=n?n-nL[i]:nlo?nlo-nL[i]:1000;if(m<(nlo?27:22))return;auto&D=*cutp[i];int fs=i&1,G=cL[i][sg];bool same=fs==sg;
   for(int p=0;p<5;p++)if(need[p])for(int d=0;d<8;d++)if((D[p]>>d&1)&&(!n||d<=MINS[m]-2)){static const auto V=[]{array<array<u64,8>,2>v{};for(int s=0;s<2;s++)for(int d=0;d<8;d++)for(int q=0;q<64;q++)if(inD(d,q,s))v[s][d]|=1ull<<q;return v;}();u64 f=need[p]&(V[same][d]<<G);if(!f)continue;if(n&&(m==22||m==25))for(int q=G;q<64;q++)if((f>>q&1)&&badrest(m,d,q-G))f&=~(1ull<<q);if(!f)continue;
     for(int c=0;c<NC;c++)if(live[c]&&(f&~S.m[c][p])){Inner in;u64 g=f;if(c&&compat(c,i,0,in)){g=0;bool e0=ex(c,i,0,in,d,2),e1=ex(c,i,0,in,d,3);for(u64 z=f&~S.m[c][p];z;z&=z-1){int q=__builtin_ctzll(z)-G;bool x=q==0?ex(c,i,0,in,d,0):(q&1?e1:e0);if(!x)g|=z&-z;}}S.m[c][p]|=g;}}}
 bool live[NC];
 void setlive(){for(int c=0;c<NC;c++)live[c]=feas(c);}
 // which (p,q) are still asked for in class c (excluded pairs of the whole word are not)
 bool closed(const St&S){for(int c=0;c<NC;c++)if(live[c]){Inner in;bool cp=c&&compat(c,0,0,in);int T[2];if(topof(c))totals(c,0,0,T);
    for(int p=0;p<5;p++){u64 o=need[p]&~S.m[c][p];if(topof(c)){int S0=T[sg],mo=c<3?2:4;u64 k=0;for(int q=max(5,n?MINS[n]-1:nlo?MINS[nlo]-1:20);q<64;q++)if((q+1-S0)%mo==0)k|=1ull<<q;o&=k;}
     if(!o)continue;if(!cp)return false;for(u64 z=o;z;z&=z-1){int q=__builtin_ctzll(z);if(!ex(c,0,0,in,p,q))return false;}}}return true;}
 void rec(const St&P,bool leftread){ // called after a push, P = parent's state
  if(stopped)return;if(states>=stopat){stopped=true;return;}
  states++;St S;setlive();
  {u8 x=leftread?L[l-1]:R[r-1];for(int c=0;c<NC;c++){if(!live[c]){S.m[c]=need;continue;}int pc=0;
    if(c>0&&c<3){if(x&1)pc=c;}else if(c>=3&&!(x&1)){int s=sof(c),t=tof(c),e=(t&1)?s:2-s;/*tof uses present parity*/ if(leftread){if(x!=s)pc=pcid(x,t+1,topof(c));}else if(x!=e)pc=pcid(s,t+1,topof(c));}
    S.m[c]=P.m[pc];}}
  int re=rem();
  if(l>=4&&r>=4){}
  if(l>=3&&r>=3){if(leftread){int i=l-3;if(i>=1){for(int j=1;j+3<=r&&nL[i]+nR[j]<=PC.maxk;j++)useblock(S,i,j);usecut(S,i);}}
   else{int j=r-3;if(j>=1)for(int i=1;i+3<=l&&nL[i]+nR[j]<=PC.maxk;i++)useblock(S,i,j);if(r==3)for(int i=1;i+3<=l;i++)usecut(S,i);}
   if((!n||re>=4)&&closed(S)){deepest=max(deepest,nL[l]+nR[r]);return;}}
  if(n&&re==0){whole(*this,S.m[0]);return;}
  if(nlo){int T=nL[l]+nR[r];if(T>=nlo&&T<=nhi&&((l+r)&1)==(sg==0)){int z=0,mz=0;for(int a=max(0,l-2);a<l;a++){z=L[a]?0:z+1;mz=max(mz,z);}for(int a=r-1;a>=max(0,r-2);a--){z=R[a]?0:z+1;mz=max(mz,z);}if(mz<3)whole(*this,S.m[0]);}if(T>=nhi)return;}
  if(dbgcap&&dbgs.size())return;if(dbgcap&&nL[l]+nR[r]>dbgcap){dbgs=sL+" ... ";for(int i=r-1;i>=0;i--)dbgs+=char('0'+R[i]);dbgs+=" sg"+to_string(sg)+"\n";for(int k=0;k<NC;k++)if(live[k])for(int p=0;p<5;p++){u64 o=need[p]&~S.m[k][p];if(o){dbgs+="   class "+to_string(k)+" p"+to_string(p)+":";for(;o;o&=o-1)dbgs+=" "+to_string(__builtin_ctzll(o));dbgs+="\n";}}return;}
  if(!n&&nL[l]+nR[r]>80){if(mode==2){probe=false;return;}if(trying){stopped=true;return;}open++;if(open<4){printf("OPEN %s ... %s sg%d\n",sL.c_str(),[&]{string s;for(int i=r-1;i>=0;i--)s+=char('0'+R[i]);return s;}().c_str(),sg);}return;}
  if(mode==2){probe=ladder(S);return;}
  if(mode==1||(mode==0&&l+r==LV&&!trying)){solveNode(S);return;}
  go(S);}
 // reads the subtree with several fixed orders and a cap; true when one of them closes everything
 int mode=0;bool probe=false;string out;/* pairs left on whole words (finite n) */u64 capB=3300;
 bool ladder(const St&S){static const int PA[8][4]={{99,99,0,0},{99,99,0,-8},{99,99,0,6},{99,1,20,0},{99,1,14,0},{99,1,26,0},{1,99,0,0},{99,1,20,-8}},PB[8][4]={{1,99,0,0},{99,1,20,0},{99,1,26,0},{99,1,20,-8},{99,99,0,0},{99,1,14,0},{99,99,0,-8},{99,1,14,-6}};auto&P=gq>=7?PB:PA;int m0=mode;mode=0;trying=true;
  for(u64 b=200;b<=capB;b*=4)for(auto&z:P){FQ=z[0];MQ=z[1];LM=z[2];BI=z[3];u64 s0=states,o0=open;int d0=deepest;size_t t0=out.size();stopat=states+b;stopped=false;go(S);bool ok=!stopped;if(!ok)out.resize(t0);stopped=false;stopat=~0ull;if(ok){trying=false;mode=m0;return true;}wasted+=states-s0;states=s0;open=o0;deepest=d0;}
  trying=false;mode=m0;return false;}
 // otherwise reads one letter at the end where fewer of the four continuations then stay open, and goes on with those
 void solveNode(const St&S){if(open)return;mode=0;if(ladder(S))return;int ns[2]={0,0};bool un[2][4]={{0}};size_t t0=out.size();string ob[2];for(int sd=0;sd<2;sd++){for(int x=0;x<4;x++)if(okx(sd,x)){push(sd,x);if(parok()){u64 s0=states;mode=2;probe=true;rec(S,sd);if(!probe){un[sd][x]=1;ns[sd]++;}wasted+=states-s0;}pop(sd);}ob[sd]=out.substr(t0);out.resize(t0);}
  bool sd;if(ns[1]!=ns[0])sd=ns[1]<ns[0];else sd=gq>=7?nL[l]<=26:nL[l]<=nR[r];
  out+=ob[sd];
  for(int x=0;x<4;x++)if(un[sd][x]){push(sd,x);mode=1;rec(S,sd);pop(sd);}mode=0;}
 u64 win[8]={0};int LV=8;bool trying=false,stopped=false;u64 stopat=~0ull,wasted=0;
 int pcid(int s,int t,int top)const{return 3+(s?4:0)+((t>>1)&1)*2+top;}
 bool farq=false,midq=false; int FQ=14,MQ=6,LM=14,RM=99,BI=0,gq=0,gq2=0,op=0;bool one=false; // far q still open: only cuts help, so read the left end
 bool leftnext()const{if(r<3)return false;if(l<4)return true;if(farq)return true;if(midq&&nL[l]<LM)return true;return nL[l]<=nR[r]+BI||nR[r]>=RM;}
 bool okx(bool left,int x)const{if(n&&NN[x]>rem())return false;if(x)return true;if(left?(l>=2&&!L[l-1]&&!L[l-2]):(r>=2&&!R[r-1]&&!R[r-2]))return false;
   if(n&&rem()==1){int z=1;for(int a=l-1;a>=0&&!L[a];a--)z++;for(int a=r-1;a>=0&&!R[a];a--)z++;if(z>2)return false;}return true;}
 bool parok()const{return !(n&&rem()==0)||((l+r)&1)==(sg==0);}
 void go(const St&S){farq=midq=false;if(l>=4&&r>=3&&nL[l]<LM)for(int c=0;c<NC;c++)if(live[c])for(int p=0;p<5;p++)if((need[p]&~S.m[c][p])>>MQ)midq=true;
  if(l>=4&&r>=3)for(int c=0;c<NC&&!farq;c++)if(live[c])for(int p=0;p<5;p++)if((need[p]&~S.m[c][p])>>FQ){farq=true;if(c){Inner in;if(compat(c,0,0,in)){farq=false;for(u64 z=(need[p]&~S.m[c][p])>>FQ<<FQ;z&&!farq;z&=z-1)if(!ex(c,0,0,in,p,__builtin_ctzll(z)))farq=true;}}}
  bool lf=leftnext();for(int x=0;x<4;x++)if(okx(lf,x)){push(lf,x);if(parok())rec(S,lf);pop(lf);}}
 // split: run only the subtrees whose first D choices are given by code
 void start(int code,int D){St S;for(auto&m:S.m)m.fill(0);vector<bool>h;bool ok=true;for(int d=0;d<D&&ok;d++){farq=midq=false;bool lf=leftnext();int x=code>>(2*d)&3;if(!okx(lf,x)){ok=false;break;}push(lf,x);h.push_back(lf);}
   if(ok){states++;/* D <= 6: no tool can have been used yet */ setlive();go(S);}while(h.size()){pop(h.back());h.pop_back();}}
};

