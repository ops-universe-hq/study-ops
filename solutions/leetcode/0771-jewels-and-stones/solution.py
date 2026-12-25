class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        r=0
        jewels = set(jewels)
        for i in stones:
            if i in jewels:
                r+=1
        return r
