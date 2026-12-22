cd /home/user/graceful/src/lobster
NH=12 NHO=40 PH=1.5 N2=31 PLAIN=0.5 ZT=25 ./loop3.sh v12 6 1,2 14 out/libB.txt > out/v12.log 2>&1
LIB=1 TL=60 PT=8 out/cones2 4 6 5 17 400000 0,1,2,3,4,5,6 0,1 > out/lib01.txt 2>> out/v12.log
cp out/x01_7.txt out/v01.txt; cat out/x01.txt >> out/v01.txt; python3 cap.py out/cap012.txt 1 > out/capped01.txt; cat out/capped01.txt >> out/lib01.txt; grep " 0 0 |" out/capped01.txt >> out/v01.txt
NH=6 NHO=40 PH=1 MX=1 N2=31 PLAIN=0.5 ZT=25 ./loop3.sh v01 7 0,1 14 out/lib01.txt > out/v01.log 2>&1
