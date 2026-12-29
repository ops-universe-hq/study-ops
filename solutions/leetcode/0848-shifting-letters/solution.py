class Solution:
    def shiftingLetters(self,s,shifts):
        a=list(s)
        delta=0
        for i in reversed(range(len(s))):
            delta+=shifts[i]
            a[i]=chr(97+(ord(s[i])-97+delta)%26)
        return ''.join(a)
