input()
s = set(map(int,input().split()))
for _ in range(int(input())):
    cmd,*args = input().split()
    if cmd == 'pop': s.pop()
    elif cmd == 'remove': s.remove(int(args[0]))
    else: s.discard(int(args[0]))
print(sum(s))
