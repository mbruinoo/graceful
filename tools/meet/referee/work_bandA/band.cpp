// Referee band_A: independent check of bandfix B1-B5, the sorted-matching lemma,
// B3 (down-to-down), and the top-band corollary. Own code.
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> L; vector<int> A; // lengths (desc) and starts
long long cnt[20]; 
struct Stats{long long lines=0,ins=0,bad1=0,bad2=0,bad4=0,lem=0,b3=0,topgr=0,topins=0,grB1=0,grB2=0,cls4=0;} S;
int par[32]; int fnd(int x){while(par[x]!=x)x=par[x]=par[par[x]];return x;}
int Dg,Mg; bool gracefulMode;
void processLine(){
  S.lines++;
  int m=n-1; // number of brackets
  vector<int> lo(m),hi(m),len(m);
  for(int i=0;i<m;i++){lo[i]=A[i];hi[i]=A[i]+L[i];len[i]=L[i];}
  for(int g=0;g<=n;g++){
    vector<int> c(m);
    for(int i=0;i<m;i++) c[i]=(lo[i]<g && g<=hi[i]);
    // lemma: sort by (len, c) and check len+c nondecreasing
    vector<int> idx(m); iota(idx.begin(),idx.end(),0);
    sort(idx.begin(),idx.end(),[&](int a,int b){ if(len[a]!=len[b])return len[a]<len[b]; return c[a]<c[b];});
    for(int i=0;i+1<m;i++) if(len[idx[i]]+c[idx[i]]>len[idx[i+1]]+c[idx[i+1]]) S.lem++;
    for(int v=0;v<n;v++){
      S.ins++;
      int vp = v<g? v : v+1; int e=abs(vp-g);
      // actual new multiset
      vector<int> cntl(n+2,0); cntl[e]++;
      for(int i=0;i<m;i++) cntl[len[i]+c[i]]++;
      bool gr=true; for(int x=1;x<=n;x++) if(cntl[x]!=1) gr=false;
      if(gracefulMode){
        // classify actual: down (D<M), up, graceful, other
        int dbl=-1,mis=-1,ndbl=0,nmis=0,bad=0;
        for(int x=1;x<=n;x++){ if(cntl[x]==2){dbl=x;ndbl++;} else if(cntl[x]==0){mis=x;nmis++;} else if(cntl[x]!=1) bad=1;}
        string act;
        if(cntl[0]||cntl[n+1]) bad=1;
        if(bad||ndbl>1||nmis>1) act="other"; else if(ndbl==0) act="g"; else act=(dbl<mis?"d":"u")+to_string(dbl)+","+to_string(mis);
        // predicted per T2/B4/B5
        // lengths are 1..n-1 each once: shadow set by length
        vector<int> sh(n,0); for(int i=0;i<m;i++) sh[len[i]]=c[i];
        vector<int> unAbove, shBelow;
        for(int x=1;x<=n-1;x++){ if(x>=e && !sh[x]) unAbove.push_back(x); if(x<e && sh[x]) shBelow.push_back(x);}
        auto contig=[&](vector<int>&w){for(size_t i=1;i<w.size();i++) if(w[i]!=w[i-1]+1) return false; return true;};
        string pred="other";
        if(e<1||e>n) pred="other";
        else if(unAbove.empty()&&shBelow.empty()) pred="g";
        else if(shBelow.empty()&&contig(unAbove)) pred="d"+to_string(unAbove.front())+","+to_string(unAbove.back()+1);
        else if(unAbove.empty()&&contig(shBelow)) pred="u"+to_string(shBelow.back()+1)+","+to_string(shBelow.front());
        if(pred!=act){ if(!(pred=="other"&&act=="other")) {S.bad4++; if(S.bad4<5) fprintf(stderr,"B4/5 mismatch n=%d g=%d v=%d pred=%s act=%s\n",n,g,v,pred.c_str(),act.c_str());}}
        if(act!="other"&&act!="g") S.cls4++;
      } else {
        int D=Dg,M=Mg; bool pred;
        if(D<M){ // B1
          pred = (e>=M+1 && e<=n);
          int dsh=0;
          for(int i=0;i<m&&pred;i++){int x=len[i];
            if(x==D){dsh+=c[i];continue;}
            bool want = (x>D && x<M) || x>=e;
            if(c[i]!=want) pred=false;}
          if(dsh!=1) pred=false;
          if(pred!=gr){S.bad1++; if(S.bad1<5)fprintf(stderr,"B1 mismatch n=%d D=%d M=%d g=%d v=%d\n",n,D,M,g,v);}
          if(gr) S.grB1++;
          if(M==n-1){S.topins++; if(gr) S.topgr++;}
        } else { // B2
          pred = (e>=1 && e<=M);
          int dsh=0;
          for(int i=0;i<m&&pred;i++){int x=len[i];
            if(x==D){dsh+=c[i];continue;}
            bool want = x>=e && !(x>M && x<D);
            if(c[i]!=want) pred=false;}
          if(dsh!=1) pred=false;
          if(pred!=gr){S.bad2++; if(S.bad2<5)fprintf(stderr,"B2 mismatch n=%d D=%d M=%d g=%d v=%d\n",n,D,M,g,v);}
          if(gr) S.grB2++;
        }
        // B3 for down->down: offsets
        if(D<M){
          int dbl=-1,mis=-1,ndbl=0,nmis=0; bool ok=!cntl[0]&&!cntl[n+1];
          for(int x=1;x<=n;x++){ if(cntl[x]==2){dbl=x;ndbl++;} else if(cntl[x]==0){mis=x;nmis++;} else if(cntl[x]!=1) ok=false;}
          if(ok&&ndbl==1&&nmis==1&&dbl<mis){
            // old band lengths (as multiset of brackets): one D (the shadowed-first? convention), D+1..M-1
            // check: rows below r: new offset = old + c ; at/above: old + c - 1, using sorted order with ties shadowed above
            vector<int> idx(m); iota(idx.begin(),idx.end(),0);
            sort(idx.begin(),idx.end(),[&](int a,int b){ if(len[a]!=len[b])return len[a]<len[b]; return c[a]<c[b];});
            int r=1; for(int i=0;i<m;i++) if(len[idx[i]]+c[idx[i]]<e) r++; // new bracket placed before ties
            // new sorted list: old in order with new bracket inserted at r
            for(int i=0;i<m;i++){int rank=i+1; int nr = rank<r? rank: rank+1;
              int oo=len[idx[i]]-rank, no=len[idx[i]]+c[idx[i]]-nr;
              if(oo<-1||oo>0) {S.b3++;}
              if(rank<r){ if(!(no==oo||(oo==-1&&no==0))) S.b3++; }
              else { if(!(no==oo||(oo==0&&no==-1))) S.b3++; }
              if(no<-1||no>0) S.b3++;
            }
          }
        }
      }
    }
  }
}
void rec(int i){
  if(i==(int)L.size()){processLine();return;}
  int d=L[i];
  int st=0; if(i>0&&L[i-1]==d) st=A[i-1]+1;
  for(int a=st;a+d<=n-1;a++){
    int x=fnd(a),y=fnd(a+d); if(x==y) continue;
    int save[32]; memcpy(save,par,sizeof par);
    par[x]=y; A[i]=a; rec(i+1); memcpy(par,save,sizeof par);
  }
}
int main(int argc,char**argv){
  int N=atoi(argv[1]);
  for(n=3;n<=N;n++){
    Stats before=S;
    // graceful lines
    gracefulMode=true; L.clear(); for(int x=n-1;x>=1;x--) L.push_back(x); A.assign(n-1,0);
    for(int i=0;i<32;i++)par[i]=i; long long l0=S.lines; rec(0);
    long long grl=S.lines-l0;
    gracefulMode=false; long long l1=S.lines;
    for(int D=1;D<=n-1;D++)for(int M=1;M<=n-1;M++){ if(D==M)continue;
      Dg=D;Mg=M; L.clear(); for(int x=n-1;x>=1;x--){ if(x==M)continue; L.push_back(x); if(x==D)L.push_back(x);} A.assign(n-1,0);
      for(int i=0;i<32;i++)par[i]=i; rec(0);}
    printf("n=%d graceful lines %lld, one-band lines %lld, inserts so far %lld | B1 bad %lld B2 bad %lld B4/5 bad %lld lemma bad %lld B3 bad %lld | top-band inserts %lld graceful %lld | graceful from down %lld up %lld, band results from graceful %lld\n",
      n,grl,S.lines-l1,S.ins,S.bad1,S.bad2,S.bad4,S.lem,S.b3,S.topins,S.topgr,S.grB1,S.grB2,S.cls4);
    fflush(stdout);
  }
}
