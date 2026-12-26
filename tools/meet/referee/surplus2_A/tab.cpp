// tables to 30 nodes. n<=FULL: complete lists. Above: joins of smaller tables, then search for every allowed demand not yet met.
#include "core.h"
static std::vector<Word> words; 
// classes k2 (in a piece, side size mp, shifted by sh in w, side size mw) that imply wish k in w
static bool implied(int k2,int mp,int sh,int k,int mw){ u64 a=wishMask(k2,mp)<<sh, b=wishMask(k,mw); return a&&!(a&~b); }
static void build(Table&T){ const Word&w=T.w; int L=w.L;
  for(int c=1;c<L;c++){ Vec xa(w.a.begin(),w.a.begin()+c), ya(w.a.begin()+c,w.a.end()); Table*X=getTab(xa),*Y=getTab(ya); REQ(X&&Y); const Word&x=X->w,&y=Y->w;
    int zs=(c-1)&1, us=c&1;            // sides in w
    int mz=x.m[zs], mu=y.m[0]; int yl=(L-1)&1; int myl=y.m[(y.L-1)&1];
    for(int xo=0;xo<2;xo++){           // xo=1: x outside
      int shx[2]={xo?0:y.m[(0+c)&1],xo?0:y.m[(1+c)&1]}; // shift of x places on w-side s: nodes of y on w-side s = y.m[(s+c)&1]
      int shy[2]={xo?x.m[0]:0,xo?x.m[1]:0};
      // z place e in x, u place a in y: inside place = outside depth
      // xo: a = mz-1-e ; else: e = mu-1-a
      bool imp[4][4]; for(int k2=0;k2<4;k2++) for(int k=0;k<4;k++) imp[k2][k]=implied(k2,myl,shy[yl],k,w.m[yl]);
      // v in y
      std::vector<u32> M(mu,0); for(int a=0;a<mu;a++){ int e=xo?mz-1-a:mu-1-a; if(e<0||e>=mz) continue; u32 f=0; for(int k=0;k<4;k++) f|=X->at(2*(c-1),e,k); M[a]=f<<shx[0]; }
      for(int v=0;v<2*y.L;v++) if(isNode(y,v)){ int sv=sideOf(v)^us, m=y.m[sideOf(v)]; bool last=(v>>1)==y.L-1;
        for(int t=0;t<m;t++) for(int k2=0;k2<4;k2++){ u32 q=Y->at(v,t,k2); if(!q) continue; u32 o=0; while(q){ int a=__builtin_ctz(q); q&=q-1; o|=M[a]; } if(!o) continue;
          for(int k=0;k<4;k++) if(last||imp[k2][k]) T.at(v+2*c,t+shy[sv],k)|=o; if(last) break; } }
      // v in x: y must take every place that x may return
      u32 Qy[4]; for(int k=0;k<4;k++){ Qy[k]=0; for(int a=0;a<mu;a++) for(int k2=0;k2<4;k2++) if(((y.L==1)?wishOK(k,a+shy[yl],w.m[yl]):imp[k2][k])&&(Y->at(0,a,k2)>>a&1)) Qy[k]|=1u<<a; }
      for(int v=0;v<2*c;v++) if(isNode(x,v)){ int m=x.m[sideOf(v)],s=sideOf(v); bool last=(v>>1)==c-1; if(last&&(v&1)) continue;
        for(int k=0;k<4;k++){ if(last){ for(int t=0;t<m;t++){ int a=xo?mz-1-t:mu-1-t; if(a<0||a>=mu||!(Qy[k]>>a&1)) continue; T.at(v,t+shx[s],k)|=X->at(v,t,0)<<shx[0]; } }
          else for(int kz=0;kz<4;kz++){ u64 cl=wishMask(kz,mz); if(!cl) continue; bool ok=true; for(int e=0;e<mz&&ok;e++) if(cl>>e&1){ int a=xo?mz-1-e:mu-1-e; if(a<0||a>=mu||!(Qy[k]>>a&1)) ok=false; } if(!ok) continue;
            for(int t=0;t<m;t++) T.at(v,t+shx[s],k)|=X->at(v,t,kz)<<shx[0]; } } } } } }
