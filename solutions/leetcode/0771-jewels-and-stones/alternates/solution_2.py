class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0
        for item in jewels:
            if item in stones:
                count += stones.count(item)
        return count
