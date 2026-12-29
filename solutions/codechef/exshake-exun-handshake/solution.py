from itertools import accumulate
for _ in range(int(input())):
    a,b=map(int,input().split())
    print(sum(p*(p-1)<=2*b for p in accumulate(sorted(map(int,input().split())))))
