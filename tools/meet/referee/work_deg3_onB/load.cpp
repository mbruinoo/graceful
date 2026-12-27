// tests every line of the certificate and of reader B's list from the definition; writes compact binary files
// blocks: x (front inwards), y (back inwards), sg, p,q,a,b.   small: word p q (also reversed / from the top) for n<=27
#include "rb.h"
struct B{u64 x,y;unsigned char sg,p,q,a,b,k;};
int main(int c,char**v){string dir=v[1];ifstream f(dir+"/CERT"),g(dir+"/LAB");string ln;vector<B>bl;unordered_set<u64>sm;ofstream big(dir+"/biglab");u64 bad=0,nb=0,nc=0,nl=0;map<int,int>hl;
 auto addw=[&](const W&w,int p,int q){T t(w);int A=t.cnt[0],C=t.cnt[t.side[t.sp.back()]];W r=rv(w);sm.insert(key(code(w),p,q));sm.insert(key(code(r),q,p));sm.insert(key(code(w),A-1-p,C-1-q));sm.insert(key(code(r),C-1-q,A-1-p));};
 while(getline(f,ln)){istringstream is(ln);string t,x,y,cc;is>>t>>x;vector<int>pl;int z;if(t=="B"){int sg,p,q,a,b;is>>y>>sg>>p>>q>>a>>b>>cc;while(is>>z)pl.push_back(z);T g;auto r=g.strand(sw(x),0),s=g.strand(sw(y),sg);nb++;
    if(!isalpha(g,pl,2)||pl[r[0]]!=p||pl[s[0]]!=q||g.cnt[g.side[r.back()]]-1-pl[r.back()]!=a||g.cnt[g.side[s.back()]]-1-pl[s.back()]!=b){bad++;continue;}
    bl.push_back({code(sw(x)),code(sw(y)),(unsigned char)sg,(unsigned char)p,(unsigned char)q,(unsigned char)a,(unsigned char)b,(unsigned char)g.n});}
  else{int p,d;is>>p>>d>>cc;while(is>>z)pl.push_back(z);T g(sw(x));nc++;if(!isalpha(g,pl)||pl[g.sp[0]]!=p||pl[g.sp.back()]!=d){bad++;continue;}addw(sw(x),p,d);}}
 while(getline(g,ln)){istringstream is(ln);string x,cc;int p,q,z;is>>x>>p>>q>>cc;vector<int>pl;while(is>>z)pl.push_back(z);T g(sw(x));nl++;if(!isalpha(g,pl)||pl[g.sp[0]]!=p||pl[g.sp.back()]!=q){bad++;continue;}hl[g.n]++;
   if(g.n<=27)addw(sw(x),p,q);else big<<x<<" "<<p<<" "<<q<<"\n";}
 ofstream o(dir+"/blocks.bin",ios::binary);o.write((char*)bl.data(),bl.size()*sizeof(B));ofstream s(dir+"/small.bin",ios::binary);for(u64 k:sm)s.write((char*)&k,8);
 printf("blocks %llu cuts %llu labels %llu bad %llu small pairs %zu\n",nb,nc,nl,bad,sm.size());for(auto&h:hl)printf(" %d:%d",h.first,h.second);puts("");}
