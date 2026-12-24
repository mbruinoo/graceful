// Lemma 2, small pieces: for n = N1..N2 every pair (w,v) that has a cut with |g|<=G and a LEFT part of <= 30 nodes must have a usable cut into good pieces
// (>= 31 nodes, or 18..30 nodes and not on the BAD list). Letters are read from the left one at a time; what is not yet read counts against a cut.
// usage: pre badfile N1 N2 G
#include "cut.h"
static unordered_set<string> bad; static bool good(const Word&w,int st,bool lf){int n=nodes(w);if(n>30)return true;if(n<18)return false;Word r=rev(w);WV a{w,st,lf};if(r.b<w.b)a=mir(a);string k=str(a.w)+(lf?"L":"S")+to_string(a.st);return !bad.count(k);}
static bool SHOW=getenv("SHOW");
struct Run{ int tot[2],n,R,b,G; long nodesv=0,closed=0,full=0,fail=0; Word w; int st; bool lf,vk; int kind; Pref P; struct Beg{Word w;int st,R,kind,tz,m0,m1;}; vector<Beg>*col=nullptr; // kind of v: 0 node with leaf,1 bare node,2 leaf ; st=-1 not read yet
  bool someCut(){ int l=w.L; auto&s=P.s; for(int c=5;c<l;c++){ int xs=s[c][0]+s[c][1]; int A[2]={s[c][0],s[c][1]},B[2]={tot[0]-A[0],tot[1]-A[1]}; if(min({A[0],A[1],B[0],B[1]})<7)continue; int g=A[R]-B[R]; bool l1=w.at(c-1),l2=w.at(c); int p1=(c-1)&1,p2=c&1;
      if(st<0||st>=c+1){ // left cut
        int M=B[p2]-A[p1];if(g<=0&&M<=6&&n-xs>=31&&xs>=18){ bool xf=false,yf=false;for(int i=1;i<c-1;i++)if(!w.at(i))xf=true;int zs=0,first=99,lastz=0;for(int i=c+1;i<l;i++)if(!w.at(i)){if(i!=st||kind==2)yf=true;zs++;first=min(first,i);lastz=i;}
          bool u3=xf||l1||!w.at(0),u4=yf||l2||(b==0&&kind!=1); bool ok=u3&&u4&&(M<6||(xf&&yf));
          if(ok&&w.at(0)&&!l1&&tightR(sub(w,0,c),c-1,false))ok=false;
          if(ok){ bool mayTl= (st==c+1)||(st<0&&l==c+1); if(mayTl&&st==c+1&&zs&&lastz>c+3)mayTl=false; if(mayTl&&st==c+1&&kind==0)mayTl=false; if(mayTl&&st==c+1&&kind==2&&l>c+2&&w.at(c+2))mayTl=false; if(mayTl&&st==c+1&&kind==1&&l>c+2&&w.at(c+2))mayTl=false; if(mayTl)ok=false;}
          if(ok){ bool mayTr=true; // far tight: all bare letters of y form the run beside v near the far end
            if(zs){ int v=st<0?l:st; if(first<v-3&&(n-0)>0)mayTr=st>=0?true:true; // a bare letter more than 3 steps before v cannot belong to the run
              if(first<v-3)mayTr=false; }
            if(mayTr&&(M==6||!(l2&&(xf||g<=-2))))ok=false;}
          if(ok&&!good(sub(w,0,c),c-1,false))ok=false; if(ok)return true; } }
      if(st>=0&&st<=c-2){ // right cut: y' = left part (known), x' = the rest
        int M=A[p1]-B[p2];if(g>=0&&M<=6&&n-xs>=31&&xs>=18){ Word y=sub(w,0,c);bool yf=false,xf=false;for(int i=1;i<c-1;i++)if(!w.at(i)&&!(i==st&&kind!=2))yf=true;int lastz=0;for(int i=c+1;i<l;i++)if(!w.at(i))xf=true,lastz=i;
          bool vint=kind==1&&st>0; bool ok=(xf||l2||!b)&&(yf||l1||(!w.at(0)&&!vint))&&(M<6||(xf&&yf)); if(ok&&!l2&&b&&lastz<=c+2)ok=false;
          if(ok&&tightR(y,st,lf))ok=false; if(ok&&tightL(y,st,lf)&&(M==6||!(l1&&(xf||g>=2))))ok=false; if(ok&&!good(y,st,lf))ok=false; if(ok)return true; } } }
    return false;}
  void rec(int tz,int m0,int m1){ int l=w.L; int c0=P.s[l][0],c1=P.s[l][1]; if(c0>tot[0]||c1>tot[1])return; nodesv++;
    if(c0+c1==n){ if(st<0||w.at(l-1)!=b||c0!=tot[0])return; full++; if(SHOW&&full%500000==1){
      #pragma omp critical
      printf("read %s st %d kind %d R %d tot %d %d\n",str(w).c_str(),st+1,kind,R,tot[0],tot[1]);} WV a{w,st,lf},r=mir(a);Pref Q;pref(r.w,Q);for(int c=1;c<l;c++){if(usable(a,c,P)&&good(sub(w,0,c),c-1,false)&&good(sub(w,c,l-c),st-c,lf))return;if(usable(r,c,Q)&&good(sub(r.w,0,c),c-1,false)&&good(sub(r.w,c,l-c),r.st-c,lf))return;}
      // relevant only if inside the class with the true end letters
      if(!inU(w))return; fail++;
      #pragma omp critical
      printf("NO GOOD CUT n=%d %s step %d kind %d\n",n,str(w).c_str(),st+1,kind); return;}
    if(col&&c0+c1>30){col->push_back({w,st,R,kind,tz,m0,m1});return;} if(!col){ int r0=tot[0]-c0,r1=tot[1]-c1,z=!b; // what is left must fit one naming of the class (E = steps of parity 0, or 1), and have no 000
      bool f0=m0<=1&&r1-r0<=1-m0+z,f1=m1<=1&&r0-r1<=1-m1+z; if(!f0&&!f1)return; if(r0>2*r1+3||r1>2*r0+3)return; }
    if(c0+c1>30){ bool rel=false;for(int c=1;c<=l&&!rel;c++)if(P.s[c][0]+P.s[c][1]<=30&&abs(2*P.s[c][R]-tot[R])<=G){ // could this cut be usable at all? (U1, U2 exactly, U3 or U4 on the part that is read)
        if(c==l){rel=true;break;} int g=2*P.s[c][R]-tot[R],p1=(c-1)&1,p2=c&1,ax=P.s[c][p1],bx=tot[p2]-P.s[c][p2]; bool z1=w.at(c-1),fr=false;
        if(g<=0&&(st<0||st>=c+1)&&bx-ax<=6){for(int i=1;i<c-1;i++)if(!w.at(i))fr=true;if((fr||z1||!w.at(0))&&(bx-ax<6||fr))rel=true;}
        fr=false;if(!rel&&g>=0&&st>=0&&st<=c-2&&ax-bx<=6){for(int i=1;i<c-1;i++)if(!w.at(i)&&!(i==st&&kind!=2))fr=true;if((fr||z1||(!w.at(0)&&!(kind==1&&st>0)))&&(ax-bx<6||fr))rel=true;}}if(!rel)return; if(someCut()){closed++;return;} }
    for(int x=0;x<2;x++){ int ntz=tz,a0=m0,a1=m1; if(!x){if(tz==2)continue;ntz++;bool last=(c0+c1+1==n);if(l>0&&!last){a0=max(0,m0+((l&1)==0?-1:1));a1=max(0,m1+((l&1)==1?-1:1));if(m0>1)a0=9;if(m1>1)a1=9;if(a0>1&&a1>1)continue;}}else ntz=0;
      w.b=(w.b&~(1ull<<l))|((u64)x<<l);w.L=l+1;P.s[l+1][0]=c0;P.s[l+1][1]=c1;P.s[l+1][l&1]++;if(x)P.s[l+1][!(l&1)]++;
      rec(ntz,a0,a1); if(st<0){bool okk=(kind==0&&x)||(kind==1&&!x)||(kind==2&&x);int sd=kind==2?!(l&1):(l&1);if(okk&&sd==R){st=l;rec(ntz,a0,a1);st=-1;}} w.L=l;w.b&=~(1ull<<l);} }
};
int main(int c,char**a){ {ifstream f(a[1]);string t,s;int n,v;string line;while(getline(f,line)){istringstream is(line);is>>t>>n>>s>>v;if(t!="BAD")continue;Word w=parse(s);Tree T(w);bad.insert(s+(v>=w.L?"L":"S")+to_string(T.step[v]));}} printf("bad pairs loaded %zu\n",bad.size());
  int G=atoi(a[4]);size_t STR=c>5?atoi(a[5]):1; vector<Run::Beg> B; for(int R=0;R<2;R++)for(int k=0;k<3;k++){Run r;r.n=1000;r.tot[0]=r.tot[1]=500;r.R=R;r.b=1;r.kind=k;r.lf=k==2;r.G=G;r.w={0,0};r.st=-1;r.P.s[0][0]=r.P.s[0][1]=0;r.col=&B;r.rec(0,0,0);} printf("beginnings of 31-32 nodes: %zu\n",B.size());fflush(stdout);
  Rng rg(1);for(size_t i=B.size();i>1;i--)swap(B[i-1],B[rg.below(i)]);
  for(int n=atoi(a[2]);n<=atoi(a[3]);n++){ auto t0=time(0); long nv=0,cl=0,fu=0,fa=0;
   #pragma omp parallel for schedule(dynamic,64) reduction(+:nv,cl,fu,fa)
   for(size_t j=0;j<B.size();j+=STR){auto&q=B[j];Run r;r.n=n;r.R=q.R;r.kind=q.kind;r.lf=q.kind==2;r.G=G;r.w=q.w;r.st=q.st;pref(q.w,r.P);
     int hi=0;for(int c=1;c<=q.w.L;c++)if(r.P.s[c][0]+r.P.s[c][1]<=30)hi=r.P.s[c][q.R]; // largest R_x of a part of at most 30 nodes
     for(int t=max(7,r.P.s[q.w.L][q.R]);t<=min(2*hi+G,n-7);t++){r.tot[q.R]=t;r.tot[!q.R]=n-t;for(int b=0;b<2;b++){r.b=b;r.rec(q.tz,q.m0,q.m1);}}
     nv+=r.nodesv;cl+=r.closed;fu+=r.full;fa+=r.fail;}
   printf("n=%d: beginnings visited %ld, closed by a cut %ld, read to the end %ld, pairs without a good cut %ld | %lds\n",n,nv,cl,fu,fa,(long)(time(0)-t0));fflush(stdout);} }
