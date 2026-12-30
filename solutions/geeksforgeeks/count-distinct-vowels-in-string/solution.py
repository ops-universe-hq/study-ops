class Solution:
    def countVowels(self, s):
        return len(set(s)&set('aeiou'))
