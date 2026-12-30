for _ in range(int(input())):
    n=int(input())
    print("yes" if n>1 and all(n%d for d in range(2,int(n**0.5)+1)) else "no")
