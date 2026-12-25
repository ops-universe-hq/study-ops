class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0
        star = -1
        retry = 0
        while i < len(s):
            if j < len(p) and (p[j] == '?' or p[j] == s[i]):
                i += 1
                j += 1
            elif j < len(p) and p[j] == '*':
                star = j
                retry = i
                j += 1
            elif star != -1:
                j = star + 1
                retry += 1
                i = retry
            else:
                return False
        while j < len(p) and p[j] == '*':
            j += 1
        return j == len(p)
