// Tables: for each word w of U (up to mirror) the set of (v, place of v, place of first spine node, place of last spine node)
// over all alpha-labellings FOUND: complete lists up to N0 nodes, then all joins over every spine edge, then search for allowed demands still missing (its labellings go back in).
// From KEEP+1 nodes on nothing is stored: every word is joined from stored pieces on the fly.
// usage: tab N0 KEEP NMAX tries limit goodfile
#include "core64.h"
struct Tab{int n,S0,SL;vector<int> off;vector<w32> d;}; // d[off[v]+t*S0+f] = mask of l
static vector<vector<Word>> CW; static vector<unordered_map<u64,int>> IX; static vector<vector<Tab>> TB;
static vector<u64> VM;
static u64 key(const Word&w){return w.b|(1ull<<w.L);}
struct View{ // oriented copy
  int n,L,S0,SL,s[2];vector<int> off,R;vector<u32> d; u32*row(int v,int t){return &d[off[v]+t*S0];} };
static void initView(View&V,const Word&w){Tree T(w);V.n=T.n;V.L=w.L;V.s[0]=T.sz[0];V.s[1]=T.sz[1];V.S0=T.sz[0];V.SL=T.sz[(w.L-1)&1];V.off.assign(T.n+1,0);V.R.resize(T.n);int o=0;for(int v=0;v<T.n;v++){V.off[v]=o;V.R[v]=T.sz[T.side[v]];o+=V.R[v]*V.S0;}V.off[T.n]=o;V.d.assign(o,0);}
static bool getView(View&V,const Word&w){ int n=nodes(w);Word r=rev(w);bool m=r.b<w.b;auto&ix=IX[n];auto it=ix.find(key(m?r:w));if(it==ix.end())return false;const Tab&T=TB[n][it->second];initView(V,w);
  if(!m){V.d.assign(T.d.begin(),T.d.end());return true;} // transpose; node v of w <-> node in r: spine i -> L-1-i ; k-th leaf -> last-k
  int L=w.L,nl=n-L;for(int v=0;v<n;v++){int u=v<L?L-1-v:L+(nl-1-(v-L));for(int t=0;t<V.R[v];t++){const w32*src=&T.d[T.off[u]+t*T.S0];u32*dst=V.row(v,t);for(int l=0;l<T.S0;l++){u32 x=src[l];while(x){int f=__builtin_ctzll(x);x&=x-1;dst[f]|=1ull<<l;}}}}return true;}
static int KEEPN,DMAX=0; static int LOW=0; template<int LV> static void joinT(View&V,const Word&w); static void insideOut(View&V);
template<int LV> static bool gv(View&V,const Word&w){ int n=nodes(w); if(n<=KEEPN)return getView(V,w); if(LV==0||n>DMAX)return false;
  static thread_local unordered_map<u64,View> cache; u64 k=key(w); auto it=cache.find(k); if(it==cache.end()){ if(cache.size()>1500)cache.clear(); View Z; initView(Z,w); joinT<0>(Z,w); insideOut(Z); it=cache.emplace(k,move(Z)).first; } V=it->second; return true; }
