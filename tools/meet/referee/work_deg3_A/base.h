// tables of pairs for short words, and the exact treatment of a whole word
#pragma once
#include "read.h"
struct Tab{int N=0;static const int NP=18;vector<vector<array<u32,NP>>>T; // T[n][rank][p] = mask of q, all places
 bool get(const u8*w,int L,int n,int p,int q)const{ // p, q any places; four forms
  if(p<0||q<0)return false;if(p>=NP||q>=NP)return false;if(T[n][RK.rank(w,L,n)][p]>>q&1)return true;u8 y[90];for(int i=0;i<L;i++)y[i]=w[L-1-i];int S[2]={0,0};for(int i=0;i<L;i++){S[i&1]+=CC[w[i]];S[1-(i&1)]+=OO[w[i]];}int A=S[0],B=S[(L-1)&1];if(p>=A||q>=B)return false;
  if((T[n][RK.rank(y,L,n)][q]>>p&1))return true;int P=A-1-p,Q=B-1-q;if((T[n][RK.rank(w,L,n)][P]>>Q&1))return true;if((T[n][RK.rank(y,L,n)][Q]>>P&1))return true;return false;}
 void load(const char*f){auto b=slurp(f);size_t o=0;memcpy(&N,&b[0],4);o=4;T.resize(N+1);for(int n=1;n<=N;n++){T[n].resize(RK.cnt(n));memcpy(T[n].data(),&b[o],4*NP*T[n].size());o+=4*NP*T[n].size();}}
 void save(const char*f){FILE*o=fopen(f,"wb");fwrite(&N,4,1,o);for(int n=1;n<=N;n++)fwrite(T[n].data(),4*NP,T[n].size(),o);fclose(o);}};
static Tab TB;
static bool isexc(const u8*w,int L,int n,int p,int q){int x=min(p,q),y=max(p,q);if(n==22&&L==7&&((x==2&&y==4)||(x==3&&y==5))){for(int i=0;i<7;i++)if(w[i]!=(i%2?1:3))return false;return true;}
 if(n==25&&L==9&&x==2&&y==3){static const u8 e[9]={3,1,3,1,0,1,3,1,3};return !memcmp(w,e,9);}return false;}
// may the statement (at size n >= 22) be used for this word and pair?
static bool stmt(const u8*w,int L,int n,int p,int q){if(n<22||!inD(p,q,L&1)||isexc(w,L,n,p,q))return false;
 bool O=1,E=1;for(int i=3;i<L-3;i++){if(!(w[i]&1))O=0;if((w[i]&1)||(i>3&&w[i]==w[i-1]))E=0;}
 if(L>=9&&!O&&!E)return true;W x(w,w+L);return !exclG(x,p,q);}
static bool ask(const u8*w,int L,int n,int p,int q,int below){return (n<=TB.N&&n<below&&TB.get(w,L,n,p,q))||(n<below&&stmt(w,L,n,p,q));}
// removes from need all pairs of the whole word w that a block or a cut gives from shorter words
template<size_t R>static void whole(const u8*w,int L,int n,array<u64,R>&need){
 static thread_local int sL[90],c0[90],c1[90];sL[0]=c0[0]=c1[0]=0;for(int i=0;i<L;i++){sL[i+1]=sL[i]+NN[w[i]];int s=i&1;c0[i+1]=c0[i]+(s?OO[w[i]]:CC[w[i]]);c1[i+1]=c1[i]+(s?CC[w[i]]:OO[w[i]]);}
 int sg=(L&1)?0:1;auto any=[&]{for(auto z:need)if(z)return true;return false;};
 int SB=sg?c1[L]:c0[L],SA=c0[L];(void)SA;
 // cuts
 for(int i=1;i<L;i++){int nx=sL[i],ny=n-nx;int ls=(i-1)&1,P=ls?c1[i]:c0[i],G=sg?c1[i]:c0[i];int fy=i&1,Fy=(fy?c1[L]-c1[i]:c0[L]-c0[i]);int m=min(P,Fy);
  for(int p=0;p<(int)R;p++){if(!(need[p]>>G))continue;for(int d=0;d<m;d++){if(!(need[p]>>G))break;int yes=-1;for(u64 z=need[p]>>G<<G;z;z&=z-1){int q=__builtin_ctzll(z);if(!ask(w+i,L-i,ny,d,q-G,n))continue;if(yes<0)yes=ask(w,i,nx,p,P-1-d,n);if(!yes)break;need[p]&=~(z&-z);}}}}
 {bool lowp=false;for(int p=0;p<5;p++)lowp|=need[p]!=0;if(!lowp)return;}
 // blocks
 for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=sL[i]+n-sL[L-j];if(k>PC.maxk)break;Rec*e=PC.find(Pieces::K(sL[i],n-sL[L-j],RK.rank(w,i,sL[i]),RK.rank(w+L-j,j,n-sL[L-j]),sg));if(!e)continue;const u8*M=w+i;int LM=L-i-j,m=n-k;const u16*cd=&PC.codes[e->off];signed char memo[16][16];memset(memo,-1,256);
  for(u32 z=0;z<e->n;z++){int P=cd[z]&7,q=cd[z]>>3&31;if(!(need[P]>>q&1))continue;int A=cd[z]>>8&15,B=cd[z]>>12;for(int v=0;v<2;v++){int a=A-(v==0),b=B-(v==1);if(a<0||b<0)continue;auto&mm=memo[a][b];if(mm<0)mm=ask(M,LM,m,a,b,n);if(mm){need[P]&=~(1ull<<q);break;}}}
  if(!any())return;}
 (void)SB;}
// cut pieces from the tables, up to N nodes
static void cutsfromtab(int N){for(int m=1;m<=min(TB.N,N);m++)for(u64 r=0;r<RK.cnt(m);r++){W w=RK.unrank(r,m);G g;auto f=g.strand(w,0);int B=g.cnt[g.side[f.second]];auto&F=TB.T[m][r];array<u8,5>D{};bool y=0;for(int p=0;p<5;p++)for(int d=0;d<8&&d<B;d++)if(F[p]>>(B-1-d)&1)D[p]|=1<<d,y=1;if(!y)continue;auto&E=CT.M[W2S(w)];for(int p=0;p<5;p++)E[p]|=D[p];}}
// can some rest of >= 22 nodes of this word be bound by parity? (a run of 1s and 3s, or of 2 and 0 in turn, with three letters more at each end)
static bool mayparity(const u8*w,int L){for(int k=0;k<2;k++)for(int i=0;i<L;){auto ok=[&](int x){return k==0?(w[x]&1):!(w[x]&1);};if(!ok(i)){i++;continue;}int e=i+1;while(e<L&&ok(e)&&(k==0||w[e]!=w[e-1]))e++;int n=0;for(int x=max(0,i-3);x<min(L,e+3);x++)n+=NN[w[x]];if(n>=22)return true;i=e;}
 for(int i=0;i+1<L;i++)if(!w[i]&&!w[i+1]){int n=0;for(int x=max(0,i-3);x<min(L,i+5);x++)n+=NN[w[x]];if(n>=22)return true;}return false;}
