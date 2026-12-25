MOD = 10**9 + 7

def shortPalindrome(s):
    singles = [0] * 26
    pairs = [[0] * 26 for _ in range(26)]
    triples = [[0] * 26 for _ in range(26)]
    answer = 0

    for ch in s:
        c = ord(ch) - ord('a')
        answer += sum(triples[c])
        answer %= MOD

        for a in range(26):
            triples[a][c] = (triples[a][c] + pairs[a][c]) % MOD
            pairs[a][c] = (pairs[a][c] + singles[a]) % MOD
        singles[c] += 1

    return answer

if __name__ == '__main__':
    s = input().strip()
    print(shortPalindrome(s))
