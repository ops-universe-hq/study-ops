for _ in range(int(input())):
    input()
    s=input().strip()
    print("YES" if all(x!="?" or y!="?" for x,y in zip(s,reversed(s))) else "NO")
