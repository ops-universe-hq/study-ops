for _ in range(int(input())):
    v=input().split()
    a=sorted(v[:3],reverse=True)
    b=sorted(v[3:],reverse=True)
    print("Alice" if a>b else "Bob" if a<b else "Tie")
