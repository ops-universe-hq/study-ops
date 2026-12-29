for _ in range(int(input())):
    print("".join("G" if x==y else "B" for x,y in zip(input().strip(),input().strip())))
