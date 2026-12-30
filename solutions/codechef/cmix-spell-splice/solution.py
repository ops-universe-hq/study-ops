from itertools import combinations
for _ in range(int(input())):
    v=[tuple(map(int,input().split())) for i in range(int(input()))]
    print(max(a*d+b*c for (a,b),(c,d) in combinations(v,2)))
