class Solution:
    def sortVowels(self, s):
        vowels = set('aeiouAEIOU')
        ordered = iter(sorted(c for c in s if c in vowels))
        return ''.join(next(ordered) if c in vowels else c for c in s)
