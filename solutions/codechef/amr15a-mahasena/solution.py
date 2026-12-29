input()
a=list(map(int,input().split()))
print("READY FOR BATTLE" if 2*sum(x%2==0 for x in a)>len(a) else "NOT READY")
