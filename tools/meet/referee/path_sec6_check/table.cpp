// Section 6 of path_mean_B, checked on the two strands alone.
// Places 0..a-1 are one strand, a..a+b-1 the other.  m = a+b-2 named nodes: a forest on them, each node
// plain, U, V, x', y' or x'=y'.  Every arrangement of every such typed forest is listed.
// usage: table a b rule3 spoil   (rule3: how a 3-strand with R in the middle is read; spoil: case to damage)
#include <bits/stdc++.h>
using namespace std;
enum {PL, UU, VV, XQ, YQ, ZQ};
int a, b, m, L, rule3, spoil;
bool E[8][8]; int T[8]; bool oneedge;
struct Arr { int p, r; array<int,8> c; };   // c[place] = node, -1 on p and r
long key(const Arr& A){ long k=0; for(int i=0;i<L;i++) k = k*8 + (A.c[i]+1); return k; }
int lo(int pl){ return pl<a?0:a; }  int hi(int pl){ return pl<a?a-1:L-1; }
bool fine(const Arr& A){ for(int i=0;i+1<L;i++){ if(i==a-1) continue; int x=A.c[i], y=A.c[i+1]; if(x>=0&&y>=0&&E[x][y]) return false; } return true; }
int beside(const Arr& A,int pl){ int s=0; if(pl>lo(pl)) s|=1<<A.c[pl-1]; if(pl<hi(pl)) s|=1<<A.c[pl+1]; return s; }
int umask, vmask, xmask, ymask;
int cls(int nb){ return (nb&umask?1:0)|(nb&vmask?2:0); }   // 3 full, 0 none, 1 onlyU, 2 onlyV
int fval(const Arr& A){ int c=cls(beside(A,A.p)), d=cls(beside(A,A.r)); if((c==3&&d==0)||(c==0&&d==3)) return -1; if((c==1&&d==2)||(c==2&&d==1)) return 1; return 0; }
int weight(const Arr& A){ if(oneedge) return 2; int n1=beside(A,A.p), n2=beside(A,A.r); return (!(n1&xmask) && !(n2&ymask)) + (!(n2&xmask) && !(n1&ymask)); }
map<string,long> fails; long nloss=0, nforest=0, nedge=0, nminus=0, casecount[20]; double worst=1e9;
void fail(const string& s){ fails[s]++; }
const char* NAME[14]={"E3.1","E3.2","E4.1","E4.2","E4.3","E4.4","E4.5","I3.1","I3.2","I4.1","I4.2","I4.3","I4.4",""};
// new plus: strand of P, strand of R (letters P and R are the places)
const char* NP[13]={"uPse","vPsf","uPse","vPse","vPsf","uPsf","ePvt","Pueg","Pugf","Pueg","Puet","Pugf","ePvf"};
const char* NR[13]={"Rvf","Rue","Rvtf","Rutf","Rute","Rvte","Rusf","Rvf","Rve","Rvft","Rvgf","Rvet","Rugt"};
void run(){
    vector<int> nodes(m); vector<Arr> all; 
    long splus=0, sminus=0;
    unordered_map<long,int> reached; unordered_map<long,double> load; unordered_map<long,Arr> loaded;
    for(int p=0;p<a;p++) for(int r=a;r<L;r++){
        for(int i=0;i<m;i++) nodes[i]=i;
        do{
            Arr A; A.p=p; A.r=r; A.c.fill(-1); int k=0; for(int i=0;i<L;i++) if(i!=p&&i!=r) A.c[i]=nodes[k++];
            if(!fine(A)) continue;
            int f=fval(A); if(!f) continue;
            int w=weight(A);
            if(f>0){ splus+=w; continue; }
            sminus+=w; nminus++;
            int F=A.p, O=A.r; if(cls(beside(A,F))!=3) swap(F,O);
            int v=0, npairs=0;
            bool Oend = (O==lo(O)||O==hi(O)), Fend=(F==lo(F)||F==hi(F));
            if(Fend) fail("full place at an end");
            for(int dx: {-1,1}) for(int dy: {-1,1}){
                vector<int> X, Y; for(int i=F+dx;i>=lo(F)&&i<=hi(F);i+=dx) X.push_back(i); for(int i=O+dy;i>=lo(O)&&i<=hi(O);i+=dy) Y.push_back(i);
                if(X.empty()||Y.empty()) continue; npairs++;
                if(E[A.c[X.back()]][A.c[Y.back()]]) continue;
                v++;
                vector<int> row; for(int i:X) row.push_back(A.c[i]); for(int i=Y.size()-1;i>=0;i--) row.push_back(A.c[Y[i]]);
                reverse(row.begin(),row.end());
                Arr B=A; int t=0; for(int i:X) B.c[i]=row[t++]; for(int i=Y.size()-1;i>=0;i--) B.c[Y[i]]=row[t++];
                if(!fine(B)) fail("step: not fine"); if(fval(B)!=1) fail("step: not a plus"); if(weight(B)<w) fail("step: weight drops");
                int cnt=++reached[key(B)]; if(cnt>((Oend)?1:2)) fail("step: reached too often");
            }
            double loss = 0;
            if(Oend && v==0) loss=w; if(!Oend && v==1) loss=0.5*w;
            if(!Oend && v==0) fail("R inside with v=0");
            if(loss==0) continue;
            nloss++;
            int la = hi(F)-lo(F)+1, lb=hi(O)-lo(O)+1;
            if(la!=4){ fail("loss with P on a strand of 3"); continue; }
            // strand of P read as u P v e
            int dirF = (F-lo(F)==1)?1:-1;       // direction of reading
            int startF = dirF==1?lo(F):hi(F);
            int u=A.c[startF], vv=A.c[startF+2*dirF], e=A.c[startF+3*dirF];
            int s=-1,t=-1,f_=-1,g=-1, dirO, startO, id=-1;
            if(Oend){
                dirO = (O==lo(O))?1:-1; startO=O;
                s=A.c[startO+dirO]; if(lb==3) f_=A.c[startO+2*dirO]; else { t=A.c[startO+2*dirO]; f_=A.c[startO+3*dirO]; }
                if(!(E[f_][u]&&E[f_][e])) { fail("(3) fails, R at end"); continue; }
                if(lb==3) id = E[s][e]?1:0;
                else { if(!E[s][e]) id = E[vv][t]?3:2; else if(E[t][e]) id=6; else if(E[t][u]) id=5; else id=4; }
            } else {
                int g1,g2;
                if(lb==4){ dirO=(O-lo(O)==1)?1:-1; startO=dirO==1?lo(O):hi(O); g1=A.c[startO]; t=A.c[startO+2*dirO]; g2=A.c[startO+3*dirO]; }
                else { g1=A.c[O-1]; g2=A.c[O+1];
                       bool first = E[g1][u]&&E[g1][e];
                       dirO = rule3==0 ? 1 : (first?1:-1); startO = dirO==1?lo(O):hi(O); }
                bool b1=E[g1][u]&&E[g1][e], b2=E[g2][u]&&E[g2][e];
                if(b1==b2){ fail("f not unique"); continue; }
                f_=b1?g1:g2; g=b1?g2:g1;
                if(!(E[g][u]^E[g][e])) { fail("g joined to not exactly one"); continue; }
                bool gu=E[g][u];
                if(lb==3) id = gu?7:8;
                else { if(gu) id = E[t][f_]?10:9; else id = E[t][e]?12:11; }
            }
            casecount[id]++;
            auto node=[&](char ch){ switch(ch){case 'u':return u; case 'v':return vv; case 'e':return e; case 's':return s; case 't':return t; case 'f':return f_; case 'g':return g;} return -1; };
            string np=NP[id], nr=NR[id];
            if(spoil==id){ // damage: exchange two letters of the strand of R (the last two; for I4.2 and I4.4 those are interchangeable, so the middle two)
                if(id==10||id==12) swap(nr[1],nr[2]); else swap(nr[nr.size()-1], nr[nr.size()-2]); }
            Arr B; B.c.fill(-1);
            for(int i=0;i<la;i++){ int pl=startF+i*dirF; if(np[i]=='P') B.p=pl; else B.c[pl]=node(np[i]); }
            for(int i=0;i<lb;i++){ int pl=startO+i*dirO; if(nr[i]=='R') B.r=pl; else B.c[pl]=node(nr[i]); }
            if(B.p>B.r) swap(B.p,B.r);
            string C=NAME[id];
            unsigned seen=0; for(int i=0;i<L;i++) if(i!=B.p&&i!=B.r){ if(B.c[i]<0) {fail(C+": hole"); } else seen|=1u<<B.c[i]; }
            if(seen!=(1u<<m)-1){ fail(C+": not a rearrangement"); continue; }
            if(!fine(B)) fail(C+": not fine");
            if(fval(B)!=1) fail(C+": not a plus");
            if(Oend && weight(B)<w) fail(C+": weight below w");
            if(!Oend && weight(B)!=2) fail(C+": weight not 2");
            load[key(B)]+=loss; loaded[key(B)]=B;
        } while(next_permutation(nodes.begin(),nodes.end()));
    }
    for(auto& kv: load){ Arr& B=loaded[kv.first]; if(reached.count(kv.first)) fail("new plus is reached by the step"); if(kv.second > weight(B)+1e-9) fail("new plus used too often"); }
    if(splus<sminus) fail("two-strand inequality");
    if(sminus) worst=min(worst,(double)splus/sminus);
}
int main(int argc,char**argv){
    a=atoi(argv[1]); b=atoi(argv[2]); rule3=atoi(argv[3]); spoil=atoi(argv[4]); m=a+b-2; L=a+b;
    // forests on m nodes up to isomorphism
    vector<pair<int,int>> pr; for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) pr.push_back({i,j});
    vector<int> perm(m); iota(perm.begin(),perm.end(),0); vector<vector<int>> P; do P.push_back(perm); while(next_permutation(perm.begin(),perm.end()));
    set<long> seenF;
    for(long mask=0; mask < (1L<<pr.size()); mask++){
        if(__builtin_popcountl(mask)>=m) continue;
        int par[8]; iota(par,par+8,0); function<int(int)> fd=[&](int x){return par[x]==x?x:par[x]=fd(par[x]);};
        bool ok=true; for(size_t k=0;k<pr.size();k++) if(mask>>k&1){ int x=fd(pr[k].first), y=fd(pr[k].second); if(x==y){ok=false;break;} par[x]=y; }
        if(!ok) continue;
        if(seenF.count(mask)) continue;
        memset(E,0,sizeof E); for(size_t k=0;k<pr.size();k++) if(mask>>k&1) E[pr[k].first][pr[k].second]=E[pr[k].second][pr[k].first]=1;
        vector<vector<int>> aut;
        for(auto& q:P){ long im=0; for(size_t k=0;k<pr.size();k++) if(E[q[pr[k].first]][q[pr[k].second]]) im|=1L<<k; seenF.insert(im); if(im==mask) aut.push_back(q); }
        int comp[8]; for(int i=0;i<m;i++) comp[i]=fd(i);
        long tot=1; for(int i=0;i<m;i++) tot*=6;
        for(long code=0; code<tot; code++){
            long c=code; int nU=0,nV=0,nx=0,ny=0; for(int i=0;i<m;i++){T[i]=c%6; c/=6; nU+=T[i]==UU; nV+=T[i]==VV; nx+=T[i]==XQ||T[i]==ZQ; ny+=T[i]==YQ||T[i]==ZQ;}
            if(!nU||!nV||nx>1||ny>1) continue;
            bool good=true;
            for(int i=0;i<m&&good;i++) if(T[i]==UU||T[i]==VV) for(int j=0;j<m;j++) if(j!=i && comp[j]==comp[i] && T[j]!=PL){good=false;break;}
            if(!good) continue;
            // one representative under automorphisms
            for(auto& q:aut){ long d=0; for(int i=m-1;i>=0;i--) d=d*6+T[q[i]]; if(d<code){good=false;break;} }
            if(!good) continue;
            umask=vmask=xmask=ymask=0; for(int i=0;i<m;i++){ if(T[i]==UU)umask|=1<<i; if(T[i]==VV)vmask|=1<<i; if(T[i]==XQ||T[i]==ZQ)xmask|=1<<i; if(T[i]==YQ||T[i]==ZQ)ymask|=1<<i; }
            oneedge=false; nforest++; run();
            if(!nx && !ny){ oneedge=true; nedge++; run(); }
        }
    }
    printf("strands (%d,%d) rule3=%d spoil=%d: typed forests %ld (and %ld of them again with Q one edge), minus arrangements %ld, losing %ld, least plus/minus %.4f\n  cases:",a,b,rule3,spoil,nforest,nedge,nminus,nloss,worst);
    for(int i=0;i<13;i++) if(casecount[i]) printf(" %s=%ld",NAME[i],casecount[i]);
    printf("\n  failures:"); if(fails.empty()) printf(" none"); for(auto& f:fails) printf(" [%s] %ld;",f.first.c_str(),f.second); printf("\n");
}
