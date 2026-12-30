class Solution:
    def reducedString(self, s):
        a = []
        for c in s:
            if len(a)>=2 and a[-1]==a[-2]==c:
                del a[-2:]
            else:
                a.append(c)
        return ''.join(a) or '-1'
