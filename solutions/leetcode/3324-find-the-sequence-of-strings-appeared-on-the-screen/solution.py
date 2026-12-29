class Solution:
    def stringSequence(self, target):
        ans = []
        for i,c in enumerate(target):
            for code in range(97,ord(c)+1):
                ans.append(target[:i]+chr(code))
        return ans
