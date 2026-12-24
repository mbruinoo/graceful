// Search only (no joins, no seeds): meets every allowed demand of every word of U with n nodes, or lists what stays open.
// usage: base n tries limit openfile [stride offset]     Each labelling is checked from the definition before it counts.
#include "core.h"
int main(int c,char**a){ int n=atoi(a[1]);int tries=atoi(a[2]);long lim=atol(a[3]);FILE*fo=fopen(a[4],"w");int stride=c>5?atoi(a[5]):1,off=c>6?atoi(a[6]):0;
  vector<Word> C;{ifstream f(getenv("WORDS"));string s;while(f>>s)C.push_back(parse(s));}long dem=0,exc=0,open=0,imp=0,badex=0,labs=0,targeted=0,places=0,missplace=0,parityex=0,badpairs=0;auto t0=time(0);long done=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:dem,exc,open,imp,badex,labs,targeted,places,missplace,parityex,badpairs)
  for(size_t wi=off;wi<C.size();wi+=stride){Tree T(C[wi]);Rule R(T);Rng rng(wi*7919+n);int L=T.L;int S0=T.sz[0],SL=T.sz[(L-1)&1];
    vector<vector<unsigned>> cov(n),need(n);for(int x=0;x<n;x++){int s=T.sz[T.side[x]];cov[x].assign(s,0);need[x].assign(s,0);bool f0=T.step[x]==0,fl=T.step[x]==L-1;
      for(int t=0;t<s;t++)for(int k1=0;k1<(f0?1:4);k1++)for(int k2=0;k2<(fl?1:4);k2++){bool e=R.excluded(x,t,f0?-1:k1,fl?-1:k2);if(e)exc++;else{need[x][t]|=1u<<(k1*4+k2);dem++;}}}
    u32 m1[4],m2[4];for(int k=0;k<4;k++)m1[k]=wishmask(S0,k),m2[k]=wishmask(SL,k);
    auto take=[&](const int*p){ if(!T.check(p)){printf("WRONG LABELLING\n");exit(1);} labs++; for(int io=0;io<2;io++){auto q=[&](int x){return io?T.sz[T.side[x]]-1-p[x]:p[x];};
        unsigned g1=0,g2=0;for(int k=0;k<4;k++){if(m1[k]>>q(0)&1)g1|=1<<k;if(m2[k]>>q(L-1)&1)g2|=1<<k;}
        unsigned g=0;for(int k=0;k<4;k++)if(g1>>k&1)g|=g2<<(4*k);
        for(int x=0;x<n;x++){bool f0=T.step[x]==0,fl=T.step[x]==L-1;unsigned h=g;if(f0)h=g2|((f0&&fl)?1:0);if(fl){h=0;if(f0)h=1;else for(int k=0;k<4;k++)if(g1>>k&1)h|=1<<(4*k);}
          if(h&~need[x][q(x)]){badex++;
            #pragma omp critical
            printf("EXCLUDED DEMAND MET %s node %d place %d\n",str(C[wi]).c_str(),x,q(x));}
          cov[x][q(x)]|=h;}}return true;};
    Search S(T,rng);
    int dry=0;for(int i=0;i<4000&&dry<40;i++){ // general fill: v on a random still missing place
      int x=rng.below(n),t=rng.below(T.sz[T.side[x]]);if(!(need[x][t]&~cov[x][t])){dry++;continue;}dry=0;S.run({{x,t}},3000,true,take);}
    long op=0;vector<char> badv(n,0);
    for(int x=0;x<n;x++)for(int t=0;t<(int)cov[x].size();t++)for(int k=0;k<16;k++)if((need[x][t]&~cov[x][t])>>k&1){targeted++;
      bool f0=T.step[x]==0,fl=T.step[x]==L-1;auto sv=S.allow;S.allow[0]&=f0?~0u:m1[k/4];S.allow[L-1]&=fl?~0u:m2[k%4];int r=-1;long l=1000;
      for(int i=0;i<tries&&r<0;i++){r=S.run({{x,t}},l,true,take);if(i%8==7&&l<lim)l*=2;}
      S.allow=sv; if(r!=1){op++;open++;badv[x]=1;if(r==0)imp++;
        #pragma omp critical
        {fprintf(fo,"D %s %d %d %d %d %s\n",str(C[wi]).c_str(),x,t,f0?-1:k/4,fl?-1:k%4,r==0?"impossible":"limit");}}}
    for(int x=0;x<n;x++){if(badv[x]){badpairs++;
        #pragma omp critical
        fprintf(fo,"P %s %d\n",str(C[wi]).c_str(),x);}
      for(int t=0;t<(int)cov[x].size();t++){places++;if(!cov[x][t]){ if(T.two.size()==1&&T.two[0]==x&&(t&1))parityex++;else{ int r=-1;long l=1000;for(int i=0;i<tries&&r<0;i++){r=S.run({{x,t}},l,true,take);if(i%8==7&&l<lim)l*=2;}
          if(r!=1){missplace++;
          #pragma omp critical
          {fprintf(fo,"T %s %d %d %s\n",str(C[wi]).c_str(),x,t,r==0?"impossible":"limit");}}}}}}
    long d;
    #pragma omp atomic capture
    d=++done;
    if(d%2000==0)fprintf(stderr,"%d: %ld/%zu %lds\n",n,d,C.size()/stride,(long)(time(0)-t0));
  }
  printf("n=%d words %zu%s demands %ld excluded %ld labellings %ld targeted %ld open %ld (impossible %ld) open pairs %ld excluded-but-met %ld | places %ld missing %ld parity exceptions %ld | %lds\n",n,C.size()/stride,stride>1?" (sample)":"",dem,exc,labs,targeted,open,imp,badpairs,badex,places,missplace,parityex,(long)(time(0)-t0));fclose(fo);}
