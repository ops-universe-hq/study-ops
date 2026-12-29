from itertools import groupby
for _ in range(int(input())):
    input()
    s=input().strip()
    print(sum(len(list(g))//3 for _,g in groupby(s)))
