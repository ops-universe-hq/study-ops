from itertools import groupby
for _ in range(int(input())):
    input()
    s=input().strip()
    left=set(input().strip())
    print(max(len(list(g)) for _,g in groupby(s,key=left.__contains__)))
