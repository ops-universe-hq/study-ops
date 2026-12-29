for _ in range(int(input())):
    print("ODD" if bin(int(input())).count("1")%2 else "EVEN")
