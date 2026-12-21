// Referee end_B: independent check of WRITEUP section 2 (a),(b). Works BACKWARDS: lists every graceful tree line on m dots
// (all choices of one bracket per length without a loop), peels leaves and leaf pairs, and computes class masks by size.
// A line determines its tree, so "all lines on m dots" = "all trees on m dots, all lines"; mirrors are kept separate.
//   F[L]  classes (T=1 N=2 B=4 A=8) in which L has a chain;   F0[L] the same with slot 0 never changing hands.
// (b) says F == F0 for all L (slot 0 = v; the other end is the mirror line).
//   F2[L] the same with neither end ever changing hands (stronger form found while refereeing): F == F2 too.
// Also checked: (a) every new end hangs on the other end, both orders of a pair with a new end are two graceful inserts, no
// near-miss or one-band move makes a new end;  step 3: for every move K->K' keeping slot 0 = u, (K+v)->(K'+v) has the same classes;
// the direct near-miss description (sorted gap, one short, repair at D+2) = the flag test of eg.cpp/lines.cpp.
// usage: ./fixedend MAXN [MAXLIFT]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<int> V;      // V: a[d]=left slot of length d, a[0] unused
static U enc(const V& a){U r=0;for(size_t d=1;d<a.size();d++)r=r<<4|a[d];return r;}
static V dec(U k,int m){V a(m,0);for(int d=m-1;d;d--){a[d]=k&15;k>>=4;}return a;}
typedef vector<pair<int,int>> BR;                                               // brackets (left,right)
static BR br(const V& a){BR b;for(size_t d=1;d<a.size();d++)b.push_back({a[d],a[d]+(int)d});return b;}
static BR del(const BR& b,int s){BR r;for(auto&e:b){if(e.first==s||e.second==s)continue;r.push_back({e.first-(e.first>s),e.second-(e.second>s)});}return r;}
static bool toLine(const BR& b,int m,V& a){a.assign(m,-1);if((int)b.size()!=m-1)return false;for(auto&e:b){int l=e.second-e.first;if(l<1||l>=m||a[l]>=0)return false;a[l]=e.first;}a[0]=0;return true;}
static int other(const BR& b,int s){int o=-1,c=0;for(auto&e:b){if(e.first==s){o=e.second;c++;}if(e.second==s){o=e.first;c++;}}return c==1?o:-1;}  // -1: not a leaf
// class bits of the pair move that adds the leaves at slots x (first) and y (second) of the line b on M dots; one order only
static long nmDiff=0;
static int orderBits(const BR& b,int M,int x,int y){int m=M-2;BR H=del(b,y);int hx=x-(x>y);        // halfway line on m+1 dots
  V c(M+1,0);int lx=0;for(auto&e:H){int l=e.second-e.first;c[l]++;if(e.first==hx||e.second==hx)lx=l;}
  int dup=0,mis=0,bad=0;for(int l=1;l<=m;l++){if(c[l]==2){dup?bad=1:dup=l;}else if(c[l]==0){mis?bad=1:mis=l;}else if(c[l]>2)bad=1;}for(int l=m+1;l<=M;l++)if(c[l])bad=1;
  bool band=!bad&&dup&&mis; int ly=abs(other(b,y)-y);
  bool flagN=band&&mis==dup+1&&lx==dup&&ly==dup+2;
  // literal near-miss: shadow of x's gap in K = k longest, x at distance D=m-1-k; shadow of y's gap in H = all >=D+2, one D, nothing else; y at D+2
  BR K=del(H,hx);int k=0,mn=99;for(auto&e:K)if(e.first<hx&&hx<=e.second){k++;mn=min(mn,e.second-e.first);}
  bool lit=(k==0||mn==m-k);int D=m-1-k;if(D<1||lx!=D)lit=false;
  if(lit){int lng=0,cl=0,cd=0,co=0;for(auto&e:H){int l=e.second-e.first;bool o=e.first<y&&y<=e.second;if(l>=D+2)lng++;if(o){if(l>=D+2)cl++;else if(l==D)cd++;else co++;}}lit=cl==lng&&cd==1&&!co&&ly==D+2;}
  if(lit!=flagN)nmDiff++;
  return (band?4:0)|(lit?6:0);}
