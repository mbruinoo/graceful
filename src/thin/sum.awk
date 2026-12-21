# sum.awk: totals over a fam32/famp result (roots with spares: the spares' class is not asked for in LAST)
/CAPPED/{c++;next}{d++;s+=$5;if($5==0){z++;Z=Z" "$1}if(min==""||$5<min)min=$5;if($7==0)u++;if($19<$17-1)l++}END{print d,"mean",s/d,"min",min,"noline",z+0,"nouni",u+0,"LASTfail",l+0,"cap",c+0; if(SHOW)print Z}
