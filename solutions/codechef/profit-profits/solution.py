for _ in range(int(input())):
    a,b=map(int,input().split())
    k=max(0,a-b)
    print(k*(k+1)//2)
