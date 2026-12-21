// createrule.cpp: the other half of a one-band D move. Exhaustive check on every graceful line on n dots, every insert:
//  B4: the new line (n+1 dots) is a one-band line with D doubled, M missing, D < M  (a down band, rows D+1..M)
//      iff the brackets over the gap are exactly {all lengths >= e} minus {lengths D..M-1}, where e <= D < M <= n
//      and e is the new bracket.  (The band is the hole left in an otherwise sorted shadow.)
//  B5: it gives an up band (D doubled, M missing, D > M) iff every length >= e is over the gap and the lengths below e
//      over the gap form one nonempty block M..D-1 (so M < D <= e).
// usage: ./createrule NMAX
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> lens; int A[32],B[32],par_[32]; long nl,ni,bad,nband,nw1,nup;
int fnd(int x){ while(par_[x]!=x) x=par_[x]; return x; }
void check(){ nl++; int m=n-1;
  for(int g=0;g<=n;g++){ vector<int> cc(n+1,0); for(int i=0;i<m;i++) if(A[i]<g&&B[i]>=g) cc[lens[i]]++;
    for(int v=0;v<n;v++){ ni++; int vp=v+(v>=g), e=abs(vp-g);
      vector<int> cnt(n+2,0); for(int i=0;i<m;i++) cnt[lens[i]+(A[i]<g&&B[i]>=g)]++; cnt[e]++;
      int miss=0,mv=-1,dbl=0,dv=-1; for(int l=1;l<=n;l++){ if(!cnt[l]){miss++;mv=l;} if(cnt[l]>1){dbl+=cnt[l]-1;dv=l;} }
      bool down = (miss==1&&dbl==1&&dv<mv); if(miss==1&&dbl==1&&dv>mv) nup++;
      // prediction: find D,M from shadow: shadow must be {l>=e} \ [D,M-1] with e<=D<M<=n, nonempty hole
      bool pred=false; int pD=-1,pM=-1;
      { // lengths >= e not in shadow, lengths < e in shadow
        bool ok=true; for(int l=1;l<e&&l<=m;l++) if(cc[l]) ok=false;
        vector<int> hole; for(int l=e;l<=m;l++) if(!cc[l]) hole.push_back(l);
        if(ok && !hole.empty()){ bool contig=true; for(size_t j=1;j<hole.size();j++) if(hole[j]!=hole[j-1]+1) contig=false;
          if(contig){ pred=true; pD=hole[0]; pM=hole.back()+1; } }
        if(e>n) pred=false; }
      if(pred!=down || (down && (pD!=dv||pM!=mv))){ bad++; if(bad<5) fprintf(stderr,"mismatch n=%d g=%d v=%d e=%d\n",n,g,v,e); }
      { bool up=(miss==1&&dbl==1&&dv>mv); bool ok=true; for(int l=e;l<=m;l++) if(!cc[l]) ok=false; vector<int> low; for(int l=1;l<e&&l<=m;l++) if(cc[l]) low.push_back(l);
        bool pu=false; int uM=-1,uD=-1; if(ok && !low.empty() && e<=n){ bool contig=true; for(size_t j=1;j<low.size();j++) if(low[j]!=low[j-1]+1) contig=false; if(contig){ pu=true; uM=low[0]; uD=low.back()+1; } }
        if(pu!=up || (up && (uM!=mv||uD!=dv))){ bad++; if(bad<5) fprintf(stderr,"up mismatch n=%d g=%d v=%d e=%d\n",n,g,v,e);} }
      if(down){ nband++; if(mv==dv+1) nw1++; }
    } } }
void rec(int k){ if(k==(int)lens.size()){check();return;} int l=lens[k]; for(int a=0;a+l<n;a++){ int x=fnd(a),y=fnd(a+l); if(x==y) continue; par_[x]=y; A[k]=a; B[k]=a+l; rec(k+1); par_[x]=x; } }
int main(int argc,char**argv){ int NMAX=atoi(argv[1]);
  for(n=2;n<=NMAX;n++){ long l0=nl,i0=ni,b0=bad,nb0=nband,w0=nw1,u0=nup; lens.clear(); for(int l=n-1;l>=1;l--) lens.push_back(l); for(int i=0;i<n;i++) par_[i]=i; rec(0);
    printf("n=%d graceful lines %ld inserts %ld -> down-band %ld (width 1: %ld), up-band %ld, disagreements %ld\n",n,nl-l0,ni-i0,nband-nb0,nw1-w0,nup-u0,bad-b0); fflush(stdout);}
}
