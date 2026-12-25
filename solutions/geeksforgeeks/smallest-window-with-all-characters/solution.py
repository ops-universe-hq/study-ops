from collections import Counter

class Solution:
    def minWindow(self, s, p):
        need = Counter(p)
        missing = len(p)
        left = 0
        best_start, best_len = 0, len(s) + 1
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            while missing == 0:
                length = right - left + 1
                if length < best_len:
                    best_start, best_len = left, length
                outgoing = s[left]
                need[outgoing] += 1
                if need[outgoing] > 0:
                    missing += 1
                left += 1
        return "" if best_len > len(s) else s[best_start:best_start + best_len]
