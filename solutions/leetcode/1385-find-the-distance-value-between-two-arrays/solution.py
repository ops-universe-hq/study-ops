class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        count = 0
        for x in arr1:
            import bisect
            idx = bisect.bisect_left(arr2, x)
            far = True
            if idx < len(arr2) and abs(arr2[idx] - x) <= d:
                far = False
            if idx > 0 and abs(arr2[idx - 1] - x) <= d:
                far = False
            if far:
                count += 1
        return count
