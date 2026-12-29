for _ in range(int(input())):
    n=int(input())
    s=input().strip()
    print("YES" if n==1 or len(set(s))<n else "NO")
