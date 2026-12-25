class Solution:
    def possibleStringCount(self, word: str) -> int:
        ans = 1
        n = len(word)
        i = 0
        while i < n:
            j = i
            while j < n and word[j] == word[i]:
                j += 1
            length = j - i
            if length > 1:
                ans += length - 1
            i = j
        return ans