static BR lift(const BR& b,int m){BR r=b;r.push_back({0,m});return r;}           // hang v on slot 0, outside the far end
int main(int c,char**v){int N=atoi(v[1]),NL=c>2?atoi(v[2]):N;vector<unordered_map<U,array<int,3>>> S(N+1);S[2][enc(V{0,0})]={15,15,15};
  for(int M=3;M<=N;M++){long lines=0,bF=0,cnt[4]={0},diff=0,diff2=0,badA=0,badEndTwo=0,ends=0,endPairs=0,moves=0,liftBad=0,gr[4]={0};nmDiff=0;
    V a(M,0);function<void(int,array<char,16>)> go=[&](int d,array<char,16> comp){
      if(d==0){lines++;BR b=br(a);int f=0,f0=0,f2=0;V q;V lf,ot(M);for(int s=0;s<M;s++){ot[s]=other(b,s);if(ot[s]>=0)lf.push_back(s);}
        auto prev=[&](const V& k,int m){auto it=S[m].find(enc(k));return it==S[m].end()?array<int,3>{0,0,0}:it->second;};
        for(int s:lf){V K;if(!toLine(del(b,s),M-1,K))continue;moves++;auto p=prev(K,M-1);f|=p[0];if(s)f0|=p[1];if(s&&s<M-1)f2|=p[2];
          if(s==0||s==M-1){ends++;if(ot[s]!=M-1-s)badA++;}
          if(s&&M<=NL){V z;BR up=lift(b,M);if(!toLine(up,M+1,z)||!toLine(del(up,s),M,z))liftBad++;} }
        for(size_t i=0;i<lf.size();i++)for(size_t j=i+1;j<lf.size();j++){int x=lf[i],y=lf[j];if(ot[x]==y)continue;V K;BR bx=del(b,y);if(!toLine(del(bx,x),M-2,K)||M-2<2)continue;moves++;
          int bits=8|orderBits(b,M,x,y)|orderBits(b,M,y,x);auto p=prev(K,M-2);f|=p[0]&bits;if(x)f0|=p[1]&bits;if(x&&y<M-1)f2|=p[2]&bits;
          if(x==0||y==M-1){endPairs++;V z;if(x==0&&y==M-1)badA++;int e=x==0?x:y;if(ot[e]!=M-1-e)badA++;if(!toLine(del(b,y),M-1,z)||!toLine(del(b,x),M-1,z))badA++;if(bits&6)badEndTwo++;}
          if(x&&M<=NL){BR up=lift(b,M);V z;int ub=8|orderBits(up,M+1,x,y)|orderBits(up,M+1,y,x);if(!toLine(up,M+1,z)||!toLine(del(del(up,y),x),M-1,z)||ub!=bits)liftBad++;} }
        S[M][enc(a)]={f,f0,f2};if(f!=f0)diff++;if(f!=f2)diff2++;for(int i=0;i<4;i++)cnt[i]+=f>>i&1;return;}
      for(int s=0;s+d<M;s++){char p=comp[s],r=comp[s+d];if(p==r)continue;auto n=comp;for(int t=0;t<M;t++)if(n[t]==r)n[t]=p;a[d]=s;go(d-1,n);} };
    array<char,16> c0;for(int i=0;i<16;i++)c0[i]=i;go(M-1,c0);
    printf("m=%d graceful lines %ld buildable T %ld N %ld B %ld A %ld | FREE!=FIXED %ld, FREE!=BOTH ENDS FIXED %ld | moves %ld end inserts %ld pairs with new end %ld (a)-violations %ld, of class N/B %ld | lift failures %ld%s | near-miss description mismatches %ld\n",M,lines,cnt[0],cnt[1],cnt[2],cnt[3],diff,diff2,moves,ends,endPairs,badA,badEndTwo,liftBad,M<=NL?"":" (not run)",nmDiff);fflush(stdout);
    if(M>=4)unordered_map<U,array<int,3>>().swap(S[M-2]);}}
