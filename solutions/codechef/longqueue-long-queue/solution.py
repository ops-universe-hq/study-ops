for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    i=len(a)-1
    while i and 2*a[i-1]<=a[-1]:
        i-=1
    print(i+1)
