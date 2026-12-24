// n0..n1: beginnings are not merged, so what is left is a list of words. Each is tried at every cut; the rest goes to stdout as "LEFT word p q".
#include "walk.h"
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);if(c>3)TN=atoi(v[3]);load();
  for(int n=n0;n<=n1;n++){struct J{int a,g,p,q;};vector<J>js;for(int a=(n-1)/3;a<=n-(n-1)/3;a++)for(int g:{0,1})for(int p:{0,1})for(int q=mu(n);q<(g?n-a:a);q++)js.push_back({a,g,p,q});
    ll st=0,sv=0,ex=0,lf=0;map<int,ll>byq;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:st,sv,ex,lf)
    for(size_t i=0;i<js.size();i++){auto j=js[i];Left l=walk(j.a,n-j.a,j.g,j.p,j.q,false);st+=l.states;set<string>s(l.words.begin(),l.words.end());
      for(auto&w:s){if(!allowed(w,j.p,j.q)){ex++;continue;}sv++;if(anyCut(w,j.p,j.q))continue;lf++;
        #pragma omp critical
        {byq[j.q]++;printf("LEFT %s %d %d\n",w.c_str(),j.p,j.q);}}}
    fprintf(stderr,"n=%d mu=%d walks=%zu states=%lld words out of the walk=%lld excluded among them=%lld left=%lld at q:",n,mu(n),js.size(),st,sv,ex,lf);for(auto&k:byq)fprintf(stderr," %d(%lld)",k.first,k.second);fputs("\n",stderr);}}
