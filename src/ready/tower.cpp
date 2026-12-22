// Run 2: tower with p fixed. usage: tower nmax k pairs(0/1) free(0/1: may p become a leaf, v keeps 3) 
#include "lines.h"
struct Cut2{Cut c;int M;};
static Cut lift2(const Line&M,int N,int z1,int z2){Cut c;memset(c.a,255,16);memset(c.b,254,16);if(z1>z2)swap(z1,z2);for(int l=1;l<=N;l++){int x=M.a[l],y=x+l;if(x==z1||y==z1||x==z2||y==z2)continue;x-=(x>z1)+(x>z2);y-=(y>z1)+(y>z2);int d=y-x;if(c.a[d]==255)c.a[d]=x;else if(c.b[d]==254)c.b[d]=x;/* third arc of a length never matches twice */}return c;}
int main(int c,char**v){int nmax=atoi(v[1]),K=atoi(v[2]),PR=atoi(v[3]);Rows p1,p2;
 for(int n=5;n<=nmax;n++){Rows R;collect(n,R);int N=n-1;vector<pair<const u64,Row>*> rows;for(auto&kv:R)rows.push_back(&kv);
  long lost=0,base=0,tot=0,got=0;vector<string> notes;vector<vector<Line>> keep(rows.size());
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<rows.size();i++){Row&r=rows[i]->second;Tree t;int m=r.L.size();vector<char> ok(m,0);vector<int> st;bool legal=false;
    struct It{const vector<Line>*S;Cut c;int M;int off;};vector<It> its;
    for(int e=0;e<m;e++){auto&M=r.L[e];build(M,N,t);unsigned mk=readyMask(M.a,N);for(int p=1;p<=N;p++)if(mk>>p&1){if(t.adj[p].size()<2||hsh(t,0,-1,p)!=rows[i]->first)continue;
      vector<int> lf;for(int z=1;z<=N;z++)if(t.adj[z].size()==1)lf.push_back(z);
      for(int z:lf){int q=t.adj[z][0];if(q==0&&t.adj[0].size()<=3)continue;if(q==p&&t.adj[p].size()<=2)continue;legal=true;auto it=p1.find(hsh(t,0,-1,p,z));if(it!=p1.end()&&it->second.L.size())its.push_back({&it->second.L,lift(M,N,z),e,1});}
      if(PR)for(size_t x=0;x<lf.size();x++)for(size_t y=x+1;y<lf.size();y++){int q=t.adj[lf[x]][0],s=t.adj[lf[y]][0];int dv=(q==0)+(s==0),dp=(q==p)+(s==p);if(dv&&(int)t.adj[0].size()-dv<3)continue;if(dp&&(int)t.adj[p].size()-dp<2)continue;
        // tree minus two leaves: rebuild
        Tree u=t;int z1=lf[x],z2=lf[y];auto era=[&](int z){int w=u.adj[z][0];auto&A=u.adj[w];A.erase(find(A.begin(),A.end(),z));u.adj[z].clear();};era(z1);era(z2);auto it=p2.find(hsh(u,0,-1,p));if(it!=p2.end()&&it->second.L.size())its.push_back({&it->second.L,lift2(M,N,z1,z2),e,2});}
      break;}}
    if(!legal){for(auto&x:ok)x=1;
      #pragma omp atomic
      base++;}
    else{for(auto&I:its){if(ok[I.M])continue;int need=N-I.off-K;for(auto&L:*I.S)if(same(I.c,L)>=need){ok[I.M]=1;break;}}
      if(K>1){for(int e=0;e<m;e++)if(ok[e])st.push_back(e);vector<int> rest;for(int e=0;e<m;e++)if(!ok[e])rest.push_back(e);
        while(st.size()&&rest.size()){int e=st.back();st.pop_back();__m128i l=_mm_loadu_si128((const __m128i*)r.L[e].a);size_t w=0;for(int f:rest){int s=__builtin_popcount(_mm_movemask_epi8(_mm_cmpeq_epi8(l,_mm_loadu_si128((const __m128i*)r.L[f].a)))&((2<<N)-2));if(s>=N-K){ok[f]=1;st.push_back(f);}else rest[w++]=f;}rest.resize(w);}}}
    for(int e=0;e<m;e++)if(ok[e])keep[i].push_back(r.L[e]);
    #pragma omp critical
    {tot+=m;got+=keep[i].size();if(keep[i].empty()){lost++;notes.push_back("   lost "+r.name+"  ready lines "+to_string(m));}}}
  printf("k=%d pairs=%d n=%d rows %zu base %ld lost %ld  lines reached %ld of %ld\n",K,PR,n,rows.size(),base,lost,got,tot);sort(notes.begin(),notes.end());for(size_t i=0;i<notes.size()&&i<6;i++)puts(notes[i].c_str());fflush(stdout);
  for(size_t i=0;i<rows.size();i++)rows[i]->second.L.swap(keep[i]);p2.swap(p1);p1.swap(R);}
}
