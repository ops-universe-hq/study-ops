class Solution:
    def closestToTarget(self, arr: list[int], target: int) -> int:
        ans = abs(arr[0] - target)
        valid = {arr[0]}
        for x in arr:
            valid = {x & y for y in valid} | {x}
            for v in valid:
                ans = min(ans, abs(v - target))
        return ans
