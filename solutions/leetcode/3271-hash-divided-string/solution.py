class Solution:
    def stringHash(self, s: str, k: int) -> str:
        return ''.join(chr(97+sum(ord(c)-97 for c in s[i:i+k])%26) for i in range(0,len(s),k))
