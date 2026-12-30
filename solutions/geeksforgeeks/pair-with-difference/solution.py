class Solution:
    def findPair(self, arr, x):
        seen = set()
        for v in arr:
            if v-x in seen or v+x in seen:
                return True
            seen.add(v)
        return False
