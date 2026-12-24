// Lemma 1 tested from its wording: random words, every node, every cut that meets U1..U5. Taking J for both pieces as true
// (every allowed demand of a piece is met, and nothing else), is every allowed demand of the word met through this one cut?
// The parity of u has to be fixed first; then every depth d that y may return must be served by x.
// lem1 n words [control: 1 drop U5b, 2 drop U3, 3 drop U4, 4 margin 7]
#define main sweep_main
#include "sweep.cpp"
#undef main
static int ctl=0;
inline int fl(int wi,int size){return (2-(wi&2))|(((wi&1)+size-1)&1);}
bool conds(const str&w,int v,int c){Tree T(w);int L=T.L,s=T.step[v]+1;if(c<1||s<c+2)return false;
  int cnt[2][2]={{0,0},{0,0}};for(int x=0;x<T.n;x++)cnt[T.step[x]+1<=c?0:1][T.side[x]]++;for(int i=0;i<4;i++)if(cnt[i/2][i%2]<7)return false;
  int R=T.side[v],P=(c-1)&1,Q=1-P;str x=w.substr(0,c),y=w.substr(c);Tree X(x),Y(y);int vy=v<L?v-c:Y.lf[s-1-c];
  auto fr=[&](const str&p,int av){for(int i=1;i+1<(int)p.size();i++)if(p[i]=='0'&&i!=av)return true;return false;};
  bool fx=fr(x,-1),fy=fr(y,vy<Y.L?vy:-1);Allow AY(y,vy),AX(x,X.L-1);bool ty=AY.tight();
  if(cnt[0][R]>cnt[1][R])return false;int miss=cnt[1][Q]-cnt[0][P];if(!(miss<=5+(ctl==4)*2||(miss==6&&fx&&fy&&!ty)))return false;
  if(ctl!=2&&x.back()=='0'&&!fx&&x[0]!='0')return false;
  bool vint=vy<Y.L-1&&y[vy]=='0';if(ctl!=3&&y[0]=='0'&&!fy&&!(y.back()=='0'&&!vint))return false;
  if(AX.tight()&&x[0]!='0')return false;
  if(ctl!=1&&ty&&(y[0]!='1'||!(fx||(AY.shR&&cnt[1][R]>=cnt[0][R]+2))))return false;return true;}
int main(int ac,char**av){int n=atoi(av[1]);long K=atol(av[2]);if(ac>3)ctl=atoi(av[3]);long cuts=0,dem=0,fail=0,shown=0;
  #pragma omp parallel reduction(+:cuts,dem,fail)
  {std::mt19937_64 r(n*1000+omp_get_thread_num());
  #pragma omp for schedule(dynamic,20)
  for(long i=0;i<K;i++){str w;int q=(int[]){45,25,10,4}[r()%4];do{w="";int left=n;while(left>0){if(left>=2&&(int)(r()%100)>=q){w+='1';left-=2;}else{w+='0';left--;}}}while(!inclass(w));
    Tree T(w);int L=T.L;
    for(int v=0;v<T.n;v++){Allow A(w,v);int R=T.side[v],S=T.sz[R];
      for(int c=1;c<=T.step[v]-1;c++)if(conds(w,v,c)){cuts++;int cn[2]={0,0};for(int x=0;x<T.n;x++)if(T.step[x]<c)cn[T.side[x]]++;
        str xs=w.substr(0,c),ys=w.substr(c);Tree Y(ys);int P=(c-1)&1,Q=1-P,Qy=T.sz[Q]-cn[Q],Px=cn[P];int vy=v<L?v-c:Y.lf[T.step[v]-c];Allow AX(xs,c-1),AY(ys,vy);int sl=(L-1)&1;bool nl=T.step[v]==L-1;
        std::vector<uint16_t> xm(Px);for(int p=0;p<Px;p++)xm[p]=allowmask(AX,p);
        for(int t=0;t<S;t++){uint16_t m=allowmask(A,t);
          for(int f=0;f<4;f++)for(int l=0;l<(nl?1:4);l++)if(m>>(f*4+l)&1){dem++;bool ok=false;
            for(int io=0;io<2&&!ok;io++){int tt=io?S-1-t:t;if(tt<cn[R])continue;int f1=io?fl(f,T.sz[0]):f,l1=nl?0:(io?fl(l,T.sz[sl]):l);
              int ly=nl?0:((l1&2)|((l1+cn[sl])&1));uint16_t ym=allowmask(AY,tt-cn[R]);
              for(int pi=0;pi<2&&!ok;pi++){if(!(ym>>((2|pi)*4+ly)&1))continue;bool g=true;for(int d=pi;d<=Qy-6&&g;d+=2)if(d>Px-1||!(xm[Px-1-d]>>(f1*4)&1))g=false;ok=g;}}
            if(!ok){fail++;
              #pragma omp critical
              if(shown++<5)printf("FAIL %s v%d c%d t%d f%d l%d\n",w.c_str(),v,c,t,f,l);}}}}}}}
  printf("n=%d control %d: words %ld usable cuts %ld demands %ld failures %ld\n",n,ctl,K,cuts,dem,fail);}
