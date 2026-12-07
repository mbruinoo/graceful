// Referee AV: independent check of cutrule/REPORT.md statements from the definition.
// Enumerates every graceful labelling with m edges (one bracket {x,x+L} per length L, acyclic),
// i.e. every graceful labelling of every tree on m+1 vertices.
#include <bits/stdc++.h>
using namespace std;
int m; vector<pair<int,int>> E; // E[L] = (x, x+L)
long long cnt[64];
#define C(name) cnt[name]
enum {LAB, TRI, WORKS, P_PRED, P_OK, P_FAIL, CONV_FAIL, C_PRED, C_OK, C_FAIL, C_LOW, C_LOWFAIL,
      WM_FAIL, VALID_MISMATCH, RES_FAIL, SUM_FAIL, RED_SOL, RED_PAIRFAIL, RED_FORCEFAIL, RED_SETFAIL, K1K2_MISMATCH, NCELLS};
// global state for brute force
int up, W, P, maxL; vector<char> usedL; vector<char> usedC; bool findall; 
vector<pair<int,int>> legs; // (near, far)
long long sols; function<void()> onsol;
bool lenFree(int L){ return L>=1 && L<=maxL && !usedL[L]; }
void bt(){
  int c=-1; for(int i=P;i<P+W;i++) if(!usedC[i-P]){c=i;break;}
  if(c<0){ sols++; if(onsol) onsol(); return; }
  if(!findall && sols) return;
  usedC[c-P]=1;
  for(int o=c+1;o<P+W;o++) if(!usedC[o-P]){
    usedC[o-P]=1;
    for(int side=0;side<2;side++){
      int a= side?o:c, b= side?c:o; // a near
      int L1=abs(up-a), L2=abs(a-b);
      if(L1==L2||!lenFree(L1)||!lenFree(L2)) continue;
      usedL[L1]=usedL[L2]=1; legs.push_back({a,b});
      bt();
      legs.pop_back(); usedL[L1]=usedL[L2]=0;
      if(!findall && sols) break;
    }
    usedC[o-P]=0;
    if(!findall && sols) break;
  }
  usedC[c-P]=0;
}
// set up stretched old lengths; return false if stretch invalid (collision)
bool setup(int p,int w,int ulab){
  P=p;W=w;maxL=m+w; usedL.assign(maxL+1,0); usedC.assign(w,0);
  for(int L=1;L<=m;L++){int x=E[L].first,y=E[L].second; int nx=x>=p?x+w:x, ny=y>=p?y+w:y; int nl=ny-nx; if(usedL[nl]) return false; usedL[nl]=1;}
  up = ulab>=p? ulab+w: ulab; return true;
}
int main(int argc,char**argv){
  int M=atoi(argv[1]), K=atoi(argv[2]);
  long long tot[64]={0};
  for(m=1;m<=M;m++){
    memset(cnt,0,sizeof cnt);
    E.assign(m+1,{0,0});
    // enumerate
    vector<int> par(m+1);
    function<int(int)> fnd=[&](int x){return par[x]==x?x:par[x]=fnd(par[x]);};
    function<void(int,vector<int>)> rec=[&](int L, vector<int> pr){
      if(L==0){
        C(LAB)++;
        for(int p=1;p<=m;p++){
          vector<int> cr(m+1); for(int L=1;L<=m;L++) cr[L]= (E[L].first<p && p<=E[L].second);
          // parity cut?
          bool par1=true; for(int L=1;L<=m;L+=2) if(!cr[L]) par1=false;
          int e2=-1; for(int L=2;L<=m;L+=2) if(cr[L]){e2=L;break;}
          if(e2<0) e2 = (m+1)%2==0? m+1 : m+2;
          for(int L=2;L<=m;L+=2) if(cr[L]!=(L>=e2)) par1=false;
          // clean?
          int t=0; while(t<m && !cr[t+1]) t++; bool clean=true; for(int L=t+1;L<=m;L++) if(!cr[L]) clean=false;
          for(int ul=0;ul<=m;ul++){
            int d = ul<p? p-ul : ul-p+1;
            bool w12[3]={0,0,0};
            for(int k=1;k<=K;k++){
              int w=2*k; C(TRI)++;
              // validity criterion
              bool closed=true; for(int L=1;L<=m;L++) if(cr[L] && L+w<=m && !cr[L+w]) closed=false;
              bool valid=setup(p,w,ul);
              if(valid!=closed) C(VALID_MISMATCH)++;
              bool works=false;
              vector<vector<pair<int,int>>> allsol;
              if(valid){
                // R residue system
                vector<int> R; for(int L=1;L<=m+w;L++) if(!usedL[L]) R.push_back(L);
                set<int> res; for(int r:R) res.insert(r%w);
                if((int)R.size()!=w || (int)res.size()!=w) C(RES_FAIL)++;
                bool wantall = (ul==0 && w>m && k<=4);
                findall=wantall; sols=0; legs.clear();
                if(wantall) onsol=[&](){allsol.push_back(legs);}; else onsol=nullptr;
                bt(); works = sols>0;
                if(works && !wantall){ /* sum bound check on one solution: redo with capture */ }
              }
              if(works) C(WORKS)++;
              if(k<=2) w12[k]=works;
              bool predP = par1 && (d==e2-1||d==e2);
              if(predP){
                C(P_PRED)++;
                // build nested legs and verify from scratch
                setup(p,w,ul); bool ok=true;
                for(int i=0;i<k;i++){int c1=p+i,c2=p+w-1-i; int a= (abs(up-c1)%2==0)?c1:c2, b=a==c1?c2:c1;
                  int L1=abs(up-a),L2=abs(a-b); if(L1==L2||!lenFree(L1)||!lenFree(L2)){ok=false;break;} usedL[L1]=usedL[L2]=1;}
                if(ok){ for(int L=1;L<=m+w;L++) if(!usedL[L]) ok=false; }
                if(ok) C(P_OK)++; else C(P_FAIL)++;
              }
              if(k<=2 && works && !predP) C(CONV_FAIL)++;
              if(k<=2 && !works && predP) C(CONV_FAIL)++;
              if(clean && d==t+1 && k>=2*t+1){ C(C_PRED)++; if(works) C(C_OK)++; else C(C_FAIL)++; }
              if(clean && k<=2*t){ C(C_LOW)++; if(works) C(C_LOWFAIL)++; }
              if(w>m && works){ for(int L=1;L<=m;L++) if(!cr[L] && L>=d) {C(WM_FAIL)++;break;} }
              // reduction checks
              if(!allsol.empty()){
                bool redcut=true; for(int L=1;L<=m;L++) if(!cr[L] && L>=p) redcut=false;
                if(redcut){
                  set<int> A; for(int L=1;L<p;L++) if(cr[L]) A.insert(L);
                  for(auto&S:allsol){ C(RED_SOL)++;
                    bool pf=false, ff=false; multiset<int> sec, farres;
                    for(auto [a,b]:S){ sec.insert(abs(a-b)); farres.insert(b%w);
                      if(abs(a-b)!=b%w) pf=true;
                      if(b>=w && !A.count(b-w)) ff=true; // upper cell w+j far but j not in A
                      if(a>=w && A.count(a-w)) ff=true;  // upper cell near but j in A
                    }
                    if(pf) C(RED_PAIRFAIL)++; if(ff) C(RED_FORCEFAIL)++; if(sec!=farres) C(RED_SETFAIL)++;
                  }
                }
              }
            }
            if(K>=2 && w12[1]!=w12[2]) C(K1K2_MISMATCH)++;
          }
        }
        return;
      }
      for(int x=0;x+L<=m;x++){
        int a=fnd(x), b=fnd(x+L); if(a==b) continue;
        vector<int> save=par; par[a]=b; E[L]={x,x+L}; rec(L-1,{}); par=save;
      }
    };
    for(int i=0;i<=m;i++) par[i]=i;
    rec(m,{});
    const char* nm[]={"labellings","triples(g,p,u,k)","works","P_pred","P_ok","P_FAIL","CONVERSE_FAIL(k<=2)","C_pred","C_ok","C_FAIL","clean k<=2t cases","clean k<=2t WORKS(bad)",
      "w>m works but NC>=d (bad)","validity criterion mismatch","R not residue system","sumfail","reduction solutions","red: far pair diff != f mod w","red: forced near/far violated","red: set{sec}!={far mod w} (bad)","k1!=k2 at same (g,u,p)"};
    printf("m=%d:",m); for(int i=0;i<NCELLS-0 && i<21;i++) printf(" %s=%lld;",nm[i],cnt[i]); printf("\n"); fflush(stdout);
  }
}
