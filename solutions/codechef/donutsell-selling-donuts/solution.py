for _ in range(int(input())):
    a,b=map(int,input().split())
    stock=[0]+list(map(int,input().split()))
    for i in map(int,input().split()):
        stock[i]-=1
    print(sum(-x for x in stock if x<0))
