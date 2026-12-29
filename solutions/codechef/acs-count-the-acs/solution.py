for _ in range(int(input())):
    k=sum(divmod(int(input()),100))
    print(k if k<=10 else -1)
