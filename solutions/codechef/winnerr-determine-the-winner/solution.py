for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    p,q=max(a,b),max(c,d)
    print("P" if p<q else "Q" if q<p else "TIE")
