class Solution:
    def maxValue(self,nums1,nums0):
        pairs=sorted(zip(nums1,nums0),key=lambda t:(t[1]!=0,-t[0],t[1]))
        s=''.join('1'*a+'0'*b for a,b in pairs)
        return int(s,2)%1000000007
