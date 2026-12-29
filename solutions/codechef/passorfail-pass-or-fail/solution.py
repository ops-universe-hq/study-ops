for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print("PASS" if 4*b-a>=c else "FAIL")
