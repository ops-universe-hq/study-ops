class Solution:
    def toHex(self, num):
        num &= 0xffffffff
        out = ''
        while num:
            out = '0123456789abcdef'[num&15] + out
            num >>= 4
        return out or '0'
