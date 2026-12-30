for _ in range(int(input())):
    a,b=map(int,input().split())
    print(a-b if a>=b else (b-a)%2)
