for _ in range(int(input())):
    n=int(input())
    print(max(1,n//2) if n%2 else n//2+1)
