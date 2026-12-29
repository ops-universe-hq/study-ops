for _ in range(int(input())):
    print("Invalid" if sum(map(int,input().strip()))%10 else "Valid")
