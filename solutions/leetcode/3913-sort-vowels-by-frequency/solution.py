class Solution:
    def sortVowels(self, s):
        from collections import Counter
        counts = Counter(c for c in s if c in 'aeiou')
        vowels = iter(''.join(c*n for c,n in counts.most_common()))
        return ''.join(next(vowels) if c in counts else c for c in s)
