// Referee A (helper) on INNER4 Lemmas 2 and 3: common part. Uses base.h of the earlier referee; nothing of src/catpos/inner4.
// A side of the word is given OUTWARD from v. Steps at even distance from v's step are on v's step's side; R = side of v (leaf: the other one). Side index here: 0 = R, 1 = O.
// The unknown letters beyond the known ones, one class at a time (M = long piece next to B on that side, "rest" = what follows M):
//   0 FAR  all leafed as far as M can reach, and the rest does not insist (more bare steps far out, or last letter 1)
//   1 B    all leafed, last letter of the word 0: the rest insists (even places) if its known letters are leafed too
//   2+2m C m leafed, then a bare one, then all leafed and last letter 0 (concrete)
//   3+2m D m leafed, then a bare one, then anything, rest not insisting (letters after the bare one taken at their worst)
#pragma once
#include "../inner3_A/base.h"
static const int MINS=getenv("MINS")?atoi(getenv("MINS")):0; // least number of nodes of M on each side (7 = the printed condition mu+1 <= m-2 for 17 to 38 nodes)
struct Hit{ u8 side; bool exact,ins; u8 al; int mO,n; }; // side 0 R, 1 O, 2 unknown (M free then); al bit 2*near+dpar: near end at depth near, far end at depth of parity dpar in {mu,mu+1}
inline int thr(int n){ return n<=38?4:26*n/100-3; }
inline bool allones(const string&s,size_t a){ for(size_t i=a;i<s.size();i++) if(s[i]!='1') return false; return true; }
inline u8 alMask(const string&m){ Two S=sizes(m.data(),m.size()); int n=S.n(),L=m.size(),G=S.s[(L-1)&1],F=S.s[0]; if(n<17) return 0; int mu=thr(n); u8 r=0; for(int a=0;a<2;a++) for(int d=mu;d<=mu+1;d++) if(d<=G-1&&a<F&&claimA(m.data(),L,S,F-1-a,G-1-d)) r|=1<<(2*a+(d&1)); return r; }
// s = known letters outward from B; onR: is the first of them on side R; k = nodes of R wanted in M
inline void hitsOf(const string&s,bool onR,int k,int cls,vector<Hit>&out){ out.clear(); int K=s.size(); string e=s; int p=-1; if(cls>=2){ int m=(cls-2)/2; e+=string(m,'1')+'0'; p=K+m; } bool D=cls>=2&&(cls&1),Cc=cls>=2&&!D; e+=string(k+3,'1'); int r=0,o=0; for(int i=0;i<(int)e.size();i++){ if(D&&i>p){ if(r<k&&p>=2){ int rem=k-r; Hit h; h.side=2; h.exact=false; h.ins=true; h.al=15; h.mO=o+rem/2; h.n=k+h.mO; if(h.n>=17&&min(k,h.mO)>=MINS) out.push_back(h); } return; }
    bool R=onR^(i&1); int leaf=e[i]=='1'; r+=R?1:leaf; o+=R?leaf:1; if(r>k) return; if(r==k){ Hit h; h.side=R?0:1; h.exact=true; h.mO=o; h.n=r+o; if(h.n<17||min(r,o)<MINS) continue; h.al=alMask(e.substr(0,i+1)); if(!h.al) continue; h.ins=(cls==1||(Cc&&i>=p))&&(i+1>=K||allones(s,i+1)); out.push_back(h); } } }
struct HitMemo{ unordered_map<string,vector<Hit>> m; const vector<Hit>& get(const string&s,bool onR,int k,int cls){ string key=s; key+=char('A'+onR); key+=char(k+1); key+=char(cls+1); auto it=m.find(key); if(it!=m.end()) return it->second; vector<Hit> v; hitsOf(s,onR,k,cls,v); return m[key]=v; } };
// Theorem U2: bare inner steps, one naming with every stretch at most 2 ahead
inline bool inU2(const string&w){ for(int sg=-1;sg<=1;sg+=2){ int cur=0,best=0; for(size_t i=1;i+1<w.size();i++) if(w[i]=='0'){ cur+=(i&1)?sg:-sg; if(cur<0)cur=0; best=max(best,cur); } if(best<=2) return true; } return false; }
inline string rev(string s){ reverse(s.begin(),s.end()); return s; }
inline string extOf(int cls,int len){ if(cls==0) return string(len,'1'); if(cls==1) return string(len,'1')+'0'; return string((cls-2)/2,'1')+'0'+string(len,'1')+'0'; } // C and D written the same: only C is concrete
