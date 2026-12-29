for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print("ALICE" if a*d>c*b else "BOB" if a*d<c*b else "EQUAL")
