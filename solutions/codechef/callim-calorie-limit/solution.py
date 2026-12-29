from itertools import accumulate
for _ in range(int(input())):
    a,b=map(int,input().split())
    print(sum(x<=b for x in accumulate(map(int,input().split()))))
