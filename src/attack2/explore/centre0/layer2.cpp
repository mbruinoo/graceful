// layer2 J B [maxsol]: "layered" centre-at-0 placements of S(J,2,M), M >= B, mids = top J labels.
// Slot e_k = J+k (k=1..J) is the natural first cell of hub k, whose length class is d_k (a permutation of 1..J);
// hub h_k = e_k - d_k; mid of hub k = JM+J+k (mid-hub length JM+d_k). Natural leaves: cells e_k + J t, t >= B.
// The low part (cells 1..BJ+J minus hubs; lengths 1..BJ, B per hub) is solved by exact cover.
// Prints the low part: for each hub k: h_k, d_k and its B low leaves (cell:length).
#include <bits/stdc++.h>
using namespace std;
int J,B; long long maxsol=5, nsol=0;
vector<int> d,h,cnt,cellOwner; vector<char> isHub,usedD;
vector<vector<pair<int,int>>> low;
int C;
bool cover(int L){
    if(L==0){ nsol++; if(nsol<=maxsol){ printf("SOL");
            for(int k=0;k<J;k++){ printf(" [h=%d d=%d:",h[k],d[k]); for(auto&p:low[k]) printf(" %d", p.first); printf("]"); } printf("\n"); }
        return nsol>=maxsol; }
    for(int k=0;k<J;k++) if(cnt[k]<B) for(int s=-1;s<=1;s+=2){ int x=h[k]+s*L; if(x<1||x>C||isHub[x]||cellOwner[x]>=0) continue;
        cellOwner[x]=k; cnt[k]++; low[k].push_back({x,L}); bool st=cover(L-1); low[k].pop_back(); cnt[k]--; cellOwner[x]=-1; if(st) return true; }
    return false;
}
bool choose(int k){
    if(k==J){ return cover(B*J); }
    for(int dv=1;dv<=J;dv++) if(!usedD[dv]){ int hv=J+k+1-dv; if(isHub[hv]) continue;
        usedD[dv]=1; isHub[hv]=1; d[k]=dv; h[k]=hv; if(choose(k+1)) return true; usedD[dv]=0; isHub[hv]=0; }
    return false;
}
int main(int argc,char**argv){ J=atoi(argv[1]); B=atoi(argv[2]); if(argc>3) maxsol=atoll(argv[3]); C=B*J+J;
    d.assign(J,0); h.assign(J,0); cnt.assign(J,0); cellOwner.assign(C+1,-1); isHub.assign(C+1,0); usedD.assign(J+1,0); low.assign(J,{});
    choose(0); printf("J=%d B=%d solutions(counted up to cap)=%lld\n",J,B,nsol); }
