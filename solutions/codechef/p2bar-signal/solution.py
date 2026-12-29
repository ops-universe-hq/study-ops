for _ in range(int(input())):
    input()
    s=input().strip()
    print(s.partition("0")[2].count("1"))
