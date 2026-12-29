for _ in range(int(input())):
    n=int(input())
    print(2 if n%10==0 else 0 if n%2==0 or n%5==0 else 1)
