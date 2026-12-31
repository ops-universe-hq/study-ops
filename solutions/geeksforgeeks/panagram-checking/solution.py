class Solution:
    def checkPangram(self, s):
        from string import ascii_lowercase
        return set(ascii_lowercase)<=set(s.lower())
