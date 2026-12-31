class Solution:
    def isPalinSent(self, s):
        a = ''.join(filter(str.isalnum,s)).lower()
        return a==a[::-1]
