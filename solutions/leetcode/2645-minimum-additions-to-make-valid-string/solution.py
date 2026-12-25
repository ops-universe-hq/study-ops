class Solution:
    def addMinimum(self, word: str) -> int:
        n = len(word)
        ans = 0
        i = 0
        while i < n:
            # Check for 'a'
            if i < n and word[i] == 'a':
                i += 1
            else:
                ans += 1

            # Check for 'b'
            if i < n and word[i] == 'b':
                i += 1
            else:
                ans += 1

            # Check for 'c'
            if i < n and word[i] == 'c':
                i += 1
            else:
                ans += 1

        return ans
