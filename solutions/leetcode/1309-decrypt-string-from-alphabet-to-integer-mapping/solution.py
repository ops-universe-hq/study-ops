class Solution:
    def freqAlphabets(self, s: str) -> str:
        out=[]; i=0
        while i<len(s):
            if i+2<len(s) and s[i+2]=='#':
                out.append(chr(96+int(s[i:i+2]))); i+=3
            else:
                out.append(chr(96+int(s[i]))); i+=1
        return ''.join(out)
