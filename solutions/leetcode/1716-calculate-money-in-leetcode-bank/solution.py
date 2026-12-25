class Solution:
    def totalMoney(self, n: int) -> int:
        weeks = n // 7
        days = n % 7

        # Sum of complete weeks
        # Week i (0-indexed) starts with i + 1 and ends with i + 7.
        # Sum for week i is: sum(1..7) + 7 * i = 28 + 7 * i
        total = 0
        for i in range(weeks):
            total += 28 + 7 * i

        # Sum of the remaining days
        # The remaining days start from (weeks + 1) to (weeks + days)
        start = weeks + 1
        for d in range(days):
            total += start + d

        return total
