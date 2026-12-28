// The count mod 2 with forcing (Statement D, section 2), written from the text.
#pragma once
#include <cstdint>
static const int NN[4]={1,2,3,4};          // nodes in a letter
struct Word{int n; const unsigned char*w;};
// colour 0 = colour of the first spine node. place p (top=true: counted from the top).
static inline bool excluded(const unsigned char*w,int L,int p,bool ptop,int q,bool qtop){
  int sz[2]={0,0},two[2]={0,0},odd[2]={0,0};
  for(int i=0;i<L;i++){
    int c=i&1,d=1-c; bool end=(i==0||i==L-1);
    switch(w[i]){
      case 0: sz[c]++; if(end)odd[c]++; else two[c]++; break;
      case 1: sz[c]++; sz[d]++; odd[d]++; if(end)two[c]++; else odd[c]++; break;   // spine, leaf
      case 2: sz[c]+=2; sz[d]++; two[d]++; odd[c]++; if(end)two[c]++; else odd[c]++; break; // spine, middle, leaf
      case 3: sz[c]+=3; sz[d]++; odd[d]++; odd[c]+=2; if(end)two[c]++; else odd[c]++; break;
    }
  }
  struct K{int node,c,pl;bool two;} k[8]; int nk=0;
  auto isTwo=[&](int i){ bool end=(i==0||i==L-1); return end ? (w[i]!=0) : (w[i]==0); };
  auto add=[&](int i,int pl){ for(int j=0;j<nk;j++) if(k[j].node==i) return; k[nk++]={i,i&1,pl,isTwo(i)}; };
  for(int e=0;e<2;e++){
    int i=e?L-1:0, step=e?-1:1, c=i&1;
    int v=e?q:p; bool top=e?qtop:ptop;
    int pl= top? sz[c]-1-v : v;
    add(i,pl);
    if(w[i]==0 && (pl==0||pl==sz[c]-1) && L>2){
      bool hi=(pl!=0); int j=i+step, cj=j&1;
      add(j, hi?sz[cj]-1:0);
      if(isTwo(j)){ int m=j+step, cm=m&1; add(m, hi?sz[cm]-2:1); }
    }
  }
  int total=0;
  for(int s=0;s<2;s++){
    int kt=0,ko=0,st=0,so=0;
    for(int j=0;j<nk;j++) if(k[j].c==s){ if(k[j].two){kt++;st+=k[j].pl;} else {ko++;so+=k[j].pl;} }
    if(kt==two[s]) total+=st;
    else if(ko==odd[s]) total+=(int)((long long)sz[s]*(sz[s]-1)/2%2) - so;
    else return false;
  }
  return ((total - (sz[0]-1)*(sz[1]-1))&1)!=0;
}
static inline int nodes(const unsigned char*w,int L){int s=0;for(int i=0;i<L;i++)s+=NN[w[i]];return s;}
static inline bool classD(const unsigned char*w,int L){for(int i=0;i+2<L;i++)if(!w[i]&&!w[i+1]&&!w[i+2])return false;return true;}
// stiff side (letters 1..e outward, h left out)
static inline bool stiff(const unsigned char*s,int e,int h){
  if(e-h<3) return false;
  bool k1=true,k2=true;
  for(int i=h;i<e-1;i++){ if(!(s[i]==1||s[i]==3))k1=false; if(!(s[i]==0||s[i]==2))k2=false; if(i>h && !((s[i]==0&&s[i-1]==2)||(s[i]==2&&s[i-1]==0)))k2=false; }
  if(k1 && s[e-1]==0) return true;
  if(k2 && ((s[e-2]==2&&s[e-1]==1)||(s[e-2]==0&&s[e-1]==0))) return true;
  return false;
}