int main(int c,char**v){ int FULL=atoi(v[1]),N=atoi(v[2]); const char*out=v[3]; int tries=c>4?atoi(v[4]):20; long bud=c>5?atol(v[5]):400; REQ(N<=TMAX);
  tabIdx.assign(KMAX,-1); std::vector<int> start(N+2);
  for(int n=1;n<=N;n++){ start[n]=tabs.size(); std::vector<Vec> W; allWords(n,W); for(auto&a:W){ REQ((int)a.size()<25); tabIdx[keyOf(a)]=tabs.size(); tabs.emplace_back(); tabs.back().init(Word(a)); } } start[N+1]=tabs.size();
  FILE*bad=fopen((std::string(out)+".open").c_str(),"w");
  for(int n=1;n<=N;n++){ double t0=omp_get_wtime(); long nd=0,nj=0,nf=0,no=0,nl=0,nw=0,nm=0,np=0,ex=0,pe=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:nd,nj,nf,no,nl,nw,nm,np,ex,pe)
    for(int i=start[n];i<start[n+1];i++){ Table&T=tabs[i]; const Word&w=T.w; Word r=w.rev(); if(r.a<w.a) continue; int ri=tabIdx[keyOf(r.a)]; REQ(ri>=0); Table&R=tabs[ri]; nw++;
      Search S(i+1); S.init(w); auto add=[&](const Lab&p){ T.addLab(p); if(ri!=i||true){ Lab q(2*w.L); for(int s=0;s<w.L;s++){ q[2*s]=p[2*(w.L-1-s)]; q[2*s+1]=p[2*(w.L-1-s)+1]; } REQ(!nl||checkLab(r,q)); R.addLab(q); } };
      std::vector<u64> seen(2*w.L,0); int two=0,tw=-1; for(int q=0;q<w.L;q++) if((q==0||q==w.L-1)?w.a[q]:!w.a[q]){ two++; tw=2*q; }
      if(n<=FULL){ if(n==1){ Lab p(2,-1); p[0]=0; add(p); continue; } S.clear(); S.budget=1l<<60; S.rec([&]{ REQ(checkLab(w,S.p)); nl++; add(S.p); for(int x=0;x<2*w.L;x++) if(S.p[x]>=0) seen[x]|=1ull<<S.p[x]; return false; }); }
      else { build(T); if(ri!=i) build(R); }
      int L=w.L;
      for(int x=0;x<2*L;x++) if(isNode(w,x)){ int m=w.m[sideOf(x)],s=x>>1; int rx=2*(L-1-s)+(x&1);
        for(int t=0;t<m;t++){ bool any=false; for(int k1=0;k1<(s==0?1:4);k1++) for(int k2=0;k2<(s==L-1?1:4);k2++){ u64 m1=s==0?~0ull:wishMask(k1,w.m[0]),m2=s==L-1?~0ull:wishMask(k2,w.m[(L-1)&1]);
            auto met=[&]{ if(s==0){ for(int k=0;k<4;k++) if(R.at(rx,t,k)&m2) return true; for(int k=0;k<4;k++) if((s==L-1||k==k2)&&T.at(x,t,k)) return true; return false; }
                          if(s==L-1){ for(int k=0;k<4;k++) if((T.at(x,t,k)&m1)||(k==k1&&R.at(rx,t,k))) return true; return false; }
                          return (T.at(x,t,k2)&m1)||(R.at(rx,t,k1)&m2); };
            bool al=allowedD(w,x,t,s==0?4:k1,s==L-1?4:k2); if(!al){ ex++; if(met()&&n>=14) nm++; continue; } nd++; if(met()){ nj++; any=true; continue; }
            if(n<=FULL||n<8){ no++; continue; }
            if(S.find(x,t,m1,m2,tries,bud)||S.find(x,t,m1,m2,tries,10*bud)||(n>=24&&S.find(x,t,m1,m2,tries,100*bud))){ nf++; add(S.p); any=true; REQ(met()); } else { no++; if(n>=14) 
              #pragma omp critical
              fprintf(bad,"%s %d %d %d %d\n",w.str().c_str(),x,t,s==0?4:k1,s==L-1?4:k2); } }
          if(n<=FULL&&n>=14){ if(two==1&&tw==x&&(t&1)){ REQ(!(seen[x]>>t&1)); pe++; } else if(!(seen[x]>>t&1)) np++; }
          else if(n>=14&&!any&&two==1&&tw==x&&(t&1)) pe++;
          else if(n>=14&&!any){ // the place itself, no wish
            bool g=false; for(int k=0;k<4;k++) if(T.at(x,t,k)||R.at(rx,t,k)) g=true; if(!g&&n>FULL) if(S.find(x,t,~0ull,~0ull,2000,4000)){ add(S.p); g=true; } if(!g){ np++;
              #pragma omp critical
              fprintf(bad,"PLACE %s %d %d\n",w.str().c_str(),x,t); } } } } }
    printf("n=%d words %ld demands %ld by joins/lists %ld by search %ld open %ld | excluded %ld, of these met %ld | labellings listed %ld | parity exception %ld, other places not reached %ld | %.0fs\n",n,nw,nd,nj,nf,no,ex,nm,nl,pe,np,omp_get_wtime()-t0); fflush(stdout); fflush(bad); }
  saveTabs(out); }
