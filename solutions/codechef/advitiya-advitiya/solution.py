for _ in range(int(input())):
    print(sum((ord(y)-ord(x))%26 for x,y in zip(input().strip(),"ADVITIYA")))
