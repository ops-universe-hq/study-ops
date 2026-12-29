for _ in range(int(input())):
    a,b=map(int,input().split())
    print("EITHER" if 9*a==10*b else "ONLINE" if 9*a<10*b else "DINING")
