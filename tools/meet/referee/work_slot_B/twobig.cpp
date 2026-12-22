// corrected "two free ends" at larger sizes, by composition only (exact pieces <=12 nodes, ring lemma, inside out): random half-combs, every F node with 1..2 leaves.
// usage: twobig N seconds seed [z] : z = one bare stretch of z letters in the middle. Reports pairs not reached beyond the proved exceptions.
#include "lines.h"
typedef bitset<256> BS;struct M{int l,cy;vector<BS>P;};
int main(int c,char**v){int N=atoi(v[1]);double S=atof(v[2]);mt19937 g(atoi(v[3]));int z=c>4?atoi(v[4]):0;vector<string>a;words(12,2,a);map<string,Tab>X;for(auto&w:a)X[w]=Lines(w).T;
 auto t0=chrono::steady_clock::now();long nw=0,wm=0,pm=0,pairs=0;vector<string>ex;int mx=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<S){int f=g()%2;string w;int T=N/2+g()%(N/2);int style=g()%4;auto let=[&](){return style==0?1:style==1?2:1+int(g()%2);};while(nn(w)<T/2)w+=(int(w.size())%2==f)?char('0'+let()):'0';if(z){for(int i=0;i<z;i++)w+='0';}while(nn(w)<T||w.size()<6)w+=(int(w.size())%2==f)?char('0'+let()):'0';if(g()%2)w+=(int(w.size())%2==f)?char('0'+let()):'0';
  int k=w.size();vector<vector<M>>D(k,vector<M>(k+1));
  for(int len=1;len<=k;len++)
#pragma omp parallel for schedule(dynamic,1)
   for(int i=0;i<=k-len;i++){string u=w.substr(i,len);M m;int o=0,cc=0;for(int j=0;j<len;j++){(j%2?cc:o)++;(j%2?o:cc)+=u[j]-'0';}m.l=o;m.cy=len%2?o:cc;m.P.assign(o,BS());
    if(nn(u)<=12){auto&t=X.at(u);for(int s=0;s<o;s++)for(int e=0;e<m.cy;e++)if(t[s]>>e&1)m.P[s][e]=1;}
    else{for(int j=1;j<len;j++){M&A=D[i][i+j],&C=D[i+j][i+len];for(int s=0;s<A.l;s++)for(int e=0;e<A.cy&&e<C.l;e++)if(A.P[s][e])m.P[s]|=C.P[e];}
     // inside out
     vector<BS>Q=m.P;for(int s=0;s<o;s++)for(int e=0;e<m.cy;e++)if(m.P[s][e])Q[o-1-s][m.cy-1-e]=1;m.P=Q;}
    D[i][i+len]=m;}
  M&m=D[0][k];nw++;mx=max(mx,nn(w));bool same=k%2;int o=m.l,miss=0;string s;bool bare=same&&f==1;
  for(int t=0;t<o;t++)for(int e=0;e<m.cy;e++){int ys=m.cy-1-e;pairs++;if(m.P[t][e]){ // must never hit a proved exception
     bool px=(same&&ys==t)||(!same&&((t==0&&ys==0)||(t==o-1&&e==0)))||(bare&&((t+ys==1)||(t+ys==2*o-3)));if(px)puts("CONTRADICTION");continue;}
    if(same&&ys==t)continue;if(!same&&((t==0&&ys==0)||(t==o-1&&e==0)))continue;if(bare&&((t+ys==1&&t!=ys)||(t+ys==2*o-3&&t!=ys)))continue;miss++;if(s.size()<60)s+=" ("+to_string(t)+","+to_string(e)+")";}
  if(miss){wm++;pm+=miss;if(ex.size()<4)ex.push_back(w+" o="+to_string(o)+" cy="+to_string(m.cy)+" missed "+to_string(miss)+s);}}
 printf("N<=%d bare stretch %d: words %ld (largest %d nodes), pairs %ld; words with a pair not reached beyond the exceptions %ld (pairs %ld)\n",N,z,nw,mx,pairs,wm,pm);for(auto&s:ex)puts(("   "+s).c_str());}
