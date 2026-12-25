import math

class Solution:
    def replaceNonCoprimes(self, nums: list[int]) -> list[int]:
        ans = []
        for x in nums:
            ans.append(x)
            while len(ans) > 1:
                g = math.gcd(ans[-1], ans[-2])
                if g > 1:
                    b = ans.pop()
                    a = ans.pop()
                    ans.append(a * b // g)
                else:
                    break
        return ans
