import sys


def minimumPasses(m, w, p, n):
    candies = 0
    passes = 0
    answer = (n + m * w - 1) // (m * w)
    while passes < answer:
        production = m * w
        if candies < p:
            needed = (p - candies + production - 1) // production
            passes += needed
            candies += needed * production
        if passes >= answer:
            break
        bought = candies // p
        candies %= p
        if m < w:
            add = min(bought, w - m)
            m += add
            bought -= add
        else:
            add = min(bought, m - w)
            w += add
            bought -= add
        m += bought // 2
        w += bought - bought // 2
        production = m * w
        answer = min(answer, passes + max(0, (n - candies + production - 1) // production))
    return answer


values = list(map(int, sys.stdin.buffer.read().split()))
if values:
    print(minimumPasses(*values[:4]))
