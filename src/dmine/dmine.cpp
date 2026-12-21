// dmine.cpp: corpus of two-leaf (D) moves on graceful lines, in triangle coordinates.
// A line on m dots: a[d] (d=1..m-1) = start slot of the bracket of length d, i.e. cell (row d, cell a[d]) of the
// triangle; edges (a[d], a[d]+d) form a tree. Key = 4 bits per row.
// A D move = (after-line P' on n dots, unordered pair of leaves whose joint peel is graceful) <-> insert into P.
// usage: ./dmine NMAX [examples]   prints tournament table for after-size n = 4..NMAX
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int NM;
vector<u64> keys[17];
vector<char> Lred[17], LDred[17], Stk[17], LD1[17], LD11[17];
vector<char> treeLD1[17], treeLD11[17], treeLD[17];
vector<int> tid[17]; // tree id per line
vector<char> treeL[17]; // tree has an L-reducible line
static inline int fnd(int*p,int x){while(p[x]!=x)x=p[x];return x;}
void enumr(int m,int d,int*p,int*L,vector<u64>&out){
  if(d==0){u64 k=0;for(int i=1;i<m;i++)k|=(u64)L[i]<<(4*(i-1));out.push_back(k);return;}
  for(int a=0;a+d<m;a++){int q[17];memcpy(q,p,sizeof(int)*m);int x=fnd(q,a),y=fnd(q,a+d);if(x==y)continue;q[x]=y;L[d]=a;enumr(m,d-1,q,L,out);}
}
static inline void dec(u64 k,int m,int*L){for(int i=1;i<m;i++)L[i]=(k>>(4*(i-1)))&15;}
static inline long idx(int m,u64 k){auto it=lower_bound(keys[m].begin(),keys[m].end(),k);if(it==keys[m].end()||*it!=k)return -1;return it-keys[m].begin();}
// remove slots S (sorted, ns of them, all leaves), close up. returns lengths after (len[d] = new length of old bracket d, 0 if removed)
// and key if graceful.
static inline bool closeit(const int*L,int m,const int*S,int ns,u64&key,int*nl=nullptr){
  int mm=m-ns; unsigned seen=0; int st[17]; bool ok=true;
  for(int d=1;d<m;d++){int u=L[d],v=u+d; bool rem=false; for(int i=0;i<ns;i++) if(S[i]==u||S[i]==v) rem=true;
    if(rem){ if(nl) nl[d]=0; continue;}
    int cu=0,cv=0; for(int i=0;i<ns;i++){ if(S[i]<u)cu++; if(S[i]<v)cv++; }
    int l=(v-cv)-(u-cu); if(nl) nl[d]=l; if(l<1||l>=mm||(seen>>l&1)){ok=false; if(!nl) return false; continue;} seen|=1u<<l; st[l]=u-cu;}
  if(!ok) return false; u64 k=0; for(int i=1;i<mm;i++) k|=(u64)st[i]<<(4*(i-1)); key=k; return true;}
