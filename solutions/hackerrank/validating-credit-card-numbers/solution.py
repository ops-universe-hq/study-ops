import re
for _ in range(int(input())):
    s=input()
    ok=re.fullmatch(r'[456][0-9]{3}(?:[0-9]{12}|(?:-[0-9]{4}){3})',s)
    repeat=re.search(r'([0-9])\1{3}',s.replace('-',''))
    print('Valid' if ok and not repeat else 'Invalid')
