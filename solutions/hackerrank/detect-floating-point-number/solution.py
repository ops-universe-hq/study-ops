import re
for _ in range(int(input())):
    print(bool(re.fullmatch(r'[+-]?[0-9]*\.[0-9]+',input())))
