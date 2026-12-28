// referee A's own version of Lemma W: windows B round v-hat, found by search.
#pragma once
#include "words.h"
struct BW{ int l=0,r=0; Lab lab; int alpha=0,beta=0,c=0,g=0,h=0; };
// vpos: index of v among the nodes of its letter (build order: spine node, then what hangs)
static map<tuple<Word,int,int,int,int>,pair<int,Lab>> WM; // window, v index in B, c, type, (l)
static bool tryB(const Word&w,int l,int vpos,int c,int type,Lab&out,int&al,int&be){
  Tree t=build(w); int off=0; for(int i=0;i<l;i++) off+=w[i]+1; int v=off+vpos; if(c<0||c>=t.sz[t.col[v]]) return false;
  auto key=make_tuple(w,v,c,type,0); auto it=WM.find(key);
  if(it!=WM.end()){ if(!it->second.first) return false; out=it->second.second; }
  else{ G g=graphOf(t); int f=t.spine[0],la=t.spine.back(); bool ok=false;
    for(int tries=0;tries<2&&!ok;tries++){ BT bt(g,60000,RNG); bt.allow.assign(t.n,~0ULL);
      int sf=t.sz[t.col[f]]; unsigned long long mf=0; for(int a=0;a<=8&&a<sf;a++) mf|=1ULL<<(type==0?a:sf-1-a);
      bt.allow[f]&=mf; bt.allow[la]&=0x1ffULL; if(!bt.put(v,c,0)) break; if(bt.dfs(0)){ ok=true; out=bt.pl; } else if(bt.nodes<=bt.limit) break; }
    WM[key]={ok,ok?out:Lab()}; if(!ok) return false; }
  if(!isAlpha(t,out)){puts("B labelling wrong"); exit(1);} int f=t.spine[0],la=t.spine.back(); al= type==0?out[f]:t.sz[t.col[f]]-1-out[f]; be=out[la];
  return al>=0&&al<=8&&be<=8&&out[v]==c; }
// L, Rr: letters read outward from v-hat. Fill B[0..3] with four consecutive kappa (starting k0); false if none.
static bool fourKappa(const Word&L,int vh,const Word&Rr,int vpos,int type,BW B[4],int&k0){
  int nl=L.size(),nr=Rr.size(); bool have[13]={0}; BW got[13];
  for(int tot=0;tot<=nl+nr;tot++) for(int l=0;l<=min(nl,tot);l++){ int r=tot-l; if(r>nr) continue;
    int nodes=0; for(int i=0;i<l;i++) nodes+=L[i]+1; for(int i=0;i<r;i++) nodes+=Rr[i]+1; if(nodes>18) continue;
    Word w; for(int i=l-1;i>=0;i--) w.push_back(L[i]); w.push_back(vh); for(int i=0;i<r;i++) w.push_back(Rr[i]); if(!classD(w)) continue;
    Tree t=build(w); int off=0; for(int i=0;i<l;i++) off+=w[i]+1; int c0=t.col[off+vpos]; int g=cntOn(w,t,0,l,c0), h=cntOn(w,t,l+1,w.size(),c0);
    for(int k=-7;k<=5;k++){ if(have[k+7]) continue; int c= type==0? k+g+h : k+h; Lab lb; int al,be; if(!tryB(w,l,vpos,c,type,lb,al,be)) continue;
      have[k+7]=true; got[k+7]={l,r,lb,al,be,c,g,h};
      for(int s=0;s+3<13;s++) if(have[s]&&have[s+1]&&have[s+2]&&have[s+3]){ for(int q=0;q<4;q++)B[q]=got[s+q]; k0=s-7; return true; } } }
  return false; }
