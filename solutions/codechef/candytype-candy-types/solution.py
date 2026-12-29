from collections import Counter
for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    c=Counter(a)
    print(min(c,key=lambda x:(-c[x],x)))
