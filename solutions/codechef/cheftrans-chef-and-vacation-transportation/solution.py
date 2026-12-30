for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("PLANEBUS" if a+b<c else "TRAIN" if c<a+b else "EQUAL")
