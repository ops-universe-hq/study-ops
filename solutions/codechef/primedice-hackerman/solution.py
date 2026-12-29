for _ in range(int(input())):
    a,b=map(int,input().split())
    print("Alice" if a+b in (2,3,5,7,11) else "Bob")
