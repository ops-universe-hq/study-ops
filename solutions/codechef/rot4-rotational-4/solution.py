for _ in range(int(input())):
    n=int(input())
    s=input().strip()
    print(sum(int(s[i-1]+s[i])%4==0 for i in range(n)))
