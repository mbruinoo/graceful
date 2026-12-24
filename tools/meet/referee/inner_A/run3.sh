# n0 n1 words kind reps: sampled search, then the complete one for whatever three pieces missed
f=out/m_$$; timeout 90 out/pieces $1 $2 $3 $4 $5 2>$f | head -1; m=$(wc -l <$f); [ $m -gt 0 ] && timeout ${6:-60} out/pieces one 3 <$f | awk '{print $NF=="reached"&&$(NF-1)!="NOT"?"reached":"NOT"}' | sort | uniq -c | sed "s/^/   of $m missed by sampling, all cuts:/"; rm -f $f
