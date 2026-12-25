class Solution:
    def countMonobit(self, n: int) -> int:
        if n < 0:
            return 0

        count = 0
        for i in range(n + 1):
            s = bin(i)[2:]
            if len(set(s)) == 1:
                count += 1
        return count
