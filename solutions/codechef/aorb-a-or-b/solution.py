for _ in range(int(input())):
    a,b=map(int,input().split())
    print(1500-2*a-4*b-min(4*a,2*b))
