for _ in range(int(input())):
    input()
    s=input().strip()
    print(sum(x==y for x,y in zip(s,s[1:])))
