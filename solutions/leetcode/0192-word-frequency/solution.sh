awk '{for(i=1;i<=NF;i++) c[$i]++} END{for(w in c) print w,c[w]}' words.txt | sort -k2,2nr
