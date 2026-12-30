class Solution:
    def mirrorFrequency(self, s):
        from collections import Counter
        from string import ascii_lowercase, digits
        freq = Counter(s)
        return sum(abs(freq[row[i]]-freq[row[-1-i]]) for row in (ascii_lowercase,digits) for i in range(len(row)//2))
