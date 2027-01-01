// Random graphs "in rows" (section 1 of unequal_B.md): the identity (I), the inequality (II), and p+l <= 3(a-1) for rows with no branch node above.
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std; typedef long long L;
int main(int c,char**v){ L trials=atoll(v[1]); mt19937_64 g(atoi(v[2])); auto U=[&](int n){ return (int)(g()%n); };
  L rows=0,eq=0,path=0,tight=0,wideleaf=0,bad=0; double best=0;
  for(L t=0;t<trials;t++){ int md=U(3)==0?6:U(2)?3:2;            // largest degree allowed
    struct N{int side,num,up,dn,comp;}; vector<N> a; vector<int> par; auto root=[&](int x){ while(par[x]!=x) x=par[x]=par[par[x]]; return x; };
    int used[2]={0,0}, side=0; vector<int> row; int n=1+U(6); for(int i=0;i<n;i++){ row.push_back(a.size()); a.push_back({0,i,0,0,0}); par.push_back(par.size()); } used[0]=n; L F=0; bool cyc=false; int R=1+U(9);
    for(int r=0;r<R;r++){ int A=a[row[0]].num, B=used[1-side]; L D=F-A-B; if(D<0) break; int nn=row.size(); vector<int> next; bool ok=true; int e=0;
      auto need=[&]{ for(int x:row) if(a[x].up+a[x].dn==0) return true; return false; }; int extra=U(2*nn+1);
      for(;;){ if(!need()&&e>0&&(extra--)<=0) break; L s=D+e; vector<pair<int,int>> op;
        for(int x=0;x<nn&&x<=s;x++){ int y=s-x; if(y>nn+60) continue; if(a[row[x]].up+a[row[x]].dn>=md) continue; if(y<(int)next.size()&&a[next[y]].up>=md) continue; op.push_back({x,y}); }
        if(op.empty()){ ok=!need()&&e>0; break; } auto [x,y]=op[U(op.size())]; while((int)next.size()<=y){ next.push_back(a.size()); a.push_back({1-side,B+(int)next.size()-1,0,0,0}); par.push_back(par.size()); }
        int i=row[x],j=next[y]; a[i].dn++; a[j].up++; int p=root(i),q=root(j); if(p==q) cyc=true; par[p]=q; e++; }
      if(!ok) break; if(U(4)==0){ int k=U(3); while(k--){ next.push_back(a.size()); a.push_back({1-side,B+(int)next.size()-1,0,0,0}); par.push_back(par.size()); } }
      F+=e; used[1-side]=B+next.size(); side=1-side; row=next;
      // the row just made is row r of the lemma
      L S=used[0]+used[1],dl=used[side]-used[1-side]; L W=0,T2=0,p=0,cc=0,be=0,l[2]={0,0},b2=0; bool br=false; vector<char> in(a.size()); for(int x:row) in[x]=1;
      for(size_t i=0;i<a.size();i++){ L d=in[i]?a[i].up:a[i].up+a[i].dn, w=2-d, e2=S-2*a[i].num; W+=w; T2+=w*e2; if(d>2){ br=true; be+=d-2; b2+=(d-2)*e2; } if(in[i]){ if(d==1) p++; if(d<2) cc+=2-d; } else if(d==1) l[a[i].side]++; }
      rows++; if(4*T2!=4*S+W*W+2*W-4*dl*dl) bad++;                                   // (I) times 8
      L lf=l[0]+l[1], lhs=2*(p*p+l[0]*l[0]+l[1]*l[1]+cc+lf+be*(cc+1+lf)), rhs=4*S+be*be+4*b2; if(lhs>rhs) bad++; if(lhs==rhs) eq++;
      if(!br&&!cyc){ path++; vector<int> sz(a.size()); int mx=0; for(size_t i=0;i<a.size();i++) mx=max(mx,++sz[root(i)]); if(p+lf>3*(mx-1)&&mx>1) bad++; if(mx>1){ best=max(best,double(p+lf)/(mx-1)); if(lf>=3&&p>=3) wideleaf++; } } } }
  printf("rows %lld, equality in (II) %lld, rows of bare paths %lld (with 3 or more leaves above and p >= 3: %lld), largest (p+l)/(a-1) seen %.3f, WRONG %lld\n",rows,eq,path,wideleaf,best,bad); return bad!=0; }
