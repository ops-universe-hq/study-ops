for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    k=sum(x%2 for x in a)
    print(min(len(a),2*min(k,len(a)-k)+1))
