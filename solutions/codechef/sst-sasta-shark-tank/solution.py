for _ in range(int(input())):
    a,b=map(int,input().split())
    print("FIRST" if 2*a>b else "SECOND" if 2*a<b else "ANY")
