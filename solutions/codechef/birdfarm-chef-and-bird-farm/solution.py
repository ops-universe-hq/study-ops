for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(["NONE","CHICKEN","DUCK","ANY"][(c%a==0)+2*(c%b==0)])
