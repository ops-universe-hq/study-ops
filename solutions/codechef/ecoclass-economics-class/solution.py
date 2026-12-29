for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum(x==y for x,y in zip(a,map(int,input().split()))))
