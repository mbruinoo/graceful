// bandrule.cpp: step 1. Exhaustive check of the one-band insert rules against brute force.
// A one-band line on n dots: n-1 brackets forming a tree, lengths = {1..n-1} with length D doubled and length M missing.
//   D < M: "down band", rows lo=D+1..hi=M shifted down one (the band brackets sit at lengths D..M-1, one copy of D).
//   D > M: "up band", rows M..D-1 shifted up one (band brackets at lengths M+1..D, one copy of D).
// Insert at gap g (0..n) a leaf joined to old dot v; old brackets crossing g grow by one; new bracket e = distance.
// Rules checked (n dots before the insert):
//  B1 (down band, repair): graceful iff hi+1 <= e <= n and the crossing set is exactly
//      {one of the two length-D brackets} + {all lengths D+1..M-1} + {all lengths e..n-1}.
//  B2 (up band, repair): graceful iff e <= M and the crossing set is exactly
//      {all lengths e..M-1} + {one of the two D's} + {all lengths D+1..n-1}   (= everything of length >= e except the band).
//  B3 (offset rule, any line): rank the old brackets by length, ties: a crossing one above a non-crossing one.
//      offset o_i = len_i - i. New bracket's rank r = 1 + #{old brackets whose new length < e}  (new bracket below equals).
//      Then the new line's offsets are o'_i = o_i + c_i (i<r), o'_r = e - r, o'_{i+1} = o_i + c_i - 1 (i>=r).
//      Checked by comparing to the sorted new lengths.  Consequences for one-band classes are tallied:
//      down band -> down band: rows below r may only leave the band, rows at or above r may only join it.
// usage: ./bandrule NMAX
#include <bits/stdc++.h>
using namespace std;
int n, D, M; vector<int> len; vector<int> A(32), B(32); // edge i: slots A[i] < B[i]
long nlines, ninserts, bad1, bad2, bad3, nrep, nrepUp, n11, cls[6];
map<string,long> trans;
int par_[32];
int fnd(int x){ while(par_[x]!=x) x=par_[x]; return x; }
vector<int> lens; // lengths to place, decreasing
void check(){
  nlines++;
  int m=n-1; // edges
  // per gap
  for(int g=0; g<=n; g++){
    vector<int> c(m); for(int i=0;i<m;i++) c[i]=(A[i]<g && B[i]>=g);
    for(int v=0; v<n; v++){
      ninserts++;
      int vp = v + (v>=g); int e = abs(vp-g);
      // brute force class of new line (n+1 dots, lengths should be 1..n)
      vector<int> cnt(n+2,0); for(int i=0;i<m;i++) cnt[lens[i]+c[i]]++; cnt[e]++;
      int miss=0, mv=-1, dbl=0, dv=-1, over=0; for(int l=1;l<=n;l++){ if(!cnt[l]){miss++;mv=l;} if(cnt[l]>1){dbl+=cnt[l]-1;dv=l;} } over=cnt[n+1];
      bool grace = (miss==0 && !over);
      int kind = grace?0 : (miss==1&&dbl==1&&!over) ? (dv<mv?1:2) : 3;
      cls[kind]++;
      // B1/B2 prediction
      bool pred;
      { // crossing multiset by length
        vector<int> cc(n+1,0); for(int i=0;i<m;i++) if(c[i]) cc[lens[i]]++;
        vector<int> want(n+1,0);
        if(D<M){ if(e<M+1||e>n) pred=false; else { want[D]=1; for(int l=D+1;l<=M-1;l++) want[l]=1; for(int l=e;l<=n-1;l++) want[l]++; pred = (cc==want); } }
        else { if(e>M||e<1) pred=false; else { for(int l=e;l<=M-1;l++) want[l]=1; want[D]=1; for(int l=D+1;l<=n-1;l++) want[l]=1; pred=(cc==want);} }
      }
      if(pred!=grace){ if(D<M) bad1++; else bad2++; if(bad1+bad2<5){ fprintf(stderr,"B1/B2 mismatch n=%d D=%d M=%d g=%d v=%d e=%d grace=%d\n",n,D,M,g,v,e,grace);} }
      if(grace){ if(D<M) nrep++; else nrepUp++; }
      // B3 offset rule
      vector<pair<int,int>> rk; for(int i=0;i<m;i++) rk.push_back({lens[i], c[i]}); sort(rk.begin(),rk.end());
      int r=1; for(auto&p:rk) if(p.first+p.second<e) r++;
      vector<int> o2(n+1); for(int i=1;i<=m;i++){ int oi=rk[i-1].first-i, ci=rk[i-1].second; if(i<r) o2[i]=oi+ci; else o2[i+1]=oi+ci-1; } o2[r]=e-r;
      vector<int> nl; for(int i=0;i<m;i++) nl.push_back(lens[i]+c[i]); nl.push_back(e); sort(nl.begin(),nl.end());
      bool ok3=true; for(int j=1;j<=n;j++) if(nl[j-1]-j!=o2[j]) ok3=false;
      if(!ok3){ bad3++; if(bad3<5) fprintf(stderr,"B3 mismatch n=%d D=%d M=%d g=%d v=%d\n",n,D,M,g,v); }
      if(kind==1 && D<M){ // down -> down: check "below r only leave, at/above r only join"
        // old band ranks [D+1,M]; new band ranks [D'+1, M']
        int D2=dv, M2=mv; char buf[64];
        bool below_ok=true, above_ok=true;
        for(int i=1;i<r;i++){ bool nb=(i>=D2+1&&i<=M2), ob=(i>=D+1&&i<=M); if(nb&&!ob) below_ok=false; }
        for(int i=r;i<=m;i++){ bool ob=(i>=D+1&&i<=M), nb=(i+1>=D2+1&&i+1<=M2); if(ob&&!nb) above_ok=false; }
        if(!below_ok||!above_ok){ bad3++; }
        // transition type
        const char* t;
        bool oldBelow = (M<r), newHasR = (r>=D2+1&&r<=M2);
        if(M2<r) t = (D2>=D && M2<=M) ? "shrink (new band inside old, both below new row)" : "other-below";
        else if(D2+1>r) t = oldBelow? "jump (old band repaired, fresh band above new row)" : "grow above new row";
        else t = oldBelow? "straddle (band reaches through the new row, old one below)" : "straddle, old band reaches new row";
        n11++; trans[t]++;
        (void)buf;
      }
    }
  }
}
void rec(int k){
  if(k==(int)lens.size()){ check(); return; }
  int l=lens[k];
  int start=0; if(k>0 && lens[k-1]==l) start=A[k-1]+1; // equal lengths: increasing start
  for(int a=start; a+l<n; a++){
    int x=fnd(a), y=fnd(a+l); if(x==y) continue;
    par_[x]=y; A[k]=a; B[k]=a+l; rec(k+1); par_[x]=x;
  }
}
int main(int argc,char**argv){
  int NMAX=atoi(argv[1]);
  for(n=3;n<=NMAX;n++){
    long l0=nlines,i0=ninserts,b0=bad1+bad2+bad3, r0=nrep, ru0=nrepUp; long c0[4]; for(int q=0;q<4;q++) c0[q]=cls[q];
    for(D=1;D<=n-1;D++) for(M=1;M<=n-1;M++){ if(D==M) continue;
      lens.clear(); for(int l=n-1;l>=1;l--){ if(l==M) continue; lens.push_back(l); if(l==D) lens.push_back(l);} 
      for(int i=0;i<n;i++) par_[i]=i; rec(0); }
    printf("n=%d one-band lines %ld, inserts %ld, disagreements %ld | results: graceful %ld (from down %ld, from up %ld), down-band %ld, up-band %ld, other %ld\n",
      n,nlines-l0,ninserts-i0,bad1+bad2+bad3-b0,cls[0]-c0[0],nrep-r0,nrepUp-ru0,cls[1]-c0[1],cls[2]-c0[2],cls[3]-c0[3]); fflush(stdout);
  }
  printf("total disagreements: B1 %ld, B2 %ld, B3 %ld\n",bad1,bad2,bad3);
  printf("down->down transitions by type (all n):\n"); for(auto&t:trans) printf("  %-62s %ld\n",t.first.c_str(),t.second);
}
