// c0res J M midlow hubhigh [nodecap] [nprint] [lo hi]: as c0ext, plus: every leaf length L with lo < L <= JM-hi
// must lie in its hub's residue class mod J (classes distinct). Defaults lo=hi=2J. : enumerate centre-at-0 growth placements of S(J,2,M) (mids >= m-midlow,
// hubs <= hubhigh) and keep those that are "periodic": for some cut T, inserting a band of J cells at T
// (labels >= T shift up by J; new cell c in [T,T+J) becomes a leaf of the hub owning old cell c) gives a valid
// placement of S(J,2,M+1), repeatedly (checked for 6 insertions). Prints survivors (distinct, with T).
#include <bits/stdc++.h>
using namespace std;
int J,M,m,midlow,hubhigh; long long nodes=0,cap=4000000000LL,nsol=0,nsurv=0;
vector<int> mid,hub,cls,clsUsed; int LO,HI; vector<vector<int>> leaves; vector<char> used;
bool valid(int Mx,const vector<int>&mi,const vector<int>&hu,const vector<vector<int>>&le){
    int mm=J*(Mx+2); vector<char> u(mm+1,0), ul(mm+1,0); u[0]=1;
    auto use=[&](int x){ if(x<0||x>mm||u[x]) return false; u[x]=1; return true; };
    auto len=[&](int L){ if(L<1||L>mm||ul[L]) return false; ul[L]=1; return true; };
    for(int j=0;j<J;j++){ if(!use(mi[j])||!use(hu[j])) return false; if((int)le[j].size()!=Mx) return false;
        int a=mi[j], b=abs(mi[j]-hu[j]); if(!(b<a)) return false; if(!len(a)||!len(b)) return false;
        for(int x:le[j]){ if(!use(x)) return false; int c=abs(x-hu[j]); if(!(c<b)) return false; if(!len(c)) return false; } }
    return true; }
bool extend(int T,int times,vector<int>&mi,vector<int>&hu,vector<vector<int>>&le,int Mx){
    for(int t=0;t<times;t++){
        vector<int> owner(J,-1);
        for(int j=0;j<J;j++) for(int x:le[j]) if(x>=T&&x<T+J) owner[x-T]=j;
        vector<int> cnt(J,0); for(int i=0;i<J;i++){ if(owner[i]<0) return false; cnt[owner[i]]++; }
        for(int j=0;j<J;j++) if(cnt[j]!=1) return false;
        auto sh=[&](int x){ return x>=T? x+J : x; };
        for(int j=0;j<J;j++){ mi[j]=sh(mi[j]); hu[j]=sh(hu[j]); for(int&x:le[j]) x=sh(x); }
        for(int i=0;i<J;i++) le[owner[i]].push_back(T+i);
        Mx++; if(!valid(Mx,mi,hu,le)) return false; }
    return true; }
set<string> seen; vector<pair<int,string>> out;
void report(){
    for(int T=1;T<=m;T++){ auto mi=mid,hu=hub; auto le=leaves; if(!extend(T,6,mi,hu,le,M)) continue;
        nsurv++;
        int irr=0; for(int j=0;j<J;j++){ vector<int> L; for(int x:le[j]) L.push_back(abs(x-hu[j])); sort(L.begin(),L.end()); map<int,int> g; for(size_t i=1;i<L.size();i++) g[L[i]-L[i-1]]++; int b=0; for(auto&p:g) b=max(b,p.second); irr+=(int)L.size()-1-b; }
        string s="irr="+to_string(irr)+" T="+to_string(T)+" |"; for(int j=0;j<J;j++){ auto l=leaves[j]; sort(l.begin(),l.end()); s+=" ("+to_string(mid[j])+","+to_string(hub[j])+";"; for(int x:l) s+=" "+to_string(x); s+=")"; }
        out.push_back({irr,s}); }
}
void rec(int L){
    if(++nodes>cap) return;
    if(L==0){ nsol++; report(); return; }
    int nm=0; while(nm<J && mid[nm]>=0) nm++;
    if(nm<J){ int x=L; if(!used[x] && x>=m-midlow){ mid[nm]=x; used[x]=1; rec(L-1); used[x]=0; mid[nm]=-1; } }
    for(int j=0;j<J;j++) if(mid[j]>=0 && hub[j]<0)
        for(int s=-1;s<=1;s+=2){ int x=mid[j]+s*L; if(x<1||x>m||used[x]||x>hubhigh) continue; hub[j]=x; used[x]=1; rec(L-1); used[x]=0; hub[j]=-1; }
    for(int j=0;j<J;j++) if(hub[j]>=0 && (int)leaves[j].size()<M)
        for(int s=-1;s<=1;s+=2){ int x=hub[j]+s*L; if(x<1||x>m||used[x]) continue;
            bool mid_=(L>LO && L<=J*M-HI); int r=L%J; bool setc=false;
            if(mid_){ if(cls[j]<0){ if(clsUsed[r]) continue; cls[j]=r; clsUsed[r]=1; setc=true; } else if(cls[j]!=r) continue; }
            leaves[j].push_back(x); used[x]=1; rec(L-1); used[x]=0; leaves[j].pop_back();
            if(setc){ cls[j]=-1; clsUsed[r]=0; } }
}
int main(int argc,char**argv){ J=atoi(argv[1]); M=atoi(argv[2]); midlow=atoi(argv[3]); hubhigh=atoi(argv[4]); if(argc>5) cap=atoll(argv[5]);
    LO=argc>7?atoi(argv[7]):2*J; HI=argc>8?atoi(argv[8]):2*J; cls.assign(J,-1); clsUsed.assign(J,0); m=J*(M+2); mid.assign(J,-1); hub.assign(J,-1); leaves.assign(J,{}); used.assign(m+1,0); used[0]=1;
    rec(m); sort(out.begin(),out.end()); int lim=argc>6?atoi(argv[6]):25; for(int i=0;i<(int)out.size()&&i<lim;i++) puts(out[i].second.c_str()); printf("J=%d M=%d solutions=%lld periodic(sol,T)=%lld nodes=%lld%s\n",J,M,nsol,nsurv,nodes,nodes>cap?" CAPPED":""); }
