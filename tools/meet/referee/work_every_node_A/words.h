#pragma once
#include "lab.h"
// stiffness of a side, read outward from v-hat, after leaving out H letters (§2 definition)
inline bool kindOK(const Word&w,int lo,int hi,int k){ if(k==1){for(int i=lo;i<hi;i++) if(!(w[i]&1)) return false; return true;}
  for(int i=lo;i<hi;i++){ if(w[i]&1) return false; if(i>lo&&w[i]==w[i-1]) return false;} return true; }
inline bool stiffSide(const Word&Z,int H){ int e=Z.size(); if(e<H+2) return false; int last=Z[e-1];
  if(kindOK(Z,H,e-1,1)&&last==0) return true;
  if(kindOK(Z,H,e-1,2)){ if(Z[e-2]==2&&last==1) return true; if(Z[e-2]==0&&last==0) return true; } return false; }
inline bool classD(const Word&w){ for(size_t i=2;i<w.size();i++) if(!w[i]&&!w[i-1]&&!w[i-2]) return false; return true; }
// a side of at least m nodes (exactly m if exact), of a chosen flavour
inline Word side(mt19937&r,int m,int flavour,bool exact){
  for(;;){ Word z; int n=0; int ph=r()%2;
    while(n<m){ int c; int i=z.size();
      if(flavour==0) c=r()%4; else if(flavour==1) c= r()%2?1:3; else if(flavour==2) c=((i+ph)&1)?2:0; else if(flavour==3) c=3; else if(flavour==4) c=(r()%3==0)?2:((i+ph)&1)?0:2; else c=(r()%8==0)?r()%4:(r()%2?1:3);
      if(!c&&i>=2&&!z[i-1]&&!z[i-2]) continue; z.push_back(c); n+=c+1; }
    if(flavour>=1&&flavour<=3){ int nd=1+r()%2; for(int d=0;d<nd;d++){ int where=r()%3; int p= where==0? (int)z.size()-1-r()%3 : where==1? r()%5 : r()%z.size(); if(p>=0&&p<(int)z.size()) z[p]=r()%4; } n=0; for(int c:z) n+=c+1; }
    if(!classD(z)||n<m||(exact&&n!=m)) continue; return z; } }
inline Word joinV(const Word&X,const Word&mid,const Word&Y){ Word w(X.rbegin(),X.rend()); w.insert(w.end(),mid.begin(),mid.end()); w.insert(w.end(),Y.begin(),Y.end()); return w; }
// stack pieces [i,j) of w, lowest first
struct Piece{int i,j; Lab l;};
inline Lab stackUp(const Word&w,const Tree&t,const vector<Piece>&ps){ vector<int> off(w.size()+1,0); for(size_t i=0;i<w.size();i++) off[i+1]=off[i]+w[i]+1;
  Lab r(t.n,-1); int base[2]={0,0}; for(auto&p:ps){ int cnt[2]={0,0}; for(int k=0;k<off[p.j]-off[p.i];k++){ int v=off[p.i]+k; r[v]=p.l[k]+base[t.col[v]]; cnt[t.col[v]]++; } base[0]+=cnt[0]; base[1]+=cnt[1]; } return r; }
// number of nodes of letters [i,j) on colour c of the whole tree
inline int cntOn(const Word&w,const Tree&t,int i,int j,int c){ int s=0; vector<int> off(w.size()+1,0); for(size_t k=0;k<w.size();k++) off[k+1]=off[k]+w[k]+1; for(int v=off[i];v<off[j];v++) s+=t.col[v]==c; return s; }
