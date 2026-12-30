import re
for _ in range(int(input())):
    print("HAPPY" if re.search("[aeiou]{3}",input()) else "SAD")
