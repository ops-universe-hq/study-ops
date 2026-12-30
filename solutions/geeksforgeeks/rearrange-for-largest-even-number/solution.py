class Solution:
    def largestEven(self, s):
        a = sorted(s,reverse=True)
        for i in range(len(a)-1,-1,-1):
            if a[i] in '02468':
                a.append(a.pop(i))
                break
        return ''.join(a)