// canonical tree string (AHU from centre)
string enc(int r,int p,const vector<vector<int>>&A){vector<string> c; for(int y:A[r]) if(y!=p) c.push_back(enc(y,r,A)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")";}
string canon(const int*L,int m){
  vector<vector<int>> A(m); for(int d=1;d<m;d++){A[L[d]].push_back(L[d]+d);A[L[d]+d].push_back(L[d]);}
  vector<int> deg(m); vector<int> q; for(int i=0;i<m;i++){deg[i]=A[i].size(); if(deg[i]<=1) q.push_back(i);} int rem=m; vector<int> cur=q;
  vector<char> gone(m,0);
  while(rem>2){ vector<int> nx; for(int x:cur){gone[x]=1;rem--; for(int y:A[x]) if(!gone[y]&&--deg[y]==1) nx.push_back(y);} cur=nx; }
  vector<int> cs; for(int i=0;i<m;i++) if(!gone[i]) cs.push_back(i);
  string best; for(int c:cs){string s=enc(c,-1,A); if(best.empty()||s<best) best=s;} return best;}
map<string,int> tmap[17];


struct Cand{const char*name; long test[3],fail[3]; int smallest[3]; string ex[3];};
vector<Cand> C;
map<string,long> hist[3]; long runok=0; string lword; // class-specific histograms
string linestr(const int*L,int m){string s; for(int d=1;d<m;d++){s+=to_string(L[d]); if(d<m-1)s+=",";} return s;}
void analyse(int n){
  long N=keys[n].size(); int L[17];
  for(long i=0;i<N;i++){
    dec(keys[n][i],n,L);
    int deg[17]={0},par[17],plen[17]; for(int d=1;d<n;d++){deg[L[d]]++;deg[L[d]+d]++;}
    for(int d=1;d<n;d++){par[L[d]]=L[d]+d;plen[L[d]]=d;par[L[d]+d]=L[d];plen[L[d]+d]=d;}
    int lv[17],nlv=0; for(int x=0;x<n;x++) if(deg[x]==1) lv[nlv++]=x;
    int cover[17]={0}; for(int d=1;d<n;d++) for(int x=L[d]+1;x<L[d]+d;x++) cover[x]++;
    for(int a=0;a<nlv;a++) for(int b=a+1;b<nlv;b++){
      int S[2]={lv[a],lv[b]}; u64 kP;
      if(!closeit(L,n,S,2,kP)) continue;
      int xs,xl; if(plen[lv[a]]<plen[lv[b]]){xs=lv[a];xl=lv[b];}else{xs=lv[b];xl=lv[a];}
      int d1=plen[xs],d2=plen[xl];
      // intermediates
      int S1[1]={xl}; int nlA[17]; u64 kk; bool gQs_keep_short=closeit(L,n,S1,1,kk,nlA); // remove long, keep short
      int S2[1]={xs}; int nlB[17]; bool gQs_keep_long=closeit(L,n,S2,1,kk,nlB);
      bool ess=!gQs_keep_short && !gQs_keep_long;
      long ip=idx(n-2,kP); bool chain=LDred[n-2][ip];
      bool stuck=Stk[n][i];
      int cls[3]={1,ess,ess&&chain}; // 0 all, 1 essential, 2 essential on a chain
      // features
      int g1=min(xs,xl), g2=max(xs,xl)-1;
      string w; int B=0,n1=0,n2=0; for(int v=d1+1;v<d2;v++){int u=L[v],e=u+v; int k=(u<xs&&xs<e)+(u<xl&&xl<e); w+=char('0'+k);} 
      { int j=0; while(j<(int)w.size()){ if(w[j]=='1'){ int u=L[d1+1+j]; if(u<xs&&xs<u+d1+1+j) n1++; else n2++; j++;} else {B++; j+=2;} } }
      int e1=cover[xs]+d1-(n-1), e2=cover[xl]+d2-(n-1);
      int I=(L[d2]<xs&&xs<L[d2]+d2), J=(L[d1]<xl&&xl<L[d1]+d1);
      auto defect=[&](int*nl,int skip){int cnt[20]={0}; int out=0; for(int d=1;d<n;d++){ if(d==skip) continue; int l=nl[d]; if(l<1||l>n-2) out++; else cnt[l]++;} int miss=0,dup=0; for(int l=1;l<=n-2;l++){ if(!cnt[l]) miss++; if(cnt[l]>1) dup+=cnt[l]-1;} return make_tuple(miss,dup,out);};
      auto [mA,dA,oA]=defect(nlA,d2); auto [mB,dB,oB]=defect(nlB,d1);
      bool oneA=(mA==1&&dA==1&&oA==0), oneB=(mB==1&&dB==1&&oB==0);
      // run formula: string A = J, then middle (s->0, l->1, 02->01); deltaA = runs of 1.  string B = middle (s->1,l->0,02->01), then I; deltaB = runs of 0.
      { string sa,sb; sa+=char('0'+J); int j=0; string lw; while(j<(int)w.size()){ if(w[j]=='1'){int v=d1+1+j,u=L[v]; bool ovs=(u<xs&&xs<u+v); lw+= ovs?'s':'l'; sa+= ovs?'0':'1'; sb+= ovs?'1':'0'; j++;} else {lw+='B'; sa+="01"; sb+="01"; j+=2;} }
        sb+=char('0'+I);
        auto runs=[](const string&s,char c){int r=0; for(size_t q=0;q<s.size();q++) if(s[q]==c&&(q==0||s[q-1]!=c)) r++; return r;};
        if(runs(sa,'1')!=dA || runs(sb,'0')!=dB){ static int warned=0; if(warned++<5) fprintf(stderr,"RUN FORMULA MISMATCH n=%d %s sa=%s dA=%d sb=%s dB=%d\n",n,linestr(L,n).c_str(),sa.c_str(),dA,sb.c_str(),dB);} else runok++;
        lword=string(J?"J":"j")+lw+(I?"I":"i");
      }
      int as=L[d1], al=L[d2];
      bool nested=(al<=as && as+d1<=al+d2) || (as<=al && al+d2<=as+d1);
      bool disjoint= (as+d1<=al) || (al+d2<=as);
      int ps=par[xs], pl=par[xl];
      bool preds[]={
        d2==d1+1, g2-g1<=1, g1==g2, nested, w=="02", B==1, B>=1, e1==-1&&e2==1, oneA||oneB, oneA, oneB, ps==pl, (B+n2)>=1,
        (xs<xl), // short leaf left of long leaf
        abs(xs-xl)<=d1, // short bracket reaches the long leaf's slot
        min(mA,mB)<=1 && (oA==0||oB==0),
      };
      static const char* names[]={"K1 new cells in adjacent rows (d2=d1+1)","K2 gaps adjacent or equal (g2-g1<=1)","K2e gaps equal","K3 leaf brackets nested","K4 word is exactly 02","K4b exactly one 02 block","K4c at least one 02 block","K5 charges (-1,+1)","K6 an intermediate has one defect (one doubled, one missing)","K6a intermediate keeping the short leaf has one defect","K6b intermediate keeping the long leaf has one defect","K7 both leaves on one parent","K8 t>=1","K9 short leaf left of long leaf","K10 |x1-x2|<=d1","K11 some intermediate has at most one missing length and no out-of-range length"};
      int NP=sizeof(preds)/sizeof(bool);
      if(C.empty()){C.resize(NP); for(int c=0;c<NP;c++){C[c].name=names[c]; for(int z=0;z<3;z++){C[c].test[z]=C[c].fail[z]=0;C[c].smallest[z]=0;}}}
      for(int z=0;z<3;z++) if(cls[z]){
        for(int c=0;c<NP;c++){C[c].test[z]++; if(!preds[c]){C[c].fail[z]++; if(!C[c].smallest[z]){C[c].smallest[z]=n; C[c].ex[z]="after-line "+linestr(L,n)+" leaves at slots "+to_string(xs)+","+to_string(xl);}}}
        hist[z]["drow "+to_string(d2-d1)]++; hist[z]["dgap "+to_string(g2-g1)]++; hist[z]["word "+w]++; hist[z]["charge "+to_string(e1)+","+to_string(e2)]++;
        hist[z]["B "+to_string(B)+" n1 "+to_string(n1)+" n2 "+to_string(n2)+" I "+to_string(I)+" J "+to_string(J)]++;
        hist[z]["defA(keep short) miss "+to_string(mA)+" dup "+to_string(dA)+" out "+to_string(oA)]++;
        hist[z]["defB(keep long) miss "+to_string(mB)+" dup "+to_string(dB)+" out "+to_string(oB)]++;
        hist[z][string("rel ")+(nested?"nested":disjoint?"disjoint":"crossing")]++;
        hist[z]["lword "+lword]++; hist[z]["deltas "+to_string(dA)+","+to_string(dB)]++;
        hist[z][string("stuck ")+(stuck?"1":"0")]++;
        hist[z][string("treeNotL ")+(treeL[n][tid[n][i]]?"0":"1")]++;
      }
    }
  }
}

// baseline H2g for the plain L+D class: for every tree T on m dots and every vertex orbit v, is there an L+D-reachable
// graceful line of T with a graceful single-leaf insert on v?
void h2base(int m){
  set<string> all, ok; long N=keys[m].size(); int L[17];
  for(long i=0;i<N;i++){ dec(keys[m][i],m,L); vector<vector<int>> A(m); for(int d=1;d<m;d++){A[L[d]].push_back(L[d]+d);A[L[d]+d].push_back(L[d]);}
    string tc=canon(L,m); vector<string> o(m); for(int v=0;v<m;v++){o[v]=tc+"|"+enc(v,-1,A); all.insert(o[v]);}
    if(!LDred[m][i]) continue;
    for(int g=0;g<=m;g++){ int cnt[20]={0}; bool bad=false; for(int d=1;d<m;d++){int a=L[d],b=a+d; a+=(a>=g); b+=(b>=g); if(cnt[b-a]++) {bad=true;break;}} if(bad) continue;
      int miss=0; for(int l=1;l<=m;l++) if(!cnt[l]) miss=l; for(int v=0;v<m;v++){ int vv=v+(v>=g); if(abs(vv-g)==miss) ok.insert(o[v]); } } }
  printf("baseline H2g (L+D-reachable graceful lines, single insert on v): m=%d orbits=%zu ok=%zu",m,all.size(),ok.size());
  for(auto&x:all) if(!ok.count(x)){ printf(" first failure %s",x.c_str()); break;} printf("\n"); fflush(stdout); }

int main(int argc,char**argv){
  NM=atoi(argv[1]); int EX=argc>2?atoi(argv[2]):0;
  for(int m=2;m<=NM;m++){
    int p[17],L[17]; for(int i=0;i<m;i++)p[i]=i; enumr(m,m-1,p,L,keys[m]); sort(keys[m].begin(),keys[m].end());
    long N=keys[m].size(); Lred[m].assign(N,0); LDred[m].assign(N,0); LD1[m].assign(N,0); LD11[m].assign(N,0); Stk[m].assign(N,1); tid[m].assign(N,0);
    for(long i=0;i<N;i++){
      dec(keys[m][i],m,L); string cs=canon(L,m); auto it=tmap[m].find(cs); int t; if(it==tmap[m].end()){t=tmap[m].size(); tmap[m][cs]=t;} else t=it->second; tid[m][i]=t;
      if(m==2){Lred[m][i]=LDred[m][i]=LD1[m][i]=LD11[m][i]=1; Stk[m][i]=0; continue;}
      int deg[17]={0}; for(int d=1;d<m;d++){deg[L[d]]++;deg[L[d]+d]++;}
      int lv[17],nlv=0; for(int x=0;x<m;x++) if(deg[x]==1) lv[nlv++]=x;
      for(int a=0;a<nlv;a++){int S[1]={lv[a]}; u64 k; if(closeit(L,m,S,1,k)){Stk[m][i]=0; long j=idx(m-1,k); if(Lred[m-1][j]) Lred[m][i]=1; if(LDred[m-1][j]) LDred[m][i]=1; if(LD1[m-1][j]) LD1[m][i]=1; if(LD11[m-1][j]) LD11[m][i]=1;}}
      if(m>=4 && !(LD1[m][i]&&LD11[m][i])) for(int a=0;a<nlv;a++) for(int b=a+1;b<nlv;b++){int S[2]={lv[a],lv[b]}; u64 k; if(closeit(L,m,S,2,k)){ long j=idx(m-2,k); if(!LD1[m-2][j]&&!LD11[m-2][j]) continue;
          int dl[2]; for(int q=0;q<2;q++){ int S1[1]={S[q]}; int nl[17]; u64 kk; closeit(L,m,S1,1,kk,nl); int cnt[20]={0}; for(int d=1;d<m;d++){ if(nl[d]>=1&&nl[d]<=m-2) cnt[nl[d]]++; } int miss=0; for(int l=1;l<=m-2;l++) if(!cnt[l]) miss++; dl[q]=miss; }
          if(LD1[m-2][j] && min(dl[0],dl[1])<=1) LD1[m][i]=1; if(LD11[m-2][j] && max(dl[0],dl[1])<=1) LD11[m][i]=1; }}
      if(!LDred[m][i] && m>=4) for(int a=0;a<nlv;a++) for(int b=a+1;b<nlv;b++){int S[2]={lv[a],lv[b]}; u64 k; if(closeit(L,m,S,2,k)){ if(LDred[m-2][idx(m-2,k)]) {LDred[m][i]=1; goto dn;}}}
      dn:;
    }
    treeL[m].assign(tmap[m].size(),0); treeLD[m]=treeLD1[m]=treeLD11[m]=treeL[m]; for(long i=0;i<N;i++){ int t=tid[m][i]; if(Lred[m][i]) treeL[m][t]=1; if(LDred[m][i]) treeLD[m][t]=1; if(LD1[m][i]) treeLD1[m][t]=1; if(LD11[m][i]) treeLD11[m][t]=1;}
    long nl=0,nld=0,ns=0; for(long i=0;i<N;i++){nl+=Lred[m][i];nld+=LDred[m][i];ns+=Stk[m][i];}
    int tl=0,t2=0,t3=0,t4=0; for(size_t t=0;t<treeL[m].size();t++){tl+=treeL[m][t];t2+=treeLD[m][t];t3+=treeLD1[m][t];t4+=treeLD11[m][t];}
    long c1=0,c11=0; for(long i=0;i<N;i++){c1+=LD1[m][i];c11+=LD11[m][i];}
    fprintf(stderr,"   trees buildable: L %d, L+D %d, L+D(min delta<=1) %d, L+D(both deltas<=1) %d; lines LD1 %ld LD11 %ld\n",tl,t2,t3,t4,c1,c11);

    if(m>=4 && EX>=0) analyse(m);
    if(getenv("H2") && m<=atoi(getenv("H2"))) h2base(m);
    fprintf(stderr,"m=%d lines=%ld trees=%zu Lred=%ld LDred=%ld stuck=%ld treesLbuildable=%d\n",m,N,tmap[m].size(),nl,nld,ns,tl);
  }
  fprintf(stderr,"run formula agreed on %ld (move,class) records\n",runok);
  const char*cn[3]={"all D moves","essential (no L intermediate)","essential, before-line on a chain"};
  for(int z=0;z<3;z++){ printf("== class: %s ==\n",cn[z]);
    for(auto&c:C) printf("%-80s tested %ld failed %ld %s %s\n",c.name,c.test[z],c.fail[z],c.fail[z]?("smallest n="+to_string(c.smallest[z])).c_str():"SURVIVES",c.fail[z]?c.ex[z].c_str():"");
    if(EX){ for(auto&h:hist[z]) printf("   %-60s %ld\n",h.first.c_str(),h.second);} }
  return 0;
}
