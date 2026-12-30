from itertools import accumulate
for _ in range(int(input())):
    input()
    s=input().strip()
    print(sum(v>0 for v in accumulate(1 if x=="1" else -1 for x in s)))
