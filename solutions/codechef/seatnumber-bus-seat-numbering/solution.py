for _ in range(int(input())):
    n=int(input())-1
    print("Lower" if n<15 else "Upper","Double" if n%15<10 else "Single")
