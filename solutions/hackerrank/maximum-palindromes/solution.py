MOD = 1_000_000_007

_prefix = []
_fact = []
_inv_fact = []


def initialize(s):
    global _prefix, _fact, _inv_fact
    _prefix = [[0] * 26]
    counts = [0] * 26
    for ch in s:
        counts = counts.copy()
        counts[ord(ch) - 97] += 1
        _prefix.append(counts)

    half_limit = len(s) // 2
    _fact = [1] * (half_limit + 1)
    for i in range(1, half_limit + 1):
        _fact[i] = _fact[i - 1] * i % MOD
    _inv_fact = [1] * (half_limit + 1)
    if half_limit:
        _inv_fact[half_limit] = pow(_fact[half_limit], MOD - 2, MOD)
        for i in range(half_limit, 0, -1):
            _inv_fact[i - 1] = _inv_fact[i] * i % MOD


def answerQuery(l, r):
    counts = [_prefix[r][i] - _prefix[l - 1][i] for i in range(26)]
    pairs = sum(count // 2 for count in counts)
    odd_choices = max(1, sum(count % 2 for count in counts))
    ways = _fact[pairs] * odd_choices % MOD
    for count in counts:
        ways = ways * _inv_fact[count // 2] % MOD
    return ways


if __name__ == '__main__':
    s = input().strip()
    initialize(s)
    q = int(input().strip())
    for _ in range(q):
        left, right = map(int, input().split())
        print(answerQuery(left, right))