template<int LV> static void joinT(View&V,const Word&w){ int L=w.L;static thread_local View X,Y;
  for(int c=1;c<L;c++){Word xw=sub(w,0,c),yw=sub(w,c,L-c);if(LV==1&&nodes(xw)<=KEEPN&&nodes(yw)<=KEEPN)continue; if(nodes(xw)<LOW||nodes(yw)<LOW)continue; if(!gv<LV>(X,xw)||!gv<LV>(Y,yw))continue;
    int lx=X.n-c; int Xs[2]={X.s[0],X.s[1]};int ps=(c-1)&1,qs=c&1;int Px=Xs[ps];int shl=Xs[(L-1)&1];
    // node maps: x spine i -> i ; x leaf k -> L+k ; y spine i -> c+i ; y leaf k -> L+lx+k
    vector<u32> ZF(Px,0);for(int p=0;p<Px;p++){u32*r=X.row(c-1,p);for(int f=0;f<X.S0;f++)if(r[f])ZF[Px-1-p]|=1ull<<f;}
    int Qy=Y.S0;vector<u32> LY(max(Px,Qy),0);for(int d=0;d<Qy;d++)LY[d]=Y.row(0,d)[d];
    for(int v=0;v<Y.n;v++){int W=v<L-c?c+v:L+lx+(v-(L-c));int sd=(v<L-c?(c+v):-1);int sh; if(sd<0){ // side from sizes: find via step
          int k=v-(L-c),i=0;for(i=0;;i++)if(yw.at(i)&&k--==0)break;sd=c+i+1;}
        sh=Xs[sd&1];for(int t=0;t<Y.R[v];t++){u32*r=Y.row(v,t);u32*D=V.row(W,t+sh);for(int d=0;d<min(Px,Qy);d++){u32 m=r[d];if(!m)continue;u32 z=ZF[d];m<<=shl;while(z){int f=__builtin_ctzll(z);z&=z-1;D[f]|=m;}}}}
    for(int v=0;v<X.n;v++){int W=v<c?v:L+(v-c);for(int t=0;t<X.R[v];t++){u32*r=X.row(v,t);u32*D=V.row(W,t);for(int f=0;f<X.S0;f++){u32 m=r[f],o=0;while(m){int p=__builtin_ctzll(m);m&=m-1;int d=Px-1-p;if(d<Qy)o|=LY[d];}if(o)D[f]|=o<<shl;}}}
    (void)qs;}
}
static u32 revbits(u32 x,int s){u32 r=0;while(x){int b=__builtin_ctzll(x);x&=x-1;r|=1ull<<(s-1-b);}return r;}
static void insideOut(View&V){for(int v=0;v<V.n;v++){int R=V.R[v];for(int t=0;t<=R-1-t;t++){u32*a=V.row(v,t),*b=V.row(v,R-1-t);bool same=t==R-1-t;for(int f=0;f<V.S0;f++){int g=V.S0-1-f;if(same&&g<f)break;u32 x=a[f],y=b[g];u32 nx=x|revbits(y,V.SL),ny=y|revbits(x,V.SL);a[f]=nx;b[g]=ny;}}}}
static void addLab(View&V,const Tree&T,const int*p){for(int v=0;v<V.n;v++)V.row(v,p[v])[p[0]]|=1ull<<p[T.L-1];for(int v=0;v<V.n;v++)V.row(v,V.R[v]-1-p[v])[V.S0-1-p[0]]|=1ull<<(V.SL-1-p[T.L-1]);}
int main(int c,char**a){int N0=atoi(a[1]),KEEP=KEEPN=atoi(a[2]),NM=atoi(a[3]),tries=atoi(a[4]);long lim=atol(a[5]);FILE*fg=fopen(a[6],"w");int from=c>7?atoi(a[7]):0;const char*lst=c>8?a[8]:0;
  DMAX=getenv("DMAX")?atoi(getenv("DMAX")):46;CW.resize(NM+1);IX.resize(NM+1);TB.resize(NM+1);
  for(int n=1;n<=NM;n++){VM.clear();auto t0=chrono::steady_clock::now();vector<Word> C;if(n<=6){ // small pieces: all words without 000 (all are in U or never used)
      function<void(Word,int,int)> g=[&](Word w,int l,int z){if(!l){if(inU(w)&&!(rev(w).b<w.b))C.push_back(w);return;}if(l<0)return;if(z<2)g({w.L+1,w.b},l-1,z+1);g({w.L+1,w.b|(1ull<<w.L)},l-2,0);};g({0,0},n,0);} else if(n>KEEP&&lst){if(n<from)continue;char fn[200];sprintf(fn,lst,n);ifstream f(fn);string line;while(getline(f,line)){istringstream is(line);string q;is>>q;Word w=parse(q);C.push_back(w);u64 m=0;int v,k=0;while(is>>v){m|=1ull<<v;k++;}VM.push_back(k?m:~0ull);}} else C=allU(n,true);
    if(n<=KEEP){CW[n]=C;for(size_t i=0;i<C.size();i++)IX[n][key(C[i])]=i;TB[n].resize(C.size());} if(n>KEEP&&n<from)continue;
    if(const char*dd=getenv("DUMP"))if(n<=KEEP){char fn[330];sprintf(fn,"%s/t%d.bin",dd,n);if(FILE*fi=fopen(fn,"rb")){long cnt;bool ok=fread(&cnt,8,1,fi)==1&&cnt==(long)C.size();for(long i=0;ok&&i<cnt;i++){Tab&Q=TB[n][i];int h[4];ok&=fread(h,4,4,fi)==4;Q.n=h[0];Q.S0=h[1];Q.SL=h[2];View V;initView(V,C[i]);Q.off=V.off;Q.d.resize(h[3]);ok&=(V.d.size()==Q.d.size())&&fread(Q.d.data(),4,h[3],fi)==(size_t)h[3];}fclose(fi);if(!ok){puts("bad dump");return 1;}continue;}}
    long deep=0,dem=0,left=0,open=0,bad=0,exmet=0,srch=0,pairs=0;
   #pragma omp parallel for schedule(dynamic,4) reduction(+:deep,dem,left,open,bad,exmet,srch,pairs)
    for(size_t i=0;i<C.size();i++){static thread_local View V;Tree T(C[i]);initView(V,C[i]);Rng rng(i*104729+n);int L=T.L;
      if(n==1){V.row(0,0)[0]=1;}
      else if(n<=N0){Search S(T,rng);S.run({},LONG_MAX,false,[&](const int*p){if(!T.check(p)){printf("WRONG\n");exit(1);}addLab(V,T,p);return false;});}
      else {joinT<0>(V,C[i]);insideOut(V);}
      if(n>=12){Rule R(T);u32 m1[5],m2[5];for(int k=0;k<4;k++)m1[k]=wishmask(V.S0,k),m2[k]=wishmask(V.SL,k);m1[4]=wishmask(V.S0,-1);m2[4]=wishmask(V.SL,-1);Search S(T,rng);
        if(n>KEEPN&&!VM.empty()){ bool need=false; for(int v=0;v<n&&!need;v++)if(VM[i]>>v&1){bool f0=T.step[v]==0,fl=T.step[v]==L-1;for(int t=0;t<V.R[v]&&!need;t++)for(int k1=f0?4:0;k1<(f0?5:4)&&!need;k1++)for(int k2=fl?4:0;k2<(fl?5:4)&&!need;k2++){if(R.excluded(v,t,f0?-1:k1,fl?-1:k2))continue;bool g=false;u32*r=V.row(v,t);for(int b=0;b<V.S0;b++)if((m1[k1]>>b&1)&&(r[b]&m2[k2]))g=true;if(!g)need=true;}}
          if(need){deep++;joinT<1>(V,C[i]);insideOut(V);} }
        for(int v=0;v<n;v++){if(!VM.empty()&&!(VM[i]>>v&1))continue;pairs++;bool f0=T.step[v]==0,fl=T.step[v]==L-1;bool bv=false;for(int t=0;t<V.R[v];t++){
          for(int k1=f0?4:0;k1<(f0?5:4);k1++)for(int k2=fl?4:0;k2<(fl?5:4);k2++){
            auto cov=[&](){u32*r=V.row(v,t);u32 f=m1[k1];while(f){int b=__builtin_ctzll(f);f&=f-1;if(r[b]&m2[k2])return true;}return false;};
            bool ex=R.excluded(v,t,f0?-1:k1,fl?-1:k2);bool cv=cov();if(ex){if(cv){exmet++;
                #pragma omp critical
                printf("EXCLUDED MET %s %d %d\n",str(C[i]).c_str(),v,t);}continue;}
            dem++;if(cv)continue;left++;if(n<=N0){open++;bv=true;continue;}
            auto sv=S.allow;if(!f0)S.allow[0]&=m1[k1];if(!fl)S.allow[L-1]&=m2[k2];int r=-1;long l=1000;for(int j=0;j<tries&&r<0;j++){r=S.run({{v,t}},l,true,[&](const int*p){if(!T.check(p)){printf("WRONG\n");exit(1);}addLab(V,T,p);return true;});if(j%8==7&&l<lim)l*=2;}S.allow=sv;srch++;
            if(r!=1){open++;bv=true;if(n>=31){
              #pragma omp critical
              {fprintf(fg,"OPEN %d %s %d %d %d %d %d\n",n,str(C[i]).c_str(),v,t,k1,k2,r);fflush(fg);}}}
          }}
          if(bv){bad++;
            #pragma omp critical
            fprintf(fg,"BAD %d %s %d\n",n,str(C[i]).c_str(),v);}}}
      if(n<=KEEP){Tab&Q=TB[n][i];Q.n=n;Q.S0=V.S0;Q.SL=V.SL;Q.off=V.off;Q.d.assign(V.d.begin(),V.d.end());}
    }
    if(const char*dd=getenv("DUMP"))if(n<=KEEP){char fn[330],f2[330];sprintf(fn,"%s/t%d.bin",dd,n);sprintf(f2,"%s.part",fn);FILE*fi=fopen(f2,"wb");long cnt=C.size();fwrite(&cnt,8,1,fi);for(auto&Q:TB[n]){int h[4]={Q.n,Q.S0,Q.SL,(int)Q.d.size()};fwrite(h,4,4,fi);fwrite(Q.d.data(),4,Q.d.size(),fi);}fclose(fi);rename(f2,fn);}
    size_t mem=0;for(auto&x:TB[n])mem+=x.d.size()*4;
    printf("n=%d words %zu pairs %ld allowed %ld not by joins %ld open %ld open pairs %ld excluded-but-met %ld searches %ld deep words %ld | %.1fs %zuMB\n",n,C.size(),pairs,dem,left,open,bad,exmet,srch,deep,chrono::duration<double>(chrono::steady_clock::now()-t0).count(),mem>>20);fflush(stdout);}
}
