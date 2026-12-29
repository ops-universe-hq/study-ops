for _ in range(int(input())):
    a,b=map(int,input().split())
    s="1"*(a//2)
    print(s+"2"*b+s)
