class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        def trailingZeroes(x: int) -> int:
            zeros = 0
            while x > 0:
                zeros += x // 5
                x //= 5
            return zeros

        def find_first(target: int) -> int:
            low, high = 0, 5 * target + 5
            ans = -1
            while low <= high:
                mid = (low + high) // 2
                tz = trailingZeroes(mid)
                if tz >= target:
                    if tz == target:
                        ans = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return ans

        def find_last(target: int) -> int:
            low, high = 0, 5 * target + 5
            ans = -1
            while low <= high:
                mid = (low + high) // 2
                tz = trailingZeroes(mid)
                if tz <= target:
                    if tz == target:
                        ans = mid
                    low = mid + 1
                else:
                    high = mid - 1
            return ans

        first = find_first(k)
        if first == -1:
            return 0
        last = find_last(k)
        return last - first + 1
