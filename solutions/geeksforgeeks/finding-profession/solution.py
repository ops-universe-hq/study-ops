class Solution:
    def profession(self, level: int, pos: int) -> str:
        count = 0
        p = pos - 1
        while p > 0:
            count += p & 1
            p >>= 1
        return "Doctor" if count % 2 == 1 else "Engineer"
