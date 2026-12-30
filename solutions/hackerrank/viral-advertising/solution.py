shared,total=5,0
for _ in range(int(input())):
    liked=shared//2
    total+=liked
    shared=3*liked
print(total)
