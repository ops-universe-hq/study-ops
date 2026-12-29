for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    lo,hi=min(a),max(a)
    print(sum(lo<x<hi for x in a))
