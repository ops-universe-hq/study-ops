import sys
it=iter(map(int,sys.stdin.buffer.read().split()))
for _ in range(next(it)):
    a=[next(it) for i in range(next(it))]
    g=0
    for v in a: g^=abs(v-next(it))-1
    print('player-2' if g else 'player-1')
