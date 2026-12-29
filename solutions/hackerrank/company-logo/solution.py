from collections import Counter
counts = Counter(input())
for c in sorted(counts,key=lambda c: (-counts[c],c))[:3]:
    print(c,counts[c])
