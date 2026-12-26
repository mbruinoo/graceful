// tests every line of the writer's certificate from the definition (stdin); writes blocks in the record format of blocksA, cuts as text
// B sigma-digits: "B x y sigma p q a b : places x outside-in, places y outside-in";  C "x p d : places"
#include "ra.h"
int main(int c,char**v){FILE*o=fopen(v[1],"wb");ofstream co(v[2]);string ln;u64 nb=0,nc=0,bad=0;map<array<u64,5>,vector<u16>>M;map<int,u64>hist,hc;
 while(getline(cin,ln)){istringstream is(ln);string t;is>>t;if(t=="B"){string x,y,cc;int sg,p,q,a,b;is>>x>>y>>sg>>p>>q>>a>>b>>cc;nb++;G g;W X=S2W(x),Y=S2W(y);auto f=g.strand(X,0);auto h=g.strand(Y,sg);/* y outside in: starts at the last node of w */
   vector<int>pl;int z;while(is>>z)pl.push_back(z);bool ok=cc==":"&&good(g,pl)&&pl[f.first]==p&&pl[h.first]==q&&g.cnt[g.side[f.second]]-1-pl[f.second]==a&&g.cnt[g.side[h.second]]-1-pl[h.second]==b;
   if(!ok||p>4||q>31||a>15||b>15){if(bad++<5)cerr<<"BAD "<<ln<<"\n";continue;}hist[g.n]++;W yy=rev(Y);u64 kx=nodes(X),ky=nodes(Y);M[{kx,ky,RK.rank(X.data(),X.size(),kx),RK.rank(yy.data(),yy.size(),ky),(u64)sg}].push_back(p|q<<3|a<<8|b<<12);}
  else if(t=="C"){string x,cc;int p,d;is>>x>>p>>d>>cc;nc++;G g;W X=S2W(x);auto f=g.strand(X,0);vector<int>pl;int z;while(is>>z)pl.push_back(z);bool ok=cc==":"&&good(g,pl)&&pl[f.first]==p&&pl[f.second]==d;if(!ok){if(bad++<5)cerr<<"BAD "<<ln<<"\n";continue;}hc[g.n]++;co<<x<<" "<<p<<" "<<d<<"\n";}
  else {bad++;cerr<<"? "<<ln<<"\n";}}
 for(auto&m:M){auto&k=m.first;u32 h[6]={(u32)k[0],(u32)k[1],(u32)k[2],(u32)k[3],(u32)k[4],(u32)m.second.size()};fwrite(h,4,6,o);fwrite(m.second.data(),2,m.second.size(),o);}fclose(o);
 printf("blocks %lu cuts %lu bad %lu\nblocks by nodes:",nb,nc,bad);for(auto&h:hist)printf(" %d:%lu",h.first,h.second);printf("\ncuts by nodes:");for(auto&h:hc)printf(" %d:%lu",h.first,h.second);puts("");}
