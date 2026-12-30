for _ in range(int(input())):
    input()
    c=[0]*3
    for x in map(int,input().split()): c[x%3]+=1
    print('Koca' if c[1]%2==c[2]%2==0 else 'Balsa')
