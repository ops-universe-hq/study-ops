import math
from typing import List

class Solution:
    def lcmAndGcd(self, a: int, b: int) -> List[int]:
        gcd_val = math.gcd(a, b)
        lcm_val = (a * b) // gcd_val
        return [lcm_val, gcd_val]
