class Solution:
    def subArrayExists(self,arr):
        seen={0}
        s=0
        for x in arr:
            s+=x
            if s in seen: return True
            seen.add(s)
        return False
