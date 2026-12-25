class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        if not presum:
            return []

        res = [presum[0]]
        for i in range(1, len(presum)):
            res.append(presum[i] - presum[i - 1])

        return res
