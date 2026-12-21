// classes N: does (d) hold in classes T, N, B?  L buildable in class X, D clean, |D|=2, slot 0 pinned: is the clone buildable in X?
// T: single inserts. B: also a two-leaf move with a halfway line having one doubled and one missing length. N: that, with missing = doubled+1, first leaf of length D, second of length D+2.
#include "gl.h"
struct X{int cls;unordered_map<string,char> M;
 bool half(const Line&L,int y,int z){ // take z only; y stays. halfway line one-band?
  Line H=take(L,{z});int m=dots(H);vector<int> h(m+1,0);for(auto&e:H)h[min(m,len(e))]++;int D=0,Mi=0,n2=0,n0=0;for(int d=1;d<m;d++){if(h[d]==2)n2++,D=d;if(h[d]>2)return false;if(!h[d])n0++,Mi=d;}if(h[m]||n2!=1||n0!=1)return false;
  if(cls==2)return true;int yy=y-(z<y);return Mi==D+1&&abs(yy-parent(H,yy))==D&&abs(z-parent(L,z))==D+2;}
 bool ok(Line L){norm(L);if(L.size()<=1)return true;string k=keyof(L);auto it=M.find(k);if(it!=M.end())return it->second;auto d=degs(L);vector<int> lv;for(int i=1;i<(int)d.size();i++)if(d[i]==1)lv.push_back(i);bool r=false;
  for(int y:lv){Line R=take(L,{y});if(graceful(R)&&ok(R)){r=true;break;}}
  if(!r&&cls)for(int y:lv)for(int z:lv)if(y!=z&&!r&&L.size()>2&&half(L,y,z)){Line R=take(L,{y,z});if(graceful(R)&&ok(R))r=true;}
  return M[k]=r;}};
X x[3];long n[3],b[3];string ex[3];int m;Line cur;
void test(Line L){norm(L);auto d=degs(L);vector<int> lv;for(int i=1;i<m;i++)if(d[i]==1)lv.push_back(i);for(size_t i=0;i<lv.size();i++)for(size_t j=i+1;j<lv.size();j++){vector<int> D={lv[i],lv[j]};if(!clean(L,D))continue;vector<int>p,c;Line P=clone(L,D,p,c);
 for(int k=0;k<3;k++)if(x[k].ok(L)){n[k]++;if(!x[k].ok(P)){if(!b[k]++){ostringstream o;for(auto&e:L)o<<e.first<<"-"<<e.second<<" ";o<<" pair "<<D[0]<<","<<D[1];ex[k]=o.str();}}}}}
void rec(int d,vector<int> p){if(!d){test(cur);return;}for(int s=0;s+d<m;s++){int a=p[s],q=p[s+d];if(a==q)continue;auto r=p;for(int&z:r)if(z==a)z=q;cur.push_back({s,s+d});rec(d-1,r);cur.pop_back();}}
int main(int c,char**v){for(int k=0;k<3;k++)x[k].cls=k;for(m=4;m<=atoi(v[1]);m++){vector<int>p(m);iota(p.begin(),p.end(),0);rec(m-1,p);for(int k=0;k<3;k++)printf("%d dots class %c: %ld clean pairs, %ld clones not buildable; first: %s\n",m,"TNB"[k],n[k],b[k],ex[k].c_str());}}
