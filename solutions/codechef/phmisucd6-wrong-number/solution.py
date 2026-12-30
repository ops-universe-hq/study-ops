s=input().strip()
print(-1 if "0" in s else next((x for x in s if s.count(x)>1),-1))
