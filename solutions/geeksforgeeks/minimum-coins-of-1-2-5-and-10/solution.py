class Solution:
    def findMin(self, n: int) -> int:
        denominations = [10, 5, 2, 1]
        count = 0
        for coin in denominations:
            if n == 0:
                break
            count += n // coin
            n %= coin
        return count
