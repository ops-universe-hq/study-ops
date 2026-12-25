class Solution:
    def minCharacters(self, a: str, b: str) -> int:
        n, m = len(a), len(b)
        countA = [0] * 26
        countB = [0] * 26

        for ch in a:
            countA[ord(ch) - ord('a')] += 1
        for ch in b:
            countB[ord(ch) - ord('a')] += 1

        ans = n + m

        # Condition 3: Both a and b consist of only one distinct letter
        for i in range(26):
            ops = (n - countA[i]) + (m - countB[i])
            ans = min(ans, ops)

        # Condition 1: Every letter in a < every letter in b
        # Let the split point be i (a <= i, b > i), meaning letters in a are <= i, and b are > i.
        # Wait, condition 1 says strictly less: max(a) < min(b).
        # So for a split character `c` from 'a' to 'y' (index 0 to 24),
        # we can make all chars in a <= c and all chars in b > c.
        # Actually, split point means a's chars <= c, b's chars > c.
        for i in range(25):
            # Cost for a: change chars > i
            cost_a = n - sum(countA[:i+1])
            # Cost for b: change chars <= i
            cost_b = sum(countB[:i+1])
            ans = min(ans, cost_a + cost_b)

        # Condition 2: Every letter in b < every letter in a
        for i in range(25):
            cost_b = m - sum(countB[:i+1])
            cost_a = sum(countA[:i+1])
            ans = min(ans, cost_a + cost_b)

        return ans
