for _ in range(int(input())):
    a,b=map(int,input().split())
    print("Small" if 4*b>9*a else "Large" if 4*b<9*a else "Equal")
