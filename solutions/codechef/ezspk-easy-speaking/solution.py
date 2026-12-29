import re
for _ in range(int(input())):
    input()
    s=input().strip()
    print("YES" if re.search("[^aeiou]{4}",s) else "NO")
