s=[]
for x in input():
    if x!="#": s.append(x)
    elif s: s.pop()
print("".join(s),end="")
