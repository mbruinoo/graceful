// cutA SEED WORDS MODE : MODE 0 = cut statement at a given split, 1 = corollary (same side, q>=p+2, p>=24, q<=A-26); 2 = corollary with p>=16, q<=A-17
#include "lab.h"
mt19937 R;int rnd(int a){return R()%a;}
string base(int kind,int n){static const vector<string> per={"1","20","02","01","10","001","0012","120","2001","21","12","22","0011","1002","2","00201"};string w;
 while(sz(w)<n){if(kind==0)w+=char('0'+rnd(3));else if(kind==1){string p=per[rnd(per.size())];for(int r=1+rnd(8);r--;)w+=p;}else{const string&p=per[(kind-2)%per.size()];w+=p;if(rnd(9)==0)w+=char('0'+rnd(3));}
  size_t z;while((z=w.find("000"))!=string::npos)w[z+1]='1'+rnd(2);}
 return w;}
int main(int c,char**v){int seed=atoi(v[1]),N=atoi(v[2]),mode=atoi(v[3]);R.seed(seed);Build B;ll asked=0,built=0,bad=0,hyp=0,p25=0,near=0,wT=0,skip=0,zero=0;
 for(int it=0;it<N;it++){string w=base(rnd(18),50+rnd(70));int n=sz(w),L=(w.size()-1)&1,A=cnt(w,0,0),T=cnt(w,0,L);
  auto run=[&](size_t i,int p,int q){string x=w.substr(0,i),y=w.substr(i);int de=cnt(x,0,0)-1-p,ep=q-cnt(x,0,L);int sx=(i-1)&1,z=cnt(x,0,sx),tx=cnt(x,0,sx);bool xs=!sx,ys=((w.size()-i-1)&1)==0;
   asked++;if(sz(x)==25||sz(y)==25)p25++;if(!de||!ep)zero++;
   string xx=x,yy=y;auto nr=[&](string s){for(size_t k=3;k+3<s.size();k++)for(char ch='0';ch<'3';ch++){string t=s;t[k]=ch;if(ptype(t))return true;}return false;};if(nr(x)||nr(y))near++;
   int d=-1;if(de>=1&&ep>=1){for(int e=1;e<=4;e++)if(!(xs&&e==de)&&!(ys&&e==ep)){d=e;break;}}else d=5;
   // hypotheses of T, piece by piece, as README 43.1 states them
   bool ok=d>=0&&d<z&&d<cnt(y,0,0)&&p>=0&&p<cnt(x,0,0)&&ep<cnt(y,0,(y.size()-1)&1)&&lowT(de,d,xs)&&lowT(d,ep,ys)&&sz(x)>=19&&sz(y)>=19;(void)tx;
   if(!ok){wT++;printf("T NOT APPLICABLE %s cut %zu p %d q %d\n",w.c_str(),i,p,q);return;}
   if(excluded(x,p,z-1-d)||excluded(y,d,ep)){hyp++;printf("EXCLUDED PIECE %s cut %zu p %d q %d\n",w.c_str(),i,p,q);return;}
   V a=B.solve(x,p,z-1-d),b=B.solve(y,d,ep);if(a.empty()||b.empty()){skip++;return;}V o=B.join(x,a,y,b);if(check(w,p,q,o))built++;else{bad++;printf("WRONG %s cut %zu p %d q %d\n",w.c_str(),i,p,q);}};
  if(mode==0){for(int rep=0;rep<6;rep++){V sp;for(size_t i=1;i<w.size();i++){string x=w.substr(0,i),y=w.substr(i);if(sz(x)>=25&&sz(y)>=25&&!ptype(x)&&!ptype(y))sp.push_back(i);}if(sp.empty())break;
    size_t i=rnd(3)?sp[rnd(sp.size())]:(rnd(2)?sp[0]:sp.back());int ax=cnt(w.substr(0,i),0,0),t=cnt(w.substr(0,i),0,L);int de=rnd(2)?rnd(6):rnd(ax),ep=rnd(2)?rnd(6):rnd(T-t);if(de>=ax||ep>=T-t)continue;if((!de&&ep>=5)||(!ep&&de>=5))continue;run(i,ax-1-de,t+ep);}}
  else{if(L)continue;bool pf=false;for(size_t i=1;i<w.size();i++)for(string s:{w.substr(0,i),w.substr(i)})if(sz(s)>=25&&ptype(s))pf=true;if(pf)continue;
   for(int rep=0;rep<6;rep++){int lo=mode==2?16:24,hi=A-(mode==2?17:26);if(hi-lo<2)break;int p=rnd(3)?lo+rnd(hi-lo-1):lo,q=rnd(2)?min(hi,p+2+rnd(6)):p+2+rnd(hi-p-1);
    int tgt[2]={q-p<=5?p+1:p+2,q-p<=5?p+2:p+3};size_t i=0;for(size_t j=1;j<w.size()&&!i;j++){int a=cnt(w.substr(0,j),0,0);if(a==tgt[0]||a==tgt[1])i=j;}if(!i){printf("NO SPLIT %s %d %d\n",w.c_str(),p,q);bad++;continue;}
    string x=w.substr(0,i),y=w.substr(i);if(sz(x)<25||sz(y)<25){printf("SHORT PIECE\n");bad++;}run(i,p,q);}}
  (void)n;}
 printf("seed %d mode %d: asked %lld, built and checked %lld, wrong %lld, T not applicable %lld, piece excluded %lld, search gave up %lld | piece of exactly 25: %lld, one letter from parity-type: %lld, delta or eps 0: %lld\n",seed,mode,asked,built,bad,wT,hyp,skip,p25,near,zero);}
