for _ in range(int(input())):
    a,b=map(int,input().split())
    for i in range(b):
        a+=max(a,1000)
    print(a)
