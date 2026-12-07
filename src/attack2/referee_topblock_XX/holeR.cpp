// Referee XX: test claim D for larger m. A block at offset m with k legs contains a top block H on
// [h+1,h+2j] iff (H exists at offset h with j legs) and the remaining legs R form a structure on
// S = [m+1,h] U [h+2j+1,m+2k] whose labels and numbers are both exactly S (with |u-v|<u).
// R does not depend on H, so we enumerate R exhaustively for every (h,j) with j>=2h+1 (Lemma N on H).
// usage: ./holeR mmax extra   (k from 2m+1 to 4m+2+extra)
#include <cstdio>
#include <cstdlib>
int m,k,N; bool inS[400], lab[400], num[400]; long long cnt; int ex[400][2], nl;
bool firstEx; 
void rec(int w){
  while(w>m && (!inS[w] || lab[w])){ if(inS[w] && !num[w]) return; w--; }
  if(w==m){ cnt++; if(firstEx){ firstEx=false; printf("     R:"); for(int i=0;i<nl;i++) printf(" (%d,%d)",ex[i][0],ex[i][1]); printf("\n");} return; }
  if(!num[w]){
    lab[w]=num[w]=true;
    for(int v=m+1; v<w; v++){ int x=w-v; if(x<m+1||!inS[v]||!inS[x]||lab[v]||num[x]) continue;
      lab[v]=num[x]=true; ex[nl][0]=w; ex[nl][1]=v; nl++; rec(w-1); nl--; lab[v]=num[x]=false; }
    lab[w]=num[w]=false;
  } else {
    lab[w]=true;
    for(int u=w/2+1; u<w; u++){ int x=w-u; if(x<m+1||x>=u||!inS[u]||!inS[x]||lab[u]||num[u]||num[x]) continue;
      lab[u]=num[u]=num[x]=true; ex[nl][0]=u; ex[nl][1]=w; nl++; rec(w-1); nl--; lab[u]=num[u]=num[x]=false; }
    lab[w]=false;
  }
}
int main(int argc,char**argv){
  setvbuf(stdout,NULL,_IOLBF,0);
  m=atoi(argv[1]); int kmax=atoi(argv[2]); int firstK=-1;
  for(k=2*m+1;k<=kmax;k++){
    N=m+2*k; long long tot=0;
    for(int h=m; h<N; h++) for(int j=2*h+1; h+2*j<=N; j++){
      if(h==m && j==k) continue;
      for(int t=0;t<=N;t++){inS[t]=(t>m && (t<=h || t>h+2*j)); lab[t]=num[t]=false;}
      cnt=0; nl=0; firstEx=(firstK<0 && tot==0);
      rec(N);
      if(cnt>0 && tot==0 && firstK<0) printf("   ^ first R found: m=%d k=%d h=%d j=%d b=%d |U|=%d count=%lld\n",m,k,h,j,h-m,N-h-2*j,cnt);
      tot+=cnt;
      if(cnt>0 && k<=4*m+2) printf("COUNTEREXAMPLE m=%d k=%d h=%d j=%d count=%lld\n",m,k,h,j,cnt);
    }
    if(tot>0 && firstK<0) firstK=k;
  }
  printf("m=%d: k<=4m+2=%d has no hole; smallest k<=%d admitting a hole: %d  [D bound 4m+3=%d]\n",m,4*m+2,kmax,firstK,4*m+3);
}
