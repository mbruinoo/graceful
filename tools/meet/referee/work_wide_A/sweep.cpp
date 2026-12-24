// Every word of U with n nodes (up to mirror), every node: is there a usable cut (U1-U5) into two good pieces (>= 31 nodes, or 18..30 and not on the BAD list)?
// usage: sweep badfile n outfile(words with their nodes without a cut) [TEST]   TEST: compares the fast rule with cut.h on every 1000th word
#include "cut.h"
static vector<vector<int>> idx; struct BM{u64 s,l;}; static vector<BM> bm; static int LM=26;
static inline u64 mk(int a,int b){return a>b?0:(((b>=63)?~0ull:((1ull<<(b+1))-1))&~((1ull<<a)-1));} // bits a..b
struct Ctx{ Word w;int L,n;Pref P;u64 Z; bool pg[64]; BM pb[64]; // Z interior zeros; for c: left part of c letters: good size? bad nodes; 
  BM qb[64];bool qg[64]; };
static bool look(const Word&w,int n,BM&b){ if(n>30){b={0,0};return true;}if(n<18)return false;b=bm[idx[w.L][w.b]];return true;}
static inline bool left_(const Ctx&C,int c,int st,bool lf){ const Word&w=C.w;int L=C.L;if(!C.pg[c]||!C.qg[c])return false; if(C.pb[c].s>>(c-1)&1)return false; if((lf?C.qb[c].l:C.qb[c].s)>>(st-c)&1)return false;
  int R=lf?!(st&1):(st&1),p=(c-1)&1,q=c&1;const int*T=C.P.s[L];const int*x=C.P.s[c];int y0=T[0]-x[0],y1=T[1]-x[1];int y[2]={y0,y1};if(x[R]>y[R])return false;int m=y[q]-x[p];if(m>6)return false; if(x[0]<7||x[1]<7||y0<7||y1<7)return false;
  u64 xz=C.Z&mk(1,c-2),yz=C.Z&mk(c+1,L-2);u64 yo=lf?yz:yz&~(1ull<<st);bool xf=xz,yf=yo;bool zl=w.at(c-1),ul=w.at(c);
  bool tl=false,tr=false;if(st==c+1){if(lf)tl=yz==mk(c+2,c+2)||yz==mk(c+2,c+3);else if(!w.at(st))tl=yz==mk(c+1,c+2);}
  if(st==L-1){if(lf)tr=!yz||yz==mk(L-2,L-2)||yz==mk(L-3,L-2);else if(!w.at(st))tr=yz==mk(L-2,L-2)||yz==mk(L-3,L-2);}else if(st==L-2){if(lf)tr=yz==mk(L-3,L-3)||yz==mk(L-4,L-3);else if(!w.at(st))tr=yz==mk(L-3,L-2);}
  if(m==6&&!(xf&&yf&&!tl&&!tr))return false; bool vint=!lf&&!w.at(st)&&st<L-1; if(!(xf||zl||!w.at(0)))return false;if(!(yf||ul||(!w.at(L-1)&&!vint)))return false;
  if(w.at(0)&&!zl&&(xz==mk(c-2,c-2)||xz==mk(c-3,c-2)))return false; if(tl)return false; return !(tr&&!(ul&&(xf||y[R]>=x[R]+2)));}
