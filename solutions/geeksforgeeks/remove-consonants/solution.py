class Solution:
    def remConsonants(self, s):
        return ''.join(c for c in s if c in 'aeiouAEIOU')
