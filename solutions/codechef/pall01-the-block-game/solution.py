for _ in range(int(input())):
    s=input().strip()
    print("wins" if s==s[::-1] else "loses")
