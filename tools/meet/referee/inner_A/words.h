// word families for the inner-node tests (referee A of INNER2.md)
#pragma once
#include "../sum_A/word.h"
// kind 0 random; 1 one side bare, switching at given shares; 2 leafed stretches; 3 nearly all leafed; 4 stretches of repeated units; 5 (01)..(01)(10)..(10) with random switch
static string gen(int n,int kind,mt19937&g){int c1=g()%n,c2=g()%n,s0=g()%2,seg=0;bool lf=g()%2;double a=(g()%95)/100.;string unit="1";int us=0;static const char*UN[]={"1","01","10","001","0011","011","0101001","01001","0010011","1101","00101","0110"};
  for(;;){c1=g()%n;c2=g()%n;string u;int r=n;while(r>0){int s=u.size(),m=n-r;bool o;
      if(kind==0)o=g()%1000<a*1000;else if(kind==1)o=((s&1)==((m<min(c1,c2)||m>max(c1,c2))^s0));else if(kind==5)o=((s&1)==((m<c1)^s0));
      else if(kind==2){if(seg--<=0){lf=!lf;seg=lf?5+g()%40:2+g()%25;}o=g()%100<(lf?1u:55u);}
      else if(kind==3)o=g()%60==0||s==0||(r<4&&g()%2);
      else{if(seg--<=0){unit=UN[g()%12];seg=5+g()%(n/3);us=0;}o=unit[us++%unit.size()]=='0';}
      if(r==1)o=true;if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)return u;}}
// words of Theorem U: one naming of the sides such that in no stretch the bare inner steps of O exceed those of E by 2
static bool thmU(const string&w){int L=w.size();for(int o=0;o<2;o++){int c=0,m=0;for(int i=1;i<L-1;i++){if(w[i]!='0'||(i==1&&w[0]=='0')||(i==L-2&&w[L-1]=='0'))continue;c=max(0,c+((i&1)==o?1:-1));m=max(m,c);}if(m<=1)return true;}return false;}
