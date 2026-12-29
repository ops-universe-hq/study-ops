from itertools import accumulate
for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print("YES" if all(s>=40*i for i,s in enumerate(accumulate(a),1)) else "NO")
