for _ in range(int(input())):
    a,b=map(int,input().split())
    print(max(0,a*b-sum(map(int,input().split()))))
