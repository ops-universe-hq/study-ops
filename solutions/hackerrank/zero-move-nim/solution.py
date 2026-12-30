for _ in range(int(input())):
    input()
    g=0
    for x in map(int,input().split()):
        if x: g^=x+1 if x%2 else x-1
    print('W' if g else 'L')