static void prep(Ctx&C,const Word&w,int n){C.w=w;C.L=w.L;C.n=n;pref(w,C.P);C.Z=~w.b&mk(1,w.L-2);for(int c=1;c<w.L;c++){int a=C.P.s[c][0]+C.P.s[c][1];C.pg[c]=C.qg[c]=false;if(a<18||n-a<18)continue;C.pg[c]=look(sub(w,0,c),a,C.pb[c]);C.qg[c]=look(sub(w,c,w.L-c),n-a,C.qb[c]);}}
int main(int c,char**a){ int n=atoi(a[2]);bool test=c>4; idx.resize(LM+1); {vector<Word> all;bm.push_back({0,0});for(int m=18;m<=30;m++)for(auto&w:allU(m)){if(w.L>LM){puts("LM");return 1;}if(idx[w.L].empty())idx[w.L].assign(1u<<w.L,0);idx[w.L][w.b]=bm.size();bm.push_back({0,0});}}
  {ifstream f(a[1]);string t,s,line;int m,v;while(getline(f,line)){istringstream is(line);is>>t>>m>>s>>v;if(t!="BAD"||m<18||m>30)continue;Word w=parse(s);Tree T(w);bool lf=v>=w.L;int st=T.step[v];auto&b=bm[idx[w.L][w.b]];(lf?b.l:b.s)|=1ull<<st;Word r=rev(w);auto&d=bm[idx[r.L][r.b]];(lf?d.l:d.s)|=1ull<<(w.L-1-st);}}
  FILE*fo=fopen(a[3],"w");auto t0=time(0); vector<Word> pre;int D=min(14,n/3);function<void(Word)> gp=[&](Word w){if(w.L==D){pre.push_back(w);return;}for(int x=0;x<2;x++){Word z{w.L+1,w.b|((u64)x<<w.L)};if(z.L>2&&!z.at(z.L-1)&&!z.at(z.L-2)&&!z.at(z.L-3))continue;gp(z);}};gp({0,0});
  Rng rr(3);for(size_t i=pre.size();i>1;i--)swap(pre[i-1],pre[rr.below(i)]);
  long words=0,pairs=0,un=0,uw=0,diff=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:words,pairs,un,uw,diff)
  for(size_t i=0;i<pre.size();i++){ string out; Ctx C,M; function<void(Word,int,int,int,int)> go=[&](Word w,int left,int tz,int m0,int m1){ int l=w.L;
      if(left==0){Word r=rev(w);if(r.b<w.b)return;words++;prep(C,w,n);prep(M,r,n);bool any=false;bool tst=test&&words%1000==0;Pref&P=C.P;
        for(int st=0;st<l;st++)for(int lf=0;lf<=w.at(st);lf++){pairs++;int R=(st&1)^lf;int tot=P.s[l][R];bool ok=false;int c0=1;/*balance*/{int lo=0,hi=l;while(lo<hi){int mid=(lo+hi+1)/2;if(2*P.s[mid][R]<=tot)lo=mid;else hi=mid-1;}c0=lo;}
          for(int k=0;k<7&&!ok;k++){int e=c0-k;if(e>=1&&e<l&&e<=st-1)ok=left_(C,e,st,lf); e=c0+k; if(!ok&&e>=1&&e<l&&e>=st+2)ok=left_(M,l-e,l-1-st,lf); e=c0-k; if(!ok&&k<2&&e>=1&&e<l&&e>=st+2)ok=left_(M,l-e,l-1-st,lf);}
          if(tst){for(int e=1;e<l;e++){auto gd=[&](const Ctx&X,int e,int s){int A=X.P.s[e][0]+X.P.s[e][1];return usable({X.w,s,(bool)lf},e,X.P)&&X.pg[e]&&X.qg[e]&&!(X.pb[e].s>>(e-1)&1)&&!((lf?X.qb[e].l:X.qb[e].s)>>(s-e)&1)&&A>0;};if(e<=st-1&&gd(C,e,st)!=left_(C,e,st,lf))diff++;int s=l-1-st;if(e<=s-1&&gd(M,e,s)!=left_(M,e,s,lf))diff++;}}
          if(!ok){un++;if(!any){out+=str(w);any=true;uw++;}out+=" "+to_string(lf?l+__builtin_popcountll(w.b&((1ull<<st)-1)):st);}}
        if(any)out+="\n"; if(out.size()>1<<20){
          #pragma omp critical
          fputs(out.c_str(),fo);out.clear();}return;}
      if(left<0)return; // letter 0
      if(tz<2){int a0=m0,a1=m1;if(l>0&&left>1){a0=max(0,m0+((l&1)==0?-1:1));a1=max(0,m1+((l&1)==1?-1:1));if(m0>1||a0>1)a0=9;if(m1>1||a1>1)a1=9;}if(a0<=1||a1<=1)go({l+1,w.b},left-1,tz+1,a0,a1);}
      go({l+1,w.b|(1ull<<l)},left-2,0,m0,m1);};
    Word w=pre[i];int m0=0,m1=0,tz=0;for(int j=0;j<w.L;j++){if(w.at(j))tz=0;else{tz++;if(j){m0=m0>1?9:max(0,m0+((j&1)==0?-1:1));m1=m1>1?9:max(0,m1+((j&1)==1?-1:1));}}}if(m0>1)m0=9;if(m1>1)m1=9; if(m0<=1||m1<=1)go(w,n-nodes(w),tz,m0,m1);
    #pragma omp critical
    fputs(out.c_str(),fo);}
  printf("n=%d words %ld pairs %ld without a cut into good pieces %ld in %ld words%s | %lds\n",n,words,pairs,un,uw,test?(diff?" TEST DIFFERENCES":" test ok"):"",(long)(time(0)-t0));fclose(fo);return diff!=0;}
