for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("Qualify" if b+2*c>=a else "NotQualify")
