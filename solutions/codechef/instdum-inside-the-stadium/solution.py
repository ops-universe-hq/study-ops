from itertools import accumulate
for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum(i==v for i,v in enumerate(accumulate(a),1)))
