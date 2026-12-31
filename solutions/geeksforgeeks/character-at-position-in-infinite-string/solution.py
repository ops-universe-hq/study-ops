class Solution:
    def posInfinite(self, s, pos):
        size = len(s)
        i = 0
        while size<pos:
            i += 1
            size = 2*size+i
        while i:
            pos = min(pos,size+1-pos)
            size = (size-i)//2
            if pos>size:
                return '$'
            i -= 1
        return s[pos-1]
