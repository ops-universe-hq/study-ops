for _ in range(int(input())):
    s=input().strip()
    ok=len(s)==len(set(s))==10 and s.isascii() and s.isalnum()
    ok=ok and sum(map(str.isupper,s))>=2 and sum(map(str.isdigit,s))>=3
    print('Valid' if ok else 'Invalid')
