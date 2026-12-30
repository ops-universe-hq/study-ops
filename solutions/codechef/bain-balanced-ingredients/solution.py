from itertools import combinations
a=list(map(int,input().split()))
print("Yes" if any(sum(c)==0 for k in range(1,5) for c in combinations(a,k)) else "No")
