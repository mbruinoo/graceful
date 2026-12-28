// Cut lemma of lobster_every_node §2: union over all begins and asked values of the bad cuts of one side word.
#include "lob.h"
static int H=3,LM=5,LY=5,MINSIDE=6;
static bool kindOK(const int*w,int lo,int hi,int k){ if(k==1){for(int i=lo;i<hi;i++) if(!(w[i]&1)) return false; return true;}
  for(int i=lo;i<hi;i++){ if(w[i]&1) return false; if(i>lo&&w[i]==w[i-1]) return false;} return true; }
static bool tied(const int*w,int lo,int hi){ return kindOK(w,lo,hi,1)||kindOK(w,lo,hi,2); }
bool stiffSide(const int*Z,int e){ int last=Z[e-1];
  if(kindOK(Z,H,e-1,1)&&last==0) return true;
  if(kindOK(Z,H,e-1,2)){ if(Z[e-2]==2&&last==1) return true; if(Z[e-2]==0&&last==0) return true; } return false; }
static bool sidesOK(const int*w,int L){ int s[2]={0,0}; for(int i=0;i<L;i++){ int c=i&1; int a=0,b=0; switch(w[i]){case 0:a=1;break;case 1:a=1;b=1;break;case 2:a=2;b=1;break;default:a=3;b=1;} s[c]+=a; s[c^1]+=b;} return s[0]>=MINSIDE&&s[1]>=MINSIDE; }
// is the cut after letter k (M=Z[b..k-1], Y=Z[k..e-1]) bad for some begin and some asked values?
bool badCut(const int*Z,int e,int k){
  const int*Y=Z+k; int LYl=e-k; if(!sidesOK(Y,LYl)) return false;
  bool Ytied=tied(Y,1,LYl-1);
  // yok[j]: joint value parity j has an outer end that is not excluded
  bool yok[2]; for(int j=0;j<2;j++){ if(!Ytied){yok[j]=true;continue;} yok[j]=!excluded(Y,LYl,{3+j,false},{1,false})||!excluded(Y,LYl,{3+j,false},{2,false}); }
  for(int b=0;b<=H;b++){ if(k-b<LM) break; const int*M=Z+b; int LMl=k-b; if(!sidesOK(M,LMl)) continue;
    static const End C[4]={{0,false},{0,true},{3,false},{4,false}};
    for(int ci=0;ci<4;ci++){ int k0=C[ci].val==0?3:1; if(b+k0>H) continue;
      bool Mt=tied(M,k0,LMl-1); bool mok[2]; for(int eps=0;eps<2;eps++) mok[eps]= !Mt || !excluded(M,LMl,C[ci],{1+eps,true});
      for(int wp=0;wp<2;wp++){ bool good=false; for(int eps=0;eps<2;eps++) if(mok[eps]&&yok[(1+eps+wp)&1]) good=true; if(!good) return true; } } }
  return false; }
long words=0,sides=0; int mx=0; long hist[8]; int printed=0;
void check(const int*Z,int e){
  words++; if(stiffSide(Z,e)) return; sides++;
  int cnt[2]={0,0}; for(int k=H+2;k<=e-LY;k++) if(badCut(Z,e,k)) cnt[k&1]++;
  int m=max(cnt[0],cnt[1]); hist[min(m,7)]++;
  if(m>mx){mx=m;} if(m>3&&printed<10){printed++; printf("VIOLATION e=%d bad=%d Z=",e,m); for(int i=0;i<e;i++)printf("%d",Z[i]); printf(" cuts:"); for(int k=H+2;k<=e-LY;k++) if(badCut(Z,e,k)) printf(" %d",k); puts(""); fflush(stdout);} }
void report(const char*tag){ printf("%s words=%ld nonstiff=%ld max=%d hist",tag,words,sides,mx); for(int i=0;i<6;i++)printf(" %ld",hist[i]); puts(""); fflush(stdout); }
static bool classD(const int*w,int n){ for(int i=2;i<n;i++) if(!w[i]&&!w[i-1]&&!w[i-2]) return false; return true; }
int main(int argc,char**argv){ string mode=argv[1];
 if(mode=="all"){ int e=atoi(argv[2]); LM=atoi(argv[3]); LY=atoi(argv[4]); MINSIDE=atoi(argv[5]); int part=atoi(argv[6]),np=atoi(argv[7]);
   int Z[40]; function<void(int)> rec=[&](int i){ if(i==e){check(Z,e);return;} for(int c=0;c<4;c++){ if(!c&&i>=2&&!Z[i-1]&&!Z[i-2]) continue; Z[i]=c; if(i==3 && (Z[0]*64+Z[1]*16+Z[2]*4+Z[3])%np!=part) continue; rec(i+1);} };
   rec(0); report(("all e="+to_string(e)+" part "+to_string(part)).c_str()); }
 else if(mode=="reg"){ // head of H letters + two regular stretches + up to 2 changed letters
   int e=atoi(argv[2]); int ndef=atoi(argv[3]); long iters=atol(argv[4]); unsigned seed=atoi(argv[5]); H=atoi(argv[6]); LM=atoi(argv[7]); LY=atoi(argv[8]); mt19937 rng(seed);
   int Z[200];
   time_t T0=time(0); for(long it=0;it<iters;it++){ if((it&8191)==0&&time(0)-T0>480) break;
     for(int i=0;i<H;i++) Z[i]=rng()%4;
     int sw= rng()%3==0 ? H+rng()%(e-H) : e; int k1=rng()%3, k2=rng()%3; int bias=rng()%3;
     for(int i=H;i<e;i++){ int k= i<sw?k1:k2; if(k==0){ Z[i]= bias==0?1:bias==1?3:(rng()%2?1:3);} else Z[i]=((i&1)==(k==1))?0:2; }
     int nd=rng()%(ndef+1); for(int d=0;d<nd;d++){ int p= rng()%2? e-1-rng()%3 : H+rng()%(e-H); Z[p]=rng()%4; }
     if(!classD(Z,e)) continue; check(Z,e); }
   report(("reg e="+to_string(e)+" H="+to_string(H)+" seed "+to_string(seed)).c_str()); }
}
