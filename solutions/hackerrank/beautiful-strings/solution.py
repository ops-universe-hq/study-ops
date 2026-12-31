s=input().strip()
one=1
prev=0
two=0
for i in range(1,len(s)):
    two+=one
    if s[i]==s[i-1]:
        two-=prev
    elif i>=2 and s[i]==s[i-2]:
        two-=1
    prev,one=one,one+(s[i]!=s[i-1])
print(two)
