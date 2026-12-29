for _ in range(int(input())):
    input()
    s=input().strip()
    print(s.count("1")+sum(x==y=="1" for x,y in zip(s,s[1:])))
