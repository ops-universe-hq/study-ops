class Solution:
    def transform(self, s):
        return ''.join('#'+c.swapcase() for c in s if c.lower() not in 'aeiou') or '-1'
