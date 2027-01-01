for _ in range(int(input())):
    n=int(input())
    v=[1,1,-2] if n%2 else []
    print(*([-1] if n==1 else v+[1,-1]*((n-len(v))//2)))
