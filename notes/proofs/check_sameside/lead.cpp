// Lead: exactly one interior 0 on the wrong side. Every place of every node, and the demands of the main proof, by search only.
//   lead places N0 N1 | lead demands N0 N1 J
#define main check_main
#include "check.cpp"
#undef main
static vector<W> oneWrong(int n){set<pair<int,U>> S;for(int L=(n+1)/2;L<=n;L++)for(int par=0;par<2;par++){int zeros=2*L-n;if(zeros<0)continue;
    vector<int> E,O;for(int i=1;i<L-1;i++)((i&1)==par?E:O).push_back(i);
    for(int o:O)for(int e=0;e<4;e++){int k=zeros-1-!(e&1)-!(e>>1);if(k<1||k>(int)E.size())continue; // k >= 1: otherwise the word is in class S
      U base=((1ULL<<L)-1)&~(1ULL<<o);if(!(e&1))base&=~1ULL;if(!(e>>1))base&=~(1ULL<<(L-1));
      vector<char> c(E.size(),0);fill(c.begin(),c.begin()+k,1);do{U b=base;for(size_t i=0;i<E.size();i++)if(c[i])b&=~(1ULL<<E[i]);
        if((!(b&1)&&!(b>>1&1))||(!(b>>(L-1)&1)&&!(b>>(L-2)&1)))continue;W w=mk(L,b);if(rev(w).key()>=w.key())S.insert({L,b});else S.insert({L,rev(w).b});}while(prev_permutation(c.begin(),c.end()));}}
  vector<W> r;for(auto&p:S)r.push_back(mk(p.first,p.second));return r;}
static int JJ=5;static U wm(int size,int wish,int p){U m=0;for(int i=0;i<size;i++)if((i&1)==p&&(wish==0?i>=JJ:i<size-JJ))m|=1ULL<<i;return m;}
int main(int ac,char**av){string mode=av[1];int N0=atoi(av[2]),N1=atoi(av[3]);if(ac>4)JJ=atoi(av[4]);double t0=omp_get_wtime();
  for(int n=N0;n<=N1;n++){auto ws=oneWrong(n);long asked=0,open=0;vector<string> ex;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:asked,open)
    for(size_t i=0;i<ws.size();i++){const W&w=ws[i];Tab T;T.init(w);Mrv S;S.init(w);S.rng.seed(5+i);int pl[128];int sa=w.s[0],sb=w.s[(w.L-1)&1];
      auto ask=[&](int v,int t,U A,U B){asked++;for(U m=A&((1ULL<<sa)-1);m;m&=m-1)if(T.at(v,__builtin_ctzll(m),t)&B)return true;if(!A||!B)return false;long lim=300;
        for(int r=0;r<5;r++,lim*=8)for(int k=0;k<20;k++)if(S.run(v,t,A,B,lim,pl)){if(!isAlpha(w,pl)||pl[v]!=t||!(A>>pl[0]&1)||!(B>>pl[w.L-1]&1)){puts("WRONG");exit(1);}addLab(T,pl);return true;}open++;return false;};
      for(int v=0;v<2*w.L;v++)if(w.isnode(v))for(int t=0;t<w.s[w.side(v)];t++){
        if(mode=="places"){if(!ask(v,t,~0ULL,~0ULL)){
          #pragma omp critical
          ex.push_back(str(w)+" node "+to_string(v)+" place "+to_string(t));}}
        else{bool l=w.step(v)>0,r=w.step(v)<w.L-1;for(int x=0;x<(l?4:1);x++)for(int y=0;y<(r?4:1);y++){if(!allowed(w,v,t,l?x>>1:-1,x&1,r?y>>1:-1,y&1))continue;
            if(!ask(v,t,l?wm(sa,x>>1,x&1):~0ULL,r?wm(sb,y>>1,y&1):~0ULL)){
              #pragma omp critical
              ex.push_back(str(w)+" node "+to_string(v)+" place "+to_string(t)+"/"+to_string(w.s[w.side(v)])+" ends "+(l?to_string(x>>1)+","+to_string(x&1):"-")+" "+(r?to_string(y>>1)+","+to_string(y&1):"-"));}}}}}
    printf("n=%d words %zu asked %ld open %ld %.0fs\n",n,ws.size(),asked,open,omp_get_wtime()-t0);sort(ex.begin(),ex.end());for(size_t i=0;i<ex.size()&&i<(getenv("SHOW")?200:4);i++)printf("   %s\n",ex[i].c_str());fflush(stdout);}}
