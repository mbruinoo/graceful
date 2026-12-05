// c0search J M midlow hubhigh [maxprint] : centre-at-0 growth placements of S(J,2,M) (labels 0..m, m=J(M+2)).
// Restrictions: every mid >= m - midlow, every hub <= hubhigh. Complete DFS over lengths m..1.
// Prints solutions as: mids / hubs / leaf sets, sorted by mid descending; and a "regularity" score =
// number of leaves whose length is congruent mod J to the hub's most common leaf-length residue.
#include <bits/stdc++.h>
using namespace std;
int J,M,m,midlow,hubhigh; long long maxprint=20, nsol=0, nodes=0;
vector<int> mid,hub,nleaf; vector<vector<int>> leaves; vector<char> used;
int centre=0;
// vertices: centre placed at 0. stems j: mid[j] (-1 unplaced), hub[j], leaves.
// symmetry: unplaced mids are interchangeable -> place mids in order of j; hubs of unplaced... a stem with mid placed but hub not.
vector<tuple<int,vector<int>,vector<int>,vector<vector<int>>>> sols;
void rec(int L){
    nodes++;
    if(L==0){ nsol++; 
        int score=0; for(int j=0;j<J;j++){ map<int,int> c; for(int x:leaves[j]) c[abs(x-hub[j])%J]++; int b=0; for(auto&p:c) b=max(b,p.second); score+=b;}
        sols.push_back({score,mid,hub,leaves}); return; }
    // option 1: new mid from centre (only next unplaced stem index)
    int nm=0; while(nm<J && mid[nm]>=0) nm++;
    if(nm<J){ int x=L; if(x<=m && !used[x] && x>=m-midlow){ mid[nm]=x; used[x]=1; rec(L-1); used[x]=0; mid[nm]=-1; } }
    // option 2: hub from a placed mid
    for(int j=0;j<J;j++) if(mid[j]>=0 && hub[j]<0){
        for(int s=-1;s<=1;s+=2){ int x=mid[j]+s*L; if(x<1||x>m||used[x]||x>hubhigh) continue; hub[j]=x; used[x]=1; rec(L-1); used[x]=0; hub[j]=-1; }
    }
    // option 3: leaf from a placed hub (hubs with equal leaf count & ... no symmetry here)
    for(int j=0;j<J;j++) if(hub[j]>=0 && (int)leaves[j].size()<M){
        for(int s=-1;s<=1;s+=2){ int x=hub[j]+s*L; if(x<1||x>m||used[x]) continue; leaves[j].push_back(x); used[x]=1; rec(L-1); used[x]=0; leaves[j].pop_back(); }
    }
}
int main(int argc,char**argv){ J=atoi(argv[1]); M=atoi(argv[2]); midlow=atoi(argv[3]); hubhigh=atoi(argv[4]); if(argc>5) maxprint=atoll(argv[5]);
    m=J*(M+2); mid.assign(J,-1); hub.assign(J,-1); leaves.assign(J,{}); used.assign(m+1,0); used[0]=1;
    rec(m);
    sort(sols.begin(),sols.end(),[](auto&a,auto&b){return get<0>(a)>get<0>(b);});
    printf("J=%d M=%d m=%d solutions=%lld nodes=%lld\n",J,M,m,nsol,nodes);
    for(long long i=0;i<(long long)sols.size() && i<maxprint;i++){ auto&[sc,mi,hu,le]=sols[i];
        printf("score %d |",sc); for(int j=0;j<J;j++){ auto l=le[j]; sort(l.begin(),l.end()); printf(" (%d,%d;",mi[j],hu[j]); for(int x:l) printf(" %d",x); printf(")"); } printf("\n"); }
}
