for _ in range(int(input())):
    g=0
    for _ in range(int(input())):
        m,k=map(int,input().split())
        g^=0 if m==2 else 1 if m%2 else 2
    print('BOB' if g else 'BEN')
