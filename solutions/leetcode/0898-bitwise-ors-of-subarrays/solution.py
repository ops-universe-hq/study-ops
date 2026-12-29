class Solution:
    def subarrayBitwiseORs(self,arr):
        seen=set()
        ends=set()
        for x in arr:
            ends={x}|{v|x for v in ends}
            seen.update(ends)
        return len(seen)
