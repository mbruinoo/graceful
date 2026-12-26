// n0..n1: beginnings merged. A demand (sizes, p, q) is settled if the walk from one of the two ends leaves nothing.
// The walk from the far end reads the word backwards: first on q, last on p.
#include "walk.h"
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);if(c>3)TN=atoi(v[3]);int TOP=c>4?atoi(v[4]):0;load();ll tot=0;
  for(int n=n0;n<=n1;n++){struct J{int a,g,p,q;};vector<J>js;for(int a=(n-1)/3;a<=n-(n-1)/3;a++)for(int g:{0,1})for(int p:{0,1})for(int q=max(mu(n),TOP?(g?n-a:a)-1-TOP:0);q<(g?n-a:a);q++)js.push_back({a,g,p,q});
    ll st=0,l1=0,l2=0,fam=0,exc=0,lf=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:st,l1,l2,fam,exc,lf)
    for(size_t i=0;i<js.size();i++){auto j=js[i];int b=n-j.a;
      auto filt=[&](Left&l,bool back){vector<string>o;for(auto w:l.words){if(l.exact){if(back)reverse(w.begin(),w.end());if(!allowed(w,j.p,j.q)){exc++;continue;}if(anyCut(w,j.p,j.q))continue;size_t z=w.find('0');if(j.p==1&&z!=string::npos&&(int)z==j.q-1&&w.find('0',z+1)==string::npos&&w.size()>z+1&&(w.size()-1-z)%2==0){fam++;continue;}}o.push_back(w);}l.words=o;};
      Left x=walk(j.a,b,j.g,j.p,j.q,true);st+=x.states;filt(x,false);if(x.words.empty())continue;l1++;
      Left y=j.g==0?walk(j.a,b,0,j.q,j.p,true):walk(b,j.a,1,j.q,j.p,true);st+=y.states;filt(y,true);if(y.words.empty())continue;l2++;
      #pragma omp critical
      {printf("BOTH n=%d a=%d g=%d p=%d q=%d: %zu (%s) / %zu (%s) e.g. %s / %s\n",n,j.a,j.g,j.p,j.q,x.words.size(),x.exact?"exact":"merged",y.words.size(),y.exact?"exact":"merged",x.words[0].c_str(),y.words[0].c_str());}}
    tot+=l2;fprintf(stderr,"n=%d mu=%d walks=%zu states=%lld left after the first walk=%lld after both=%lld family F=%lld\n",n,mu(n),js.size(),st,l1,l2,fam);}
  printf("sizes %d to %d: demands left after both walks %lld\n",n0,n1,tot);}
